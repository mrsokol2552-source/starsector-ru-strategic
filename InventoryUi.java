import java.io.BufferedWriter;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.HashMap;
import java.util.HashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.TreeMap;
import java.util.TreeSet;
import java.util.jar.JarFile;
import jdk.internal.org.objectweb.asm.ClassReader;
import jdk.internal.org.objectweb.asm.Opcodes;
import jdk.internal.org.objectweb.asm.Type;
import jdk.internal.org.objectweb.asm.tree.*;
import jdk.internal.org.objectweb.asm.tree.analysis.*;
import org.json.JSONObject;

/** Inventory the consumers of each string literal before approving an RC9 class-pool replacement. */
public class InventoryUi {
    private static final String API = "com/fs/starfarer/api/";
    private static final Set<String> TOOLTIP = Set.of("addPara", "addTitle", "addSectionHeading", "addButton");
    private static final Set<String> PARAGRAPH = Set.of("addPara", "addParagraph");
    private static final Map<String, Set<String>> DISPLAY_RETURNS = Map.ofEntries(
        Map.entry(API + "characters/DescriptionSkillEffect", Set.of("getString")),
        Map.entry(API + "characters/LevelBasedEffect", Set.of("getEffectDescription", "getEffectPerLevelDescription")),
        Map.entry(API + "campaign/CampaignMissionPlugin", Set.of("getAcceptTooltip")),
        Map.entry(API + "campaign/CampaignTerrainPlugin", Set.of("getNameForTooltip")),
        Map.entry(API + "campaign/FleetActionTextProvider", Set.of("getActionText")),
        Map.entry(API + "campaign/SubmarketPlugin", Set.of("getSellVerb", "getBuyVerb", "getDialogText", "getTooltipAppendix", "getIllegalTransferText")),
        Map.entry(API + "campaign/comm/IntelInfoPlugin", Set.of("getSmallDescriptionTitle")),
        Map.entry(API + "combat/BattleObjectiveEffect", Set.of("getLongDescription")),
        Map.entry(API + "combat/HullModEffect", Set.of("getDescriptionParam", "getSModDescriptionParam", "getUnapplicableReason", "getCanNotBeInstalledNowReason")),
        Map.entry(API + "plugins/ShipSystemStatsScript", Set.of("getDisplayNameOverride"))
    );

    private static boolean display(MethodInsnNode call, int parameter, Type type) {
        if (!type.equals(Type.getType(String.class))) return false;
        return switch (call.owner) {
            case API + "ui/TooltipMakerAPI" -> parameter == 0 && TOOLTIP.contains(call.name);
            case API + "ui/LabelAPI", "com/fs/starfarer/ui/oO0o" -> parameter == 0 && call.name.equals("setText");
            case API + "campaign/TextPanelAPI" -> parameter == 0 && PARAGRAPH.contains(call.name);
            case API + "campaign/InteractionDialogAPI" -> parameter == 0 && call.name.equals("setPromptText");
            case API + "campaign/OptionPanelAPI" -> switch (call.name) {
                case "addOption" -> parameter == 0 || parameter >= 2;
                case "setTooltip" -> parameter == 1;
                case "setOptionText" -> parameter == 0;
                default -> false;
            };
            default -> false;
        };
    }

    private static final class Uses {
        final Set<String> display = new TreeSet<>();
        final Set<String> other = new TreeSet<>();
        int occurrences;
    }

    private static final class Trace extends SourceInterpreter {
        final Map<String, Uses> strings;
        final Set<AbstractInsnNode> observed = new HashSet<>();
        final String displayReturn;

        Trace(Map<String, Uses> strings, String displayReturn) {
            super(Opcodes.ASM8);
            this.strings = strings;
            this.displayReturn = displayReturn;
        }

        void record(SourceValue value, boolean visible, String site) {
            for (var node : value.insns) {
                if (!(node instanceof LdcInsnNode load) || !(load.cst instanceof String text)) continue;
                observed.add(load);
                Uses uses = strings.computeIfAbsent(text, key -> new Uses());
                (visible ? uses.display : uses.other).add(site);
            }
        }

        @Override public SourceValue copyOperation(AbstractInsnNode instruction, SourceValue value) {
            return value;
        }

        @Override public SourceValue unaryOperation(AbstractInsnNode instruction, SourceValue value) {
            if (instruction.getOpcode() == Opcodes.CHECKCAST) return value;
            boolean shown = instruction.getOpcode() == Opcodes.ARETURN && displayReturn != null;
            record(value, shown, shown ? displayReturn : "opcode " + instruction.getOpcode());
            return super.unaryOperation(instruction, value);
        }

        @Override public SourceValue binaryOperation(AbstractInsnNode instruction, SourceValue a, SourceValue b) {
            String site = "opcode " + instruction.getOpcode();
            record(a, false, site);
            record(b, false, site);
            return super.binaryOperation(instruction, a, b);
        }

