import java.io.InputStream;
import java.lang.reflect.Method;
import java.lang.reflect.Modifier;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Arrays;
import java.util.ArrayList;
import java.util.List;
import java.util.Objects;
import java.util.regex.Pattern;
import org.json.JSONArray;

class VerifyRules {
    private static final List<String> PROGRAM_FIELDS = List.of(
        "id", "trigger", "conditions"
    );
    private static final Pattern START_TOOLTIP = Pattern.compile(
        "(?m)^(\\h*SetTooltip\\h+ngc\\w+\\h+)\"(?:\\\\.|[^\"\\\\\\r\\n])*\"(\\h*)$"
    );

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
            String script = prior.optString("script");
            String updated = after.optString("script");
            if (!script.equals(updated) && id.startsWith("ngc")) {
                script = START_TOOLTIP.matcher(script).replaceAll("$1~$2");
                updated = START_TOOLTIP.matcher(updated).replaceAll("$1~$2");
                if (id.equals("ngcKitePicked") || id.equals("ngcMercPicked")) {
                    script = script.replace("AddTextSmall \"Acquired level 1 officer\" good",
                                            "AddTextSmall \"К вам присоединился офицер 1-го уровня\" good")
                                   .replace("SetTextHighlights \"level 1 officer\"",
                                            "SetTextHighlights \"офицер 1-го уровня\"");
                }
            }
            if (!script.equals(updated)) throw new IllegalStateException("Rule " + id + " changed a script command");
            if (!optionIds(prior.optString("options")).equals(optionIds(after.optString("options")))) {
                throw new IllegalStateException("Rule " + id + " changed option order or identifiers");
            }
        }
        System.out.println("Game loader verified " + baseline.length() + " rows and their program fields");
    }
}
