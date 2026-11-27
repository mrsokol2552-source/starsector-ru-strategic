import com.fs.starfarer.loading.LoadingUtils;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import java.util.Set;
import org.json.JSONArray;
import org.json.JSONObject;

/** Compare the actual RC9 loader output for all JSON-like files in a prepared patch. */
public class VerifySpecs {
    private static final Set<String> NAMES = Set.of("name", "nameMale", "nameFemale", "nameWithArticle", "nameInText",
        "displayName", "displayNameWithArticle", "displayNameLong", "displayNameLongWithArticle", "entityNamePrefix");

    private static boolean textMayChange(String file, List<String> path) {
        String first = path.get(0);
        String last = path.get(path.size() - 1);
        if (file.endsWith(".variant")) return path.equals(List.of("displayName"));
        if (file.endsWith(".skin")) return path.equals(List.of("descriptionPrefix"));
        if (file.endsWith(".skill")) return first.equals("effectGroups") && last.equals("name");
        if (file.endsWith(".faction")) {
            return (path.size() == 1 && NAMES.contains(last)) || first.equals("fleetTypeNames") ||
                (first.equals("ranks") && NAMES.contains(last)) || (first.equals("fleetCompositions") && last.equals("displayName"));
        }
        if (file.startsWith("data/strings/") || file.endsWith("/default_fleet_type_names.json")) return true;
        if (file.startsWith("data/missions/")) return path.equals(List.of("title"));
        return NAMES.contains(last);
    }

    private static List<String> append(List<String> path, String key) {
        var result = new ArrayList<>(path);
        result.add(key);
        return result;
    }

    private static int compare(String file, List<String> path, Object before, Object after) throws Exception {
        int changes = 0;
        if (before instanceof JSONObject a && after instanceof JSONObject b) {
            if (a.length() != b.length()) throw new IllegalStateException("Object size changed: " + file + path);
            var keys = a.keys();
            while (keys.hasNext()) {
                String key = (String) keys.next();
                changes += compare(file, append(path, key), a.get(key), b.get(key));
            }
        } else if (before instanceof JSONArray a && after instanceof JSONArray b) {
            if (a.length() != b.length()) throw new IllegalStateException("Array size changed: " + file + path);
            for (int i = 0; i < a.length(); i++) changes += compare(file, append(path, "[" + i + "]"), a.get(i), b.get(i));
        } else if (!before.equals(after)) {
            if (!(before instanceof String && after instanceof String && textMayChange(file, path))) {
                throw new IllegalStateException("Unexpected data change: " + file + " " + path);
            }
            changes++;
        }
        return changes;
    }

    private static JSONObject load(Path root, String name) throws Exception {
        try (var input = Files.newInputStream(root.resolve(name))) {
            return LoadingUtils.o00000(name, input);
        }
    }

    public static void main(String[] args) throws Exception {
        if (args.length != 1) throw new IllegalArgumentException("Pass the prepared state directory");
        Path state = Path.of(args[0]);
        var manifest = new JSONObject(Files.readString(state.resolve("manifest.json")));
        var names = manifest.keys();
        int files = 0;
        int fields = 0;
        while (names.hasNext()) {
            String name = (String) names.next();
            if (!name.matches(".*\\.(json|variant|skin|skill|faction)")) continue;
            fields += compare(name, List.of(), load(state.resolve("before"), name), load(state.resolve("candidate"), name));
            files++;
        }
        if (files == 0 || fields == 0) throw new IllegalStateException("No localized data was verified");
        System.out.printf("Game loader verified %d specifications and %d changed text fields.%n", files, fields);
    }
}