        @Override public SourceValue ternaryOperation(AbstractInsnNode instruction, SourceValue a, SourceValue b, SourceValue c) {
            String site = "opcode " + instruction.getOpcode();
            record(a, false, site);
            record(b, false, site);
            record(c, false, site);
            return super.ternaryOperation(instruction, a, b, c);
        }

        @Override public SourceValue naryOperation(AbstractInsnNode instruction, List<? extends SourceValue> args) {
            if (instruction instanceof MethodInsnNode call) {
                Type[] params = Type.getArgumentTypes(call.desc);
                int offset = call.getOpcode() == Opcodes.INVOKESTATIC ? 0 : 1;
                String site = call.owner + "." + call.name;
                if (offset == 1) record(args.get(0), false, site + "/receiver");
                for (int i = 0; i < params.length; i++) {
                    record(args.get(i + offset), display(call, i, params[i]), site + "/" + i);
                }
            } else {
                for (var arg : args) record(arg, false, "indirect call or array");
            }
            return super.naryOperation(instruction, args);
        }
    }

    private static void ancestors(String name, Map<String, List<String>> hierarchy, Set<String> result) {
        if (!result.add(name)) return;
        for (String parent : hierarchy.getOrDefault(name, List.of())) ancestors(parent, hierarchy, result);
    }

    private static void inspect(String archive, ClassNode cls, Map<String, List<String>> hierarchy, BufferedWriter out) throws Exception {
        Map<String, Uses> strings = new TreeMap<>();
        Set<String> types = new TreeSet<>();
        ancestors(cls.name, hierarchy, types);
        for (var field : cls.fields) {
            if (field.value instanceof String value) strings.computeIfAbsent(value, key -> new Uses()).other.add("constant field");
        }
        for (var method : cls.methods) {
            String displayReturn = null;
            if (method.desc.endsWith(")Ljava/lang/String;")) {
                for (String parent : types) {
                    if (DISPLAY_RETURNS.getOrDefault(parent, Set.of()).contains(method.name)) {
                        displayReturn = parent + "." + method.name + "/return";
                        break;
                    }
                }
            }
            var trace = new Trace(strings, displayReturn);
            try {
                new Analyzer<>(trace).analyze(cls.name, method);
            } catch (AnalyzerException e) {
                for (var node : method.instructions) {
                    if (node instanceof LdcInsnNode load && load.cst instanceof String text) {
                        strings.computeIfAbsent(text, key -> new Uses()).other.add("unresolved method " + method.name);
                    }
                }
            }
            for (var node : method.instructions) {
                if (node instanceof LdcInsnNode load && load.cst instanceof String text) {
                    Uses uses = strings.computeIfAbsent(text, key -> new Uses());
                    uses.occurrences++;
                    if (!trace.observed.contains(load)) uses.other.add("unresolved use");
                }
            }
        }
        for (var entry : strings.entrySet()) {
            Uses uses = entry.getValue();
            if (uses.display.isEmpty()) continue;
            var row = new JSONObject();
            row.put("file", archive);
            row.put("class", cls.name + ".class");
            row.put("source", entry.getKey());
            row.put("occurrences", uses.occurrences);
            row.put("display", uses.display.toArray(new String[0]));
            row.put("other", uses.other.toArray(new String[0]));
            out.write(row.toString());
            out.newLine();
        }
    }

    public static void main(String[] args) throws Exception {
        if (args.length != 2) throw new IllegalArgumentException("Pass the RC9 core and inventory output");
        var archives = List.of("starfarer_obf.jar", "starfarer.api.jar");
        Map<String, List<String>> hierarchy = new HashMap<>();
        for (String jar : archives) {
            try (var source = new JarFile(Path.of(args[0], jar).toFile())) {
                for (var e : java.util.Collections.list(source.entries())) {
                    if (!e.getName().endsWith(".class")) continue;
                    try (var bytes = source.getInputStream(e)) {
                        var reader = new ClassReader(bytes);
                        var parents = new java.util.ArrayList<>(List.of(reader.getInterfaces()));
                        if (reader.getSuperName() != null) parents.add(reader.getSuperName());
                        hierarchy.put(reader.getClassName(), parents);
                    }
                }
            }
        }
        try (var out = Files.newBufferedWriter(Path.of(args[1]), StandardCharsets.UTF_8)) {
            for (String jar : archives) {
                try (var source = new JarFile(Path.of(args[0], jar).toFile())) {
                    var entries = source.entries();
                    while (entries.hasMoreElements()) {
                        var e = entries.nextElement();
                        if (!e.getName().startsWith("com/fs/starfarer/") || !e.getName().endsWith(".class")) continue;
                        try (var bytes = source.getInputStream(e)) {
                            var cls = new ClassNode();
                            new ClassReader(bytes).accept(cls, ClassReader.SKIP_DEBUG | ClassReader.SKIP_FRAMES);
                            inspect(jar, cls, hierarchy, out);
                        }
                    }
                }
            }
        }
    }
}
