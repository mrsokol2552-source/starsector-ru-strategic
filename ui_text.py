"""Bind translations to verified display strings, leaving similarly named engine keys intact."""

import argparse
from collections import defaultdict
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZipFile

from catalog import identity, language, read_items, string_constants
from patch import atomic_write, keep_placeholders, require

PROJECT = Path(__file__).resolve().parent
JARS = ("starfarer_obf.jar", "starfarer.api.jar")


def inventory(evidence, originals, installed, target):
    by_class = defaultdict(list)
    for row in read_items(evidence):
        if not row["other"] and language(row["source"]) in ("en", "review", "mixed"):
            by_class[row["file"], row["class"]].append(row)
    entries = {}
    for jar in JARS:
        with ZipFile(originals / jar) as before, ZipFile(installed / jar) as after:
            for (archive, cls), rows in by_class.items():
                if archive != jar:
                    continue
                original = dict(string_constants(before.read(cls)))
                current = dict(string_constants(after.read(cls)))
                reverse = {text: index for index, text in original.items()}
                for row in rows:
                    text = row["source"]
                    index = reverse[text]
                    if current[index] != text:
                        continue
                    key = identity(text)
                    item = entries.setdefault(key, {"sha256": key, "source": text, "language": language(text),
                                                    "confidence": "visible", "file": jar, "id": cls,
                                                    "column": "display", "sites": []})
                    item["sites"].append([jar, cls, index])
    ordered = sorted(entries.values(), key=lambda x: (-len(x["sites"]), x["id"], x["source"]))
    atomic_write(target, "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in ordered).encode("utf-8"))
    print(f"Display text still at original values: {len(ordered)} unique, {sum(len(r['sites']) for r in ordered)} class bindings")


def reviewed(archive_name, data):
    path = PROJECT / "ui_translations.json"
    rows = json.loads(path.read_text(encoding="utf-8"))
    selections = defaultdict(dict)
    with ZipFile(BytesIO(data)) as jar:
        constants = {}
        for key, entry in rows.items():
            for archive, cls, index in entry["sites"]:
                if archive != archive_name:
                    continue
                if cls not in constants:
                    constants[cls] = dict(string_constants(jar.read(cls)))
                text = constants[cls][index]
                require(identity(text) == key, f"Original UI text changed: {cls}/{index}")
                translation = entry["ru"]
                keep_placeholders(text, translation)
                selections[cls.removeprefix("com/fs/starfarer/").removesuffix(".class")][text] = translation
    return selections


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("evidence", "originals", "installed", "target"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    inventory(args.evidence, args.originals, args.installed, args.target)
