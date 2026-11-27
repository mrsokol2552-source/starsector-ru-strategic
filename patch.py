"""Build, install or roll back the local RC9 translation patch."""
import argparse
from collections import Counter
import csv
from hashlib import sha256
from io import BytesIO, StringIO
import json
import os
from pathlib import Path
import re
from struct import pack
from tempfile import NamedTemporaryFile
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from campaign_text import CAMPAIGN_API, CAMPAIGN_CLASSES
from data_text import NEW_GAME_RULES, STRINGS, TIPS, TOOLTIPS
from interface_text import API_CLASSES, CLASSES

PROJECT = Path(__file__).resolve().parent
FILES = {
    "starfarer_obf.jar": "23d9dfe2d4e86461cb2736473ba98ffed007694a6c65ba5ffeac1ee4ad94c7e7",
    "starfarer.api.jar": "1bbc9424da6974fd1d8a7f95d10dd890af4a31d034f5afaa15b992803d64b9a9",
    "data/strings/tips.json": "43e9649ea3ae645b8d50c852a25e6a9b485c6f89235e3dc1a8eddf9d611d7c00",
    "data/strings/tooltips.json": "d232915ecaa5a39e07e190867d84887d8ce791f352f0d4a81d23f6bbd9259424",
    "data/strings/strings.json": "ceae189e33961b6f1a5701b41b95a32133c01b3a9a0b0634dfad24d1aa522b47",
    "data/campaign/rules.csv": "0c9eb67554bfc6e9e1374b28c6eb713544eb22b971091148493c01166a0d5b9f",
}

TOKEN = re.compile(r'"(?:\\.|[^"\\])*"')
VARIABLE = re.compile(r"\$[a-zA-Z_][a-zA-Z_0-9]*")
FORMAT = re.compile(r"%(?:\d+\$)?([sd%])")
ENTRY_SIZE = {3: 4, 4: 4, 5: 8, 6: 8, 7: 2, 8: 2, 9: 4, 10: 4, 11: 4, 12: 4,
              15: 3, 16: 2, 17: 4, 18: 4, 19: 2, 20: 2}


def digest(data):
    return sha256(data).hexdigest()


def require(ok, message):
    if not ok:
        raise ValueError(message)


def keep_placeholders(old, new):
    require(Counter(VARIABLE.findall(old)) == Counter(VARIABLE.findall(new)), f"Variable mismatch: {old}")
    require(Counter(FORMAT.findall(old)) == Counter(FORMAT.findall(new)), f"Format mismatch: {old}")


def fit_fonts(text):
    return text.translate(str.maketrans({"…": "...", "—": "-", "–": "-"}))


def atomic_write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=path.parent, prefix=".ru-rc9-", delete=False) as temp:
        temp.write(data)
    pending = Path(temp.name)
    try:
        os.replace(pending, path)
    finally:
        pending.unlink(missing_ok=True)


