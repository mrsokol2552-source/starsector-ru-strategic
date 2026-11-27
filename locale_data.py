"""Apply the release translation dictionaries to visible fields of the locally built RC9 data."""

from collections import Counter
import gzip
import json
from pathlib import Path

from catalog import TABLE_COLUMNS, identity
from patch import TOKEN as JSON_STRING, fit_fonts, keep_placeholders, require
from table_patch import render_table

ROOT = Path(__file__).resolve().parent


def apply_display_strings(raw):
    translations = json.loads((ROOT / "locale" / "encounters.json").read_text(encoding="utf-8"))
    seen = set()
    lines = []
    for line in raw.decode("utf-8").splitlines(keepends=True):
        tokens = [] if line.lstrip().startswith(("#", "//")) else list(JSON_STRING.finditer(line))
        if len(tokens) == 2:
            value = tokens[1]
            original = json.loads(value.group())
            key = identity(original)
            if key in translations:
                text = fit_fonts(translations[key])
                keep_placeholders(original, text)
                line = line[:value.start()] + json.dumps(text, ensure_ascii=False) + line[value.end():]
                seen.add(key)
        lines.append(line)
    require(seen == set(translations), "Encounter text does not match this game version")
    return "".join(lines).encode("utf-8")


def apply_csv(core, processed):
    with gzip.open(ROOT / "locale" / "campaign.json.gz", "rt", encoding="utf-8") as stream:
        entries = json.load(stream)
    translations = {(None, None, key): value for key, value in entries.items()}
    seen = Counter()
    for name, columns in TABLE_COLUMNS.items():
        raw = processed[name] if name in processed else (core / name).read_bytes()
        data, changed = render_table(raw, name, columns, translations, seen)
        if changed:
            processed[name] = data
    require(len(seen) == len(translations), f"Unused bulk translations: {len(translations) - len(seen)}")
    print(f"Bulk CSV: {sum(seen.values())} display references, {len(seen)} unique translations")
