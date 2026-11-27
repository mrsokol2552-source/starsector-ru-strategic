"""Inventory visible Starsector text and prepare offline translation drafts."""

import argparse
from collections import Counter
import csv
from hashlib import sha256
import json
from io import StringIO
from pathlib import Path
import re
from zipfile import ZipFile

from patch import ENTRY_SIZE
from rule_text import arguments

RULES = "data/campaign/rules.csv"
DESCRIPTIONS = "data/strings/descriptions.csv"
TABLE_COLUMNS = {
    RULES: ("text", "options", "script"),
    "data/campaign/rules/askoniaCrisis2.csv": ("text", "options", "script"),
    DESCRIPTIONS: ("text1", "text2", "text3", "text4", "text5"),
    "data/campaign/abilities.csv": ("name", "desc"),
    "data/campaign/commodities.csv": ("name", "desc"),
    "data/campaign/industries.csv": ("name", "desc"),
    "data/campaign/market_conditions.csv": ("name", "desc"),
    "data/campaign/special_items.csv": ("name", "desc"),
    "data/campaign/submarkets.csv": ("name", "desc"),
    "data/campaign/reports.csv": ("subject", "summary", "assessment"),
    "data/characters/personalities.csv": ("name", "desc"),
    "data/characters/skills/aptitude_data.csv": ("name", "description"),
    "data/characters/skills/skill_data.csv": ("name", "description", "author"),
    "data/hullmods/hull_mods.csv": ("name", "desc", "short", "sModDesc"),
    "data/hulls/ship_data.csv": ("designation", "logistics n/a reason"),
    "data/hulls/wing_data.csv": ("role desc",),
    "data/shipsystems/ship_systems.csv": ("name",),
    # primaryRoleStr is also an internal Codex discriminator. WeaponLabels translates its display sites.
    "data/weapons/weapon_data.csv": ("name", "speedStr", "trackingStr", "turnRateStr",
                                     "accuracyStr", "customPrimary", "customAncillary"),
}
CYRILLIC = re.compile("[\u0400-\u04ff]")
ENGLISH_WORD = re.compile(r"\b[A-Za-z]+(?:'[A-Za-z]+)?\b")
ENGLISH_PHRASE = re.compile(r"\b[A-Za-z]{2,}(?:[ '-]+[A-Za-z]{2,}){3,}\b")
VISIBLE_OPTION = re.compile(r"^(?:[ \t]*-?\d+:)?[ \t]*[A-Za-z_][\w.$-]*:(?P<label>.*)$")
TOKEN = re.compile(
    r"\\[ntr]|https?://[^\s<>]+|</?[A-Za-z][^<>\r\n]*>|"
    r"\$(?:\{[A-Za-z_][\w.$]*\}|[A-Za-z_][\w.$]*)|"
    r"%(?:\d+\$)?[-+#0,(]*\d*(?:\.\d+)?[a-zA-Z%]|"
    r"\{(?:\d+|[A-Za-z_][\w.]*)\}|\b(?:XQTAG)\d+QX\b",
    re.ASCII,
)
SENTENCE_BOUNDARY = re.compile(r"(?<=[.!?]) +")
SINGLE_WORD = {
    "accept", "back", "begin", "cancel", "continue", "decline", "depart", "exit", "finish",
    "help", "leave", "next", "no", "proceed", "refuse", "retreat", "return", "skip", "yes",
}
JARS = ("starfarer_obf.jar", "starfarer.api.jar")


def identity(text):
    return sha256(text.encode("utf-8")).hexdigest()


def language(text):
    plain = TOKEN.sub("", text)
    words = ENGLISH_WORD.findall(plain)
    if CYRILLIC.search(plain):
        return "mixed" if ENGLISH_PHRASE.search(plain) else "ru"
    if len(words) >= 2 or words and words[0].lower() in SINGLE_WORD:
        return "en"
    return "review" if words else "neutral"


def entry(where, text, *, confidence):
    text = display_text(text)
    return {
        **where,
        "sha256": identity(text),
        "language": language(text),
        "confidence": confidence,
        "source": text,
    }