def patch_class(data, translations, name, hooks=None):
    require(data.startswith(b"\xca\xfe\xba\xbe"), f"Not a class: {name}")
    remaining = {key.encode("utf-8"): (key, value) for key, value in translations.items()}
    pool_count = int.from_bytes(data[8:10], "big")
    offset = 10
    index = 1
    utf8 = {}
    strings = []
    while index < pool_count:
        tag = data[offset]
        offset += 1
        if tag == 1:
            size = int.from_bytes(data[offset:offset + 2], "big")
            offset += 2
            utf8[index] = data[offset:offset + size]
            offset += size
        else:
            end = offset + ENTRY_SIZE[tag]
            if tag == 8:
                strings.append((offset, int.from_bytes(data[offset:end], "big"), index))
            offset = end
        index += 2 if tag in (5, 6) else 1

    pool_end = offset
    body = bytearray(data[pool_end:])
    appended = []
    seen = set()
    output = bytearray(data[:pool_end])
    for reference, original_index, _ in strings:
        raw = utf8[original_index]
        if raw not in remaining:
            continue
        old, new = remaining[raw]
        keep_placeholders(old, new)
        # Redirect only the String entry. A Utf8 entry may also name a field or method.
        require(all(0 < ord(letter) <= 0xffff for letter in new), f"Unsupported characters in {new}")
        encoded = fit_fonts(new).encode("utf-8")
        replacement_index = pool_count + len(appended)
        require(replacement_index < 65534, f"Constant pool overflow in {name}")
        output[reference:reference + 2] = pack(">H", replacement_index)
        appended.append(b"\x01" + pack(">H", len(encoded)) + encoded)
        seen.add(raw)

    unmatched = set(remaining) - seen
    require(not unmatched, f"Missing text in {name}: {sorted(unmatched)!r}")
    # Match a particular ldc_w use when a literal is shared with configuration
    # keys or unrelated formatters. No instruction length or branch target changes.
    checkbox = "2d b2 02 61 01 b8 02 67"
    sites = {
        "com/fs/starfarer/launcher/opengl/GLLauncher.class": [
            (b"fullscreen", "Полный экран", "", checkbox), (b"sound", "Звук", "", checkbox),
        ],
        "com/fs/starfarer/loading/specs/O00o.class": [
            # getHullNameWithDashClassAndDesignation: name, comma, designation.
            (b" ", ", ", "b6 02 33 b8 01 df b7 01 2f", "b6 01 31 2a b6 02 1f"),
        ],
    }
    for old, new, prefix, suffix in sites.get(name, ()):
        indices = [index for _, target, index in strings if utf8[target] == old]
        require(len(indices) == 1, f"Unexpected display constants in {name}")
        lead = bytes.fromhex(prefix) + b"\x13"
        tail = bytes.fromhex(suffix)
        instruction = lead + pack(">H", indices[0]) + tail
        require(body.count(instruction) == 1, f"Unexpected display code in {name}")
        encoded = new.encode("utf-8")
        new_utf8 = pool_count + len(appended)
        require(new_utf8 + 1 < 65534, f"Constant pool overflow in {name}")
        appended.extend((b"\x01" + pack(">H", len(encoded)) + encoded, b"\x08" + pack(">H", new_utf8)))
        body = body.replace(instruction, lead + pack(">H", new_utf8 + 1) + tail)
    if hooks:
        output, body = hooks(name, output, body, pool_count, appended, utf8)
    output[8:10] = pack(">H", pool_count + len(appended))
    output.extend(b"".join(appended))
    output.extend(body)
    return bytes(output)


def patch_jar(data, translations, *, helpers=None, hook_targets=(), hooks=None):
    wanted = {f"com/fs/starfarer/{name}.class": changes for name, changes in translations.items()}
    for target in hook_targets:
        wanted.setdefault(target, {})
    result = BytesIO()
    with ZipFile(BytesIO(data)) as original, ZipFile(result, "w") as patched:
        require(set(wanted) <= set(original.namelist()), "A required class is missing")
        require(not any(n.startswith("META-INF/") and n.endswith((".SF", ".RSA", ".DSA", ".EC"))
                        for n in original.namelist()), "The JAR is signed")
        for entry in original.infolist():
            content = original.read(entry)
            if entry.filename in wanted:
                content = patch_class(content, wanted[entry.filename], entry.filename, hooks)
            patched.writestr(entry, content)
        for path, content in (helpers or {}).items():
            require(path not in original.namelist(), f"Display helper already exists: {path}")
            patched.writestr(ZipInfo(path), content, compress_type=ZIP_DEFLATED)
    with ZipFile(result) as patched:
        require(patched.testzip() is None, "The patched JAR failed its CRC check")
    return result.getvalue()


def patch_json(data, *, keyed=None, by_value=None, tips=None):
    remaining = dict(keyed or by_value or {})
    tip_count = 0
    output = []
    for line in data.decode("utf-8").splitlines(keepends=True):
        tokens = [] if line.lstrip().startswith(("#", "//")) else list(TOKEN.finditer(line))
        if tokens:
            value = tokens[-1]
            old = json.loads(value.group())
            replacement = None
            if tips is not None:
                require(tip_count < len(tips), "Too many tips")
                replacement = tips[tip_count]
                tip_count += 1
            elif len(tokens) == 2:
                key = json.loads(tokens[0].group()) if keyed else old
                replacement = remaining.pop(key, None)
            if replacement is not None:
                keep_placeholders(old, replacement)
                line = line[:value.start()] + json.dumps(fit_fonts(replacement), ensure_ascii=False) + line[value.end():]
        output.append(line)
    require(not remaining, f"Missing JSON strings: {sorted(remaining)}")
    if tips is not None:
        require(tip_count == len(tips), "Too few tips")
    return "".join(output).encode("utf-8")


