"""Apply hash-pinned Russian dictionaries to staged copies of the strategic mods."""

import argparse
import base64
from collections import Counter
import csv
from functools import lru_cache
import gzip
from hashlib import sha256
from io import BytesIO, StringIO
import json
from pathlib import Path
import re
from tempfile import NamedTemporaryFile
from zipfile import ZipFile

from pet_ui_hooks import TARGETS as PET_DISPLAY_CLASSES, patch_display
from rule_text import replace_arguments

ROOT = Path(__file__).resolve().parent
DICT = ROOT / "locale" / "mods.json.gz"
JSON_TOKEN = re.compile(
    r'"(?:\\.|[^"\\])*"|#[^\r\n]*|//[^\r\n]*|/\*[\s\S]*?\*/|[{}\[\],:]|[^\s{}\[\],:"#/]+', re.DOTALL
)
OPTION = re.compile(r"^([ \t]*(?:-?\d+:)?[ \t]*[A-Za-z_][\w.$-]*:)([^:\r\n]*)$")
POOL_SIZE = {3: 4, 4: 4, 5: 8, 6: 8, 7: 2, 8: 2, 9: 4, 10: 4, 11: 4, 12: 4,
             15: 3, 16: 2, 17: 4, 18: 4, 19: 2, 20: 2}


def digest(raw):
    return sha256(raw).hexdigest()


def text_key(value):
    return digest(value.encode("utf-8"))


def editable_text(value):
    return re.sub(r"[\udc80-\udcff]", lambda m: bytes([ord(m[0]) - 0xdc00]).decode("cp1252", "replace"), value)


def replace_options(value, change):
    out = []
    for line in value.splitlines(keepends=True):
        label = line.rstrip("\r\n")
        match = OPTION.fullmatch(label)
        if match:
            revised = change(match[2])
            if revised != match[2]:
                if "\n" in revised or "\r" in revised:
                    raise ValueError("Перевод пункта диалога содержит перевод строки")
                label = match[1] + re.sub(r"[ \t]*:[ \t]*", " - ", revised)
        out.append(label + line[len(line.rstrip("\r\n")):])
    return "".join(out)


def csv_data(data, spec, change):
    encoding = "utf-8-sig" if data.startswith(b"\xef\xbb\xbf") else "utf-8"
    text = data.decode(encoding, "surrogateescape")
    lines = list(StringIO(text, newline=""))
    reader = csv.reader(StringIO(text, newline=""))
    header = next(reader)
    selected = [(header.index(name), name) for name in spec["columns"]]
    key = header.index("id") if "id" in header else 0
    expected = [header]
    output = lines[:reader.line_num]
    start = reader.line_num
    for row in reader:
        end = reader.line_num
        original = list(row)
        if key < len(row) and row[key].strip() and not row[key].lstrip().startswith("#"):
            for idx, name in selected:
                if idx >= len(row) or not row[idx].strip():
                    continue
                if name == "options":
                    row[idx] = replace_options(row[idx], change)
                elif name == "script":
                    def change_arg(arg):
                        result = change(arg.text)
                        return result if result == arg.text else re.sub(r'(?<!\\)"', '«', result)
                    row[idx] = replace_arguments(row[idx], change_arg)
                elif name == "defaultValue" and row[header.index("fieldType")].lower() not in ("header", "text"):
                    continue
                else:
                    row[idx] = change(row[idx])
        expected.append(row)
        if row == original:
            output.extend(lines[start:end])
        else:
            buffer = StringIO(newline="")
            ending = "\r\n" if lines[end - 1].endswith("\r\n") else "\n"
            csv.writer(buffer, lineterminator=ending).writerow(row)
            output.append(buffer.getvalue())
        start = end
    result = "".join(output)
    if list(csv.reader(StringIO(result, newline=""))) != expected:
        raise ValueError("Изменилась структура CSV")
    return result.encode(encoding, "surrogateescape")


