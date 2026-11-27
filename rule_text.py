"""Locate quoted presentation arguments in Starsector campaign commands."""

from dataclasses import dataclass
import re

ARG = re.compile(r'"(?:\\.|[^"\\\r\n])*"|[^\s"]+')
COMMAND = re.compile(r'[ \t]*([A-Za-z][A-Za-z0-9_]*)')
POSITIONS = {
    "AddText": (0,), "AddTextSmall": (0,), "SetTooltip": (1,), "SetOptionText": (1,),
    "SetStoryOption": (4,), "AddBarEvent": (1, 2),
}
REMAINDER = {"Highlight": 0, "SetTextHighlights": 0, "SetTooltipHighlights": 1}


@dataclass(frozen=True)
class Argument:
    command: str
    number: int
    line: int
    start: int
    end: int
    text: str


def arguments(script):
    offset = 0
    for number, line in enumerate(script.splitlines(keepends=True), 1):
        head = COMMAND.match(line)
        if head and (head[1] in POSITIONS or head[1] in REMAINDER):
            command = head[1]
            end = head.end()
            pieces = []
            for index, token in enumerate(ARG.finditer(line, end)):
                if line[end:token.start()].strip():
                    pieces.clear()
                    break
                raw = token.group()
                end = token.end()
                if raw.startswith("#"):
                    break
                eligible = index in POSITIONS.get(command, ()) or command in REMAINDER and index >= REMAINDER[command]
                if raw.startswith('"') and eligible and raw[1:-1].strip():
                    pieces.append(Argument(command, index, number, offset + token.start() + 1,
                                           offset + token.end() - 1, raw[1:-1]))
            else:
                if line[end:].strip():
                    pieces.clear()
            yield from pieces
        offset += len(line)


def replace_arguments(script, translate):
    out = []
    start = 0
    for arg in arguments(script):
        result = translate(arg)
        if result == arg.text:
            continue
        if "\n" in result or "\r" in result or re.search(r'(?<!\\)"', result):
            raise ValueError(f"Invalid quoted argument {arg.command} on script line {arg.line}")
        if not ARG.fullmatch('"' + result + '"'):
            raise ValueError(f"Invalid script escape in {arg.command}")
        out.extend((script[start:arg.start], result))
        start = arg.end
    return "".join((*out, script[start:]))
