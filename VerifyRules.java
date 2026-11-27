import java.io.InputStream;
import java.awt.Color;
import java.lang.reflect.Method;
import java.lang.reflect.Modifier;
import java.lang.reflect.Proxy;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Arrays;
import java.util.ArrayList;
import java.util.List;
import java.util.Objects;
import java.util.regex.Pattern;
import org.json.JSONArray;
import com.fs.starfarer.api.Global;
import com.fs.starfarer.api.SettingsAPI;
import com.fs.starfarer.api.util.Misc;

class VerifyRules {
    private static final List<String> PROGRAM_FIELDS = List.of(
        "id", "trigger", "conditions"
    );
    private static final Pattern SUBSTITUTION = Pattern.compile("\\$[\\w.]+|%(?:\\d+\\$)?[sd%]|\\\\[ntr]");

    private static boolean textArgument(String command, int index) {
        return switch (command) {
            case "AddText", "AddTextSmall" -> index == 0;
            case "SetTooltip", "SetOptionText" -> index == 1;
            case "SetStoryOption" -> index == 4;
            case "AddBarEvent" -> index == 1 || index == 2;
            case "Highlight", "SetTextHighlights" -> index >= 0;
            case "SetTooltipHighlights" -> index >= 1;
            default -> false;
        };
    }

    private static void compareScript(String id, String before, String after) {
        if (before.equals(after)) return;
        String[] oldLines = before.split("\\R", -1);
        String[] newLines = after.split("\\R", -1);
        if (oldLines.length != newLines.length) throw new IllegalStateException("Rule line count changed: " + id);
        for (int line = 0; line < oldLines.length; line++) {
            if (oldLines[line].equals(newLines[line])) continue;
            var oldTokens = Misc.tokenize(oldLines[line]);
            var newTokens = Misc.tokenize(newLines[line]);
            String location = id + "/" + (line + 1);
            if (oldTokens.size() != newTokens.size() || oldTokens.isEmpty()) {
                throw new IllegalStateException("Rule argument count changed: " + location);
            }
            String command = oldTokens.get(0).string;
            for (int i = 0; i < oldTokens.size(); i++) {
                var a = oldTokens.get(i);
                var b = newTokens.get(i);
                if (a.type != b.type) throw new IllegalStateException("Rule token type changed: " + location);
                if (Objects.equals(a.string, b.string)) continue;
                if (!a.isLiteral() || !textArgument(command, i - 1)) {
                    throw new IllegalStateException("Rule command or non-display argument changed: " + location);
                }
                var oldVars = SUBSTITUTION.matcher(a.string).results().map(m -> m.group()).toList();
                var newVars = SUBSTITUTION.matcher(b.string).results().map(m -> m.group()).toList();
                if (!oldVars.equals(newVars)) throw new IllegalStateException("Rule substitutions changed: " + location);
            }
        }
    }

    private static void initializeTokenizer() {
        // Misc reads UI colors and numeric defaults once, before its independent tokenizer can be called.
        Global.setSettings((SettingsAPI) Proxy.newProxyInstance(VerifyRules.class.getClassLoader(),
            new Class<?>[]{SettingsAPI.class}, (proxy, method, args) -> switch (method.getName()) {
                case "getBoolean" -> false;
                case "getColor" -> Color.WHITE;
                case "getFloat" -> 1.0f;
                case "getInt" -> 1;
                default -> throw new UnsupportedOperationException(method.toString());
            }));
    }

    private static JSONArray load(Path path) throws Exception {
        var loading = Class.forName("com.fs.starfarer.loading.LoadingUtils");
        var read = loading.getMethod("o00000", InputStream.class);
        var specStore = Class.forName("com.fs.starfarer.loading.SpecStore");
        var normalizers = Arrays.stream(specStore.getDeclaredMethods())
            .filter(method -> Modifier.isStatic(method.getModifiers()))
            .filter(method -> method.getReturnType() == String.class)
            .filter(method -> Arrays.equals(method.getParameterTypes(), new Class<?>[]{String.class}))
            .toList();
        if (normalizers.size() != 1) {
            throw new IllegalStateException("Unexpected RC9 text normalizer");
        }
        Method normalize = normalizers.get(0);
        normalize.setAccessible(true);
        var parse = Class.forName("com.fs.starfarer.loading.G").getMethod("super", String.class);
        try (var stream = Files.newInputStream(path)) {
            String raw = (String) read.invoke(null, stream);
            return (JSONArray) parse.invoke(null, normalize.invoke(null, raw));
        }
    }

    private static List<String> optionIds(String text) {
        var ids = new ArrayList<String>();
        for (String line : text.replace("\r", "").trim().split("\n")) {
            if (line.isEmpty() || line.trim().startsWith("#")) continue;
            // Same tokenization as RC9 campaign.rules.Rules, including discarded trailing blanks.
            String[] fields = line.split(Pattern.quote(":"));
            if (fields.length == 2) {
                ids.add("0/" + fields[0]);
            } else {
                Float.parseFloat(fields[0]);
                if (fields.length != 3) throw new IllegalStateException("Invalid option: " + line);
                ids.add(fields[0] + "/" + fields[1]);
            }
        }
        return ids;
    }

    public static void main(String[] args) throws Exception {
        if (args.length != 2) {
            throw new IllegalArgumentException("Pass the prior and translated rules CSV paths");
        }
        initializeTokenizer();
        var baseline = load(Path.of(args[0]));
        var translated = load(Path.of(args[1]));
        if (baseline.length() != translated.length()) {
            throw new IllegalStateException("Loaded rule count changed from " + baseline.length()
                + " to " + translated.length());
        }
        for (int index = 0; index < baseline.length(); index++) {
            var prior = baseline.getJSONObject(index);
            var after = translated.getJSONObject(index);
            String id = prior.optString("id");
            for (String field : PROGRAM_FIELDS) {
                if (!Objects.equals(prior.optString(field), after.optString(field))) {
                    throw new IllegalStateException("Rule " + id + " changed program field " + field);
                }
            }
            compareScript(id, prior.optString("script"), after.optString("script"));
            if (!optionIds(prior.optString("options")).equals(optionIds(after.optString("options")))) {
                throw new IllegalStateException("Rule " + id + " changed option order or identifiers");
            }
        }
        System.out.println("Game loader verified " + baseline.length() + " rows and their program fields");
    }
}