def json_data(data, spec, change):
    text = data.decode("utf-8", "surrogateescape")
    tokens = [m for m in JSON_TOKEN.finditer(text) if not m[0].startswith(("#", "//", "/*"))]
    selected_keys = set(spec.get("keys", ()))
    out = []
    start = 0
    containers = []
    protected = spec.get("keep", {})
    verified = set()
    for index, token in enumerate(tokens):
        raw = token[0]
        prev = tokens[index - 1][0] if index else None
        key = tokens[index - 2][0].strip('"') if index >= 2 and prev == ":" else None
        if raw in ("{", "["):
            containers.append(key)
        elif raw in ("}", "]") and containers:
            containers.pop()
        if containers and key in protected.get(containers[-1], {}):
            expected = protected[containers[-1]][key]
            if json.loads(raw) != expected:
                raise ValueError(f"Изменилось исходное имя объекта: {containers[-1]}.{key}")
            verified.add((containers[-1], key))
            continue
        if not raw.startswith('"') or index + 1 < len(tokens) and tokens[index + 1][0] == ":":
            continue
        prev = tokens[index - 1][0] if index else None
        spoken_line = (spec.get("dialogues") and len(containers) > 1 and containers[-2] == "lines"
                       and index >= 3 and prev == "," and tokens[index - 3][0] == "[")
        if not (spec.get("all") or spoken_line or key in selected_keys):
            continue
        try:
            visible = json.loads(raw, strict=False)
        except ValueError:
            continue
        result = change(visible)
        if result != visible:
            replacement = json.dumps(result, ensure_ascii=False)
            if json.loads(replacement) != result:
                raise ValueError("Ошибка экранирования JSON")
            out.extend((text[start:token.start()], replacement))
            start = token.end()
    required = {(group, key) for group, names in protected.items() for key in names}
    if verified != required:
        raise ValueError("Не найдены защищённые имена объектов сектора")
    return ("".join(out) + text[start:]).encode("utf-8", "surrogateescape")


def class_data(data, chosen, change, display_class=None):
    count = int.from_bytes(data[8:10], "big")
    pos = 10
    i = 1
    strings = []
    utf = {}
    while i < count:
        tag = data[pos]
        pos += 1
        if tag == 1:
            size = int.from_bytes(data[pos:pos + 2], "big")
            utf[i] = data[pos + 2:pos + 2 + size]
            pos += 2 + size
        else:
            if tag == 8:
                strings.append((pos, int.from_bytes(data[pos:pos + 2], "big")))
            pos += POOL_SIZE[tag]
        i += 2 if tag in (5, 6) else 1
    pool = bytearray(data[:pos])
    added = []
    for offset, target in strings:
        raw = utf[target]
        if digest(raw) not in chosen:
            continue
        original = raw.decode("utf-8")
        revised = change(original)
        if revised == original:
            continue
        encoded = revised.encode("utf-8")
        if len(encoded) > 65535 or count + len(added) >= 65534 or not all(0 < ord(c) <= 0xffff for c in revised):
            raise ValueError("Строка не помещается в constant pool")
        pool[offset:offset + 2] = (count + len(added)).to_bytes(2, "big")
        added.append(b"\x01" + len(encoded).to_bytes(2, "big") + encoded)
    body = patch_display(display_class, data[pos:], count, added) if display_class else data[pos:]
    if count + len(added) > 65535:
        raise ValueError("Переполнен constant pool")
    pool[8:10] = (count + len(added)).to_bytes(2, "big")
    return bytes(pool) + b"".join(added) + body