def patch_rules(data):
    source = data.decode("utf-8")
    lines = source.splitlines(keepends=True)
    columns = csv.reader(StringIO(source, newline=""))
    changed = set()
    output = []
    start = 0
    expected = []
    for row in columns:
        end = columns.line_num
        raw = "".join(lines[start:end])
        start = end
        if row and row[0] in NEW_GAME_RULES:
            rule = row[0]
            changed.add(rule)
            for old, new in NEW_GAME_RULES[rule].items():
                require(raw.count(old) == 1, f"{rule}: expected one occurrence of {old!r}")
                keep_placeholders(old, new)
                new = fit_fonts(new)
                raw = raw.replace(old, new, 1)
                row = [field.replace(old, new, 1) for field in row]
        output.append(raw)
        expected.append(row)
    result = "".join(output)
    require(changed == set(NEW_GAME_RULES), "Missing character-creation rules")
    require(list(csv.reader(StringIO(result, newline=""))) == expected, "CSV fields changed unexpectedly")
    return result.encode("utf-8")


def prepare(source):
    baseline = {}
    for rel, expected in FILES.items():
        original = (source / rel).read_bytes()
        require(digest(original) == expected, f"Unexpected RC9 source: {source / rel}")
        baseline[rel] = original

    patched = {
        "starfarer_obf.jar": patch_jar(baseline["starfarer_obf.jar"], CLASSES | CAMPAIGN_CLASSES),
        "starfarer.api.jar": patch_jar(baseline["starfarer.api.jar"], API_CLASSES | CAMPAIGN_API),
        "data/strings/tips.json": patch_json(baseline["data/strings/tips.json"], tips=TIPS),
        "data/strings/tooltips.json": patch_json(baseline["data/strings/tooltips.json"], by_value=TOOLTIPS),
        "data/strings/strings.json": patch_json(baseline["data/strings/strings.json"], keyed=STRINGS),
        "data/campaign/rules.csv": patch_rules(baseline["data/campaign/rules.csv"]),
    }
    for rel in FILES:
        backup = PROJECT / "before" / rel
        if backup.exists():
            require(backup.read_bytes() == baseline[rel], f"Unexpected backup: {backup}")
        else:
            atomic_write(backup, baseline[rel])
        atomic_write(PROJECT / "candidate" / rel, patched[rel])
        print(f"{rel} {digest(patched[rel])}")


def local_path(base, relative):
    path = (base / relative).resolve()
    require(path.is_relative_to(base), f"Path outside the target directory: {relative}")
    return path


def deploy_files(target, state, expected_files, restore, candidate_hashes=None):
    changes = []
    before_root = (state / "before").resolve()
    candidate_root = (state / "candidate").resolve()
    for rel, expected in expected_files.items():
        path = local_path(target, rel)
        baseline = local_path(before_root, rel).read_bytes()
        require(digest(baseline) == expected, f"Unexpected backup for {rel}")
        candidate = local_path(candidate_root, rel).read_bytes()
        if candidate_hashes is not None:
            require(digest(candidate) == candidate_hashes[rel], f"Unexpected candidate for {rel}")
        current = path.read_bytes()
        previous, wanted = (candidate, baseline) if restore else (baseline, candidate)
        require(current in (previous, wanted), f"Unexpected current file: {path}")
        if current != wanted:
            changes.append((path, current, wanted))

    applied = []
    try:
        for path, current, wanted in changes:
            require(path.read_bytes() == current, f"File changed during deployment: {path}")
            atomic_write(path, wanted)
            applied.append((path, current))
        for path, _, wanted in changes:
            require(path.read_bytes() == wanted, f"Verification failed: {path}")
    except BaseException:
        for path, original in reversed(applied):
            atomic_write(path, original)
        raise
    print(f"Files {'restored' if restore else 'installed'}: {len(changes)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("prepare", "install", "restore"))
    parser.add_argument("core", type=Path, help="Path to starsector-core")
    options = parser.parse_args()
    core = options.core.resolve(strict=True)
    if options.action == "prepare":
        prepare(core)
    else:
        deploy_files(core, PROJECT, FILES, restore=options.action == "restore")


if __name__ == "__main__":
    main()