def csv_text(raw):
    encoding = "utf-8-sig" if raw.startswith(b"\xef\xbb\xbf") else "utf-8"
    return raw.decode(encoding, errors="surrogateescape"), encoding


def display_text(text):
    return re.sub(
        r"[\udc80-\udcff]",
        lambda char: bytes([ord(char.group()) - 0xdc00]).decode("cp1252", errors="replace"),
        text,
    )


def csv_entries(core, rel, columns):
    source = core / rel
    if not source.is_file():
        return
    text, _ = csv_text(source.read_bytes())
    with StringIO(text, newline="") as stream:
        rows = csv.DictReader(stream)
        key_field = "id" if "id" in rows.fieldnames else rows.fieldnames[0]
        seen = Counter()
        for row in rows:
            key = row.get(key_field) or ""
            if not key.strip() or key.lstrip().startswith("#"):
                continue
            row_key = (key, row.get("type", ""))
            seen[row_key] += 1
            where = {"file": rel, "id": key, "type": row_key[1], "occurrence": seen[row_key], "line": rows.line_num}
            for col in columns:
                value = row.get(col)
                if not value or not value.strip():
                    continue
                if col == "script":
                    for arg in arguments(value):
                        yield entry({**where, "column": col, "command": arg.command, "argument": arg.number,
                                     "script_line": arg.line}, arg.text, confidence="visible")
                elif col == "options":
                    for number, line in enumerate(value.splitlines(), 1):
                        match = VISIBLE_OPTION.fullmatch(line)
                        if match and match["label"].strip():
                            yield entry({**where, "column": col, "option_line": number},
                                        match["label"], confidence="visible")
                        elif line.strip() and not line.lstrip().startswith("#"):
                            yield entry({**where, "column": col, "option_line": number},
                                        line, confidence="unparsed-option")
                else:
                    yield entry({**where, "column": col}, value, confidence="visible")


def string_constants(data):
    pool_count = int.from_bytes(data[8:10], "big")
    pos, index = 10, 1
    utf8 = {}
    strings = []
    while index < pool_count:
        tag = data[pos]
        pos += 1
        if tag == 1:
            size = int.from_bytes(data[pos:pos + 2], "big")
            utf8[index] = data[pos + 2:pos + 2 + size].decode("utf-8", errors="replace")
            pos += 2 + size
        else:
            end = pos + ENTRY_SIZE[tag]
            if tag == 8:
                strings.append((index, int.from_bytes(data[pos:end], "big")))
            pos = end
        index += 2 if tag in (5, 6) else 1
    for index, utf8_index in strings:
        yield index, utf8[utf8_index]


def jar_entries(core, jar):
    with ZipFile(core / jar) as archive:
        for name in archive.namelist():
            if not name.endswith(".class"):
                continue
            for index, value in string_constants(archive.read(name)):
                if len(value) < 4 or "\ufffd" in value:
                    continue
                if value.startswith(("[", "com.", "com/", "data/", "graphics/", "sounds/", "saves/")):
                    continue
                if not ENGLISH_PHRASE.search(value) and language(value) not in ("ru", "mixed"):
                    if name.startswith("com/fs/starfarer/title/") and language(value) in ("en", "review"):
                        pass
                    else:
                        continue
                yield entry({"file": jar, "class": name, "index": index}, value, confidence="bytecode-review")


def export(core, output):
    counts = Counter()
    output.parent.mkdir(parents=True, exist_ok=True)
    pending = output.with_suffix(".tmp")
    groups = [
        *(csv_entries(core, file, fields) for file, fields in TABLE_COLUMNS.items()),
        *(jar_entries(core, jar) for jar in JARS),
    ]
    with pending.open("w", encoding="utf-8", newline="\n") as stream:
        for group in groups:
            for item in group:
                counts[(item["file"], item["confidence"], item["language"])] += 1
                stream.write(json.dumps(item, ensure_ascii=False) + "\n")
    pending.replace(output)
    for (file, confidence, lang), count in sorted(counts.items()):
        print(f"{file:<35} {confidence:<17} {lang:<8} {count:>5}")


def read_items(path):
    with path.open(encoding="utf-8") as stream:
        for line in stream:
            yield json.loads(line)