def jar_data(data, spec, change):
    output = BytesIO()
    different = False
    with ZipFile(BytesIO(data)) as source, ZipFile(output, "w") as target:
        for entry in source.infolist():
            content = source.read(entry)
            chosen = set(spec["classes"].get(entry.filename, ()))
            scoped = set(spec.get("scoped", {}).get(entry.filename, ()))
            display_class = entry.filename if spec.get("pet_display") and entry.filename in PET_DISPLAY_CLASSES else None
            if scoped:
                def change_class(text):
                    if text_key(text) not in scoped:
                        return change(text)
                    key = entry.filename + "\0" + text
                    revised = change(key)
                    if revised == key:
                        raise ValueError(f"Отсутствует перевод строки интерфейса: {entry.filename}")
                    return revised
                revised = class_data(content, chosen | scoped, change_class, display_class)
            elif chosen or display_class:
                revised = class_data(content, chosen, change, display_class)
            else:
                revised = content
            different |= revised != content
            content = revised
            # Preserve original metadata and store deterministically across zlib versions.
            entry.compress_type = 0
            target.writestr(entry, content)
        target.comment = source.comment
    return output.getvalue() if different else data


def plain_text(data, spec, change):
    text = data.decode("utf-8", "surrogateescape")
    parts = re.split(r"(\r\n|\r|\n)", text)
    for index in range(0, len(parts), 2):
        parts[index] = change(parts[index])
    return "".join(parts).encode("utf-8", "surrogateescape")


def transform(data, spec, change):
    if spec["type"] == "image":
        return base64.b64decode(spec["png"], validate=True)
    return {"csv": csv_data, "json": json_data, "jar": jar_data, "text": plain_text}[spec["type"]](data, spec, change)


@lru_cache(maxsize=1)
def dictionary():
    with gzip.open(DICT, "rt", encoding="utf-8") as stream:
        data = json.load(stream)
    if data["format"] != 1:
        raise ValueError("Неизвестный формат словаря")
    return data


def atomic_write(path, data):
    with NamedTemporaryFile(dir=path.parent, prefix=".ru-mod-", delete=False) as stream:
        pending = Path(stream.name)
        try:
            stream.write(data)
        except BaseException:
            stream.close()
            pending.unlink(missing_ok=True)
            raise
    try:
        pending.replace(path)
    finally:
        pending.unlink(missing_ok=True)


def apply_mod(mod_dir):
    mod_dir = Path(mod_dir).resolve(strict=True)
    data = dictionary()
    info = (mod_dir / "mod_info.json").read_bytes()
    mod = next((name for name, item in data["mods"].items() if digest(info) == item["info"]), None)
    if mod is None:
        declared = re.search(rb'"id"\s*:\s*"([\w.-]+)"', info)
        if declared and declared[1].decode() in data["mods"]:
            raise ValueError(f"Версия {declared[1].decode()} отличается от версии словаря")
        return {"mod": mod_dir.name, "status": "unsupported", "files": 0, "references": 0}

    manifest = data["mods"][mod]
    changed = Counter()

    def change(text):
        key = text_key(editable_text(text))
        if key in data["strings"]:
            changed[key] += 1
            return data["strings"][key]
        return text

    pending = []
    for name, spec in manifest["files"].items():
        target = (mod_dir / name).resolve(strict=True)
        if not target.is_relative_to(mod_dir):
            raise ValueError(f"Путь за пределами мода: {name}")
        original = target.read_bytes()
        checksum = digest(original)
        if checksum == spec["after"]:
            continue
        if checksum != spec["before"]:
            raise ValueError(f"Неожиданная контрольная сумма: {mod}/{name}")
        revised = transform(original, spec, change)
        if digest(revised) != spec["after"]:
            raise ValueError(f"Не совпала контрольная сумма результата: {mod}/{name}")
        pending.append((target, revised))
    for target, revised in pending:
        atomic_write(target, revised)
    return {"mod": mod, "status": "translated" if pending else "current",
            "files": len(pending), "references": sum(changed.values())}


def apply_all(mods_dir):
    return [apply_mod(folder) for folder in sorted(Path(mods_dir).iterdir()) if (folder / "mod_info.json").is_file()]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("apply", "apply-all"))
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    print(json.dumps((apply_mod if args.action == "apply" else apply_all)(args.directory), ensure_ascii=False))


if __name__ == "__main__":
    main()
