"""Locate string values in Starsector's JSON resources without rewriting their syntax."""

from dataclasses import dataclass
import json
import re

TOKEN = re.compile(
    r'\s+|\#[^\r\n]*|//[^\r\n]*|/\*[\s\S]*?\*/|"(?:\\[\s\S]|[^"\\])*"|'
    r'[{}\[\]:,;]|[^\s{}\[\]:,;#"/]+|/'
)


@dataclass(frozen=True)
class Leaf:
    keys: tuple
    text: str
    start: int
    end: int


def leaves(text):
    matches = TOKEN.finditer(text)

    def tokens():
        end = 0
        for match in matches:
            if match.start() != end:
                raise ValueError(f"Unrecognized resource syntax at offset {end}")
            end = match.end()
            word = match.group()
            if word.isspace() or word.startswith(("#", "//", "/*")):
                continue
            yield match
        if end != len(text):
            raise ValueError(f"Unrecognized text at offset {end}")

    stream = iter(tokens())

    def parse(first, keys):
        word = first.group()
        if word.startswith('"'):
            yield Leaf(keys, json.loads(word, strict=False), first.start(), first.end())
        elif word in ("{", "["):
            close = "}" if word == "{" else "]"
            index = 0
            for token in stream:
                part = token.group()
                if part == close:
                    return
                if part in (",", ";"):
                    continue
                if word == "{":
                    key = json.loads(part) if part.startswith('"') else part
                    if next(stream).group() != ":":
                        raise ValueError(f"Expected colon after {keys + (key,)}")
                    yield from parse(next(stream), (*keys, key))
                else:
                    yield from parse(token, (*keys, index))
                    index += 1
            raise ValueError(f"Missing {close} for {keys}")
        elif word in ("}", "]", ":", ","):
            raise ValueError(f"Unexpected token {word} at {keys}")

    yield from parse(next(stream), ())
    if any(token.group() != "," for token in stream):
        raise ValueError("Extra input after root")


def localized(data, select):
    encoding = "utf-8-sig" if data.startswith(b"\xef\xbb\xbf") else "utf-8"
    text = data.decode(encoding, "surrogateescape")
    output = []
    start = 0
    count = 0
    for leaf in leaves(text):
        value = select(leaf)
        if value is None or value == leaf.text:
            continue
        output.extend((text[start:leaf.start], json.dumps(value, ensure_ascii=False)))
        start = leaf.end
        count += 1
    output.append(text[start:])
    return "".join(output).encode(encoding, "surrogateescape"), count