def draft(input_file, output_file, model, limit):
    import ctranslate2
    import sentencepiece

    existing = {item["sha256"] for item in read_items(output_file)} if output_file.exists() else set()
    pending = {}
    for item in read_items(input_file):
        if (item["confidence"] == "visible" and item["language"] == "en" and item["sha256"] not in existing
                and not item["source"].lstrip().startswith((">>", "(dev)"))):
            pending.setdefault(item["sha256"], item["source"])
    if limit:
        pending = dict(list(pending.items())[:limit])
    print(f"Pending unique English texts: {len(pending)}", flush=True)
    if not pending:
        return

    tokenizer = sentencepiece.SentencePieceProcessor(model_file=str(model / "sentencepiece.model"))
    translator = ctranslate2.Translator(str(model / "model"), device="cpu", compute_type="int8",
                                       intra_threads=4, inter_threads=2)
    output_file.parent.mkdir(parents=True, exist_ok=True)
    pairs = list(pending.items())
    totals = Counter()
    with output_file.open("a", encoding="utf-8", newline="\n") as stream:
        for start in range(0, len(pairs), 64):
            batch = pairs[start:start + 64]
            segments = []
            references = []
            for _, source in batch:
                original_tokens = []

                def protect(match):
                    original_tokens.append(match.group())
                    return f"XQTAG{len(original_tokens) - 1}QX"

                masked = TOKEN.sub(protect, source)
                segment_start = len(segments)
                for part in re.split(r"(\r\n|\n|\r)", masked):
                    if not part.strip() or part.strip() in ("OR", "AND"):
                        segments.append((part, None))
                        continue
                    sentences = SENTENCE_BOUNDARY.split(part)
                    for pos, sentence in enumerate(sentences):
                        if pos:
                            segments.append((" ", None))
                        if sentence:
                            segments.append((sentence, tokenizer.encode(sentence, out_type=str)))
                references.append((segment_start, len(segments), original_tokens))

            texts = [tokens for _, tokens in segments if tokens is not None and 0 < len(tokens) <= 130]
            guesses = iter(translator.translate_batch(texts, beam_size=3, max_batch_size=384,
                                                      batch_type="tokens", max_decoding_length=240))
            rendered = []
            for part, tokens in segments:
                if tokens is None:
                    rendered.append((part, True))
                elif not 0 < len(tokens) <= 130:
                    rendered.append((part, False))
                else:
                    rendered.append((tokenizer.decode(next(guesses).hypotheses[0]), True))

            for (key, source), (first, last, originals) in zip(batch, references, strict=True):
                fragments = rendered[first:last]
                result = "".join(part for part, _ in fragments)
                markers = [f"XQTAG{i}QX" for i in range(len(originals))]
                found = re.findall(r"XQTAG\d+QX", result)
                valid = sorted(found) == sorted(markers) and all(ok for _, ok in fragments)
                if valid:
                    for marker, original in zip(markers, originals, strict=True):
                        result = result.replace(marker, original, 1)
                    valid = (Counter(TOKEN.findall(result)) == Counter(TOKEN.findall(source))
                             and CYRILLIC.search(result) is not None)
                status = "draft" if valid else "needs-manual"
                totals[status] += 1
                stream.write(json.dumps(
                    {"sha256": key, "translation": result if valid else None, "status": status},
                    ensure_ascii=False,
                ) + "\n")
            stream.flush()
            if start % 512 == 0 or start + 64 >= len(pairs):
                print(f"{min(start + 64, len(pairs))}/{len(pairs)} {dict(totals)}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    inventory = sub.add_parser("inventory")
    inventory.add_argument("core", type=Path)
    inventory.add_argument("output", type=Path)
    translate = sub.add_parser("draft")
    translate.add_argument("input", type=Path)
    translate.add_argument("output", type=Path)
    translate.add_argument("model", type=Path)
    translate.add_argument("--limit", type=int)
    options = parser.parse_args()
    if options.action == "inventory":
        export(options.core, options.output)
    else:
        draft(options.input, options.output, options.model, options.limit)


if __name__ == "__main__":
    main()
