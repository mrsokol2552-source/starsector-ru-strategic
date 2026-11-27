"""Render reviewed Russian CSV entries into a separate Starsector data overlay."""

import argparse
from collections import Counter
import csv
from io import StringIO
from pathlib import Path
import re

from catalog import TABLE_COLUMNS, VISIBLE_OPTION, csv_text, display_text, identity, read_items
from draft_llm import validate
from patch import atomic_write, fit_fonts, require
from rule_text import replace_arguments


def change_text(text, scope, translations, seen):
    visible = display_text(text)
    key = identity(visible)
    selector = (*scope, key)
    if selector not in translations:
        selector = (None, None, key)
    if selector not in translations:
        return text
    replacement = fit_fonts(translations[selector]).translate(str.maketrans({"“": "«", "”": "»", "„": "«"}))
    reason = validate(visible, replacement)
    require(reason is None, f"Invalid translation {key}: {reason}")
    seen[selector] += 1
    return replacement


def change_options(text, scope, translations, seen):
    result = []
    for line in text.splitlines(keepends=True):
        before = line.rstrip("\r\n")
        match = VISIBLE_OPTION.fullmatch(before)
        if not match:
            result.append(line)
            continue
        start = match.start("label")
        translated = change_text(match["label"], scope, translations, seen)
        require(not any(char in translated for char in "\r\n"), "Option label spans multiple lines")
        if translated != match["label"]:
            # Rules splits the entire line on ASCII colons before reading its priority and id.
            require(":" not in match["label"], "Option has an ambiguous source label")
            translated = re.sub(r"[ \t]*:[ \t]*", " - ", translated)
        result.append(before[:start] + translated + line[len(before):])
    return "".join(result)


def render_table(raw, filename, wanted_fields, translations, seen):
    text, encoding = csv_text(raw)
    reader = csv.reader(StringIO(text, newline=""))
    physical = list(StringIO(text, newline=""))
    header = next(reader)
    columns = {name: header.index(name) for name in wanted_fields}
    key_index = header.index("id") if "id" in header else 0
    output = physical[:reader.line_num]
    start = reader.line_num
    expected = [header]
    changed_count = 0
    for row in reader:
        end = reader.line_num
        original = row.copy()
        if len(row) > key_index and row[key_index].strip() and not row[key_index].lstrip().startswith("#"):
            for name, index in columns.items():
                if index >= len(row) or not row[index]:
                    continue
                if name == "options":
                    row[index] = change_options(row[index], (filename, name), translations, seen)
                elif name == "script":
                    def translated(arg):
                        result = change_text(arg.text, (filename, name), translations, seen)
                        if result == arg.text:
                            return result
                        # Keep the rule tokenizer inside the same quoted argument.
                        return re.sub(r'(?<!\\)"', r'\\"', result)
                    row[index] = replace_arguments(row[index], translated)
                else:
                    row[index] = change_text(row[index], (filename, name), translations, seen)
        if original == row:
            output.extend(physical[start:end])
        else:
            changed_count += 1
            stream = StringIO(newline="")
            terminator = "\r\n" if physical[end-1].endswith("\r\n") else "\n"
            csv.writer(stream, lineterminator=terminator).writerow(row)
            output.append(stream.getvalue())
        expected.append(row)
        start = end

    result = "".join(output)
    require(list(csv.reader(StringIO(result, newline=""))) == expected, "CSV failed its structural check")
    return result.encode(encoding, errors="surrogateescape"), changed_count


def render(core, target, translation_file, drafts):
    accepted = {"reviewed", "draft"} if drafts else {"reviewed"}
    translations = {}
    for record in read_items(translation_file):
        if record.get("status") in accepted:
            key = (record.get("file"), record.get("column"), record["sha256"])
            value = record["translation"]
            require(isinstance(value, str), f"No translation in {key}")
            require(translations.get(key, value) == value, f"Conflicting translations for {key}")
            translations[key] = value
    require(bool(translations), "No translations selected")

    updates = {}
    seen = Counter()
    for name, cols in TABLE_COLUMNS.items():
        source = core / name
        if not source.is_file():
            continue
        rendered, count = render_table(source.read_bytes(), name, cols, translations, seen)
        if count:
            updates[name] = (rendered, count)
    require(set(translations) <= set(seen), f"Unmatched translations: {len(set(translations) - set(seen))}")
    for name, (rendered, count) in updates.items():
        atomic_write(target / name, rendered)
        print(f"{name}: {count} rows")
    print(f"Rendered {sum(seen.values())} references to {len(seen)} translations")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("core", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("translations", type=Path)
    parser.add_argument("--drafts", action="store_true", help="Include drafts in a disposable test output")
    args = parser.parse_args()
    core = args.core.resolve(strict=True)
    output = args.output.resolve()
    require(output != core and not output.is_relative_to(core), "Select an output outside the installed game core")
    render(core, output, args.translations, args.drafts)


if __name__ == "__main__":
    main()
