"""Load RC9 display text by original archive, class, constant-pool index and SHA-256."""
from collections import defaultdict
import gzip
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZipFile

from catalog import identity, string_constants
from patch import keep_placeholders, require

DICTIONARY = Path(__file__).resolve().parent / "locale" / "base-ui-extra.json.gz"


def reviewed(archive_name, data):
    with gzip.open(DICTIONARY, "rt", encoding="utf-8") as stream:
        dictionary = json.load(stream)
    require(sha256(data).hexdigest() == dictionary["archives"][archive_name],
            f"Unsupported original archive: {archive_name}")
    result = defaultdict(dict)
    with ZipFile(BytesIO(data)) as archive:
        for cls, entries in dictionary["classes"].get(archive_name, {}).items():
            require(cls.startswith("com/fs/starfarer/") and cls.endswith(".class"), f"Unexpected class: {cls}")
            constants = dict(string_constants(archive.read(cls)))
            target = cls.removeprefix("com/fs/starfarer/").removesuffix(".class")
            for index, key in entries:
                source = constants[index]
                require(identity(source) == key, f"Original UI constant mismatch: {cls}/{index}")
                translation = dictionary["text"][key]
                keep_placeholders(source, translation)
                require(all(source.count(mark) == translation.count(mark) for mark in ("\x01", "\x02")),
                        f"Concatenation argument mismatch: {cls}/{index}")
                result[target][source] = translation
    return result
