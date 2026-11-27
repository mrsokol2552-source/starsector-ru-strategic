"""Extend Starsector's single-page BMFonts with Cyrillic glyphs."""

import argparse
from collections import defaultdict
from hashlib import sha1, sha256
from pathlib import Path
import re
from statistics import median

from PIL import Image, ImageDraw, ImageFont
from pixel_cyrillic import ROWS, glyph as pixel_glyph

DISPLAY_BLOB = "9cb20188a07687580312d2099e6c79ca8ecb7b58"
BODY_BLOB = "7b0910806bc5fb676537ef04cf14bfeef301c593"
EXTRA = {1025, 1105, *range(1040, 1104), *map(ord, "«»„“”‘’–—…№")}
FIELDS = re.compile(r"(\w+)=(-?\d+)(?=\s|$)")
ATLAS = re.compile(r'^page id=0 file="([^"]+)"\s*$', re.MULTILINE)


def fields(line):
    return {key: int(value) for key, value in FIELDS.findall(line)}


def verified_font(path, expected):
    data = path.read_bytes()
    if sha1(f"blob {len(data)}\0".encode("ascii") + data).hexdigest() != expected:
        raise ValueError(f"Unexpected typeface: {path}")
    return path


def measure_font(path, target_height, weight):
    font = ImageFont.truetype(str(path), max(5, target_height))
    font.set_variation_by_axes([weight])
    _, top, _, bottom = font.getbbox("H", anchor="ls")
    size = max(5, round(font.size * target_height / max(1, bottom - top)))
    font = ImageFont.truetype(str(path), size)
    font.set_variation_by_axes([weight])
    return font


def extend_font(source, lines, page, original_size, start_row, display, body):
    info = fields(next(line for line in lines if line.startswith("info ")))
    common = fields(next(line for line in lines if line.startswith("common ")))
    if common["pages"] != 1 or (common["scaleW"], common["scaleH"]) != original_size:
        raise ValueError(f"Unexpected single-page atlas geometry: {source}")

    characters_index = next(i for i, line in enumerate(lines) if line.startswith("chars count="))
    characters_end = characters_index + 1
    original = {}
    while characters_end < len(lines) and lines[characters_end].startswith("char "):
        glyph = fields(lines[characters_end])
        original[glyph["id"]] = glyph
        characters_end += 1
    needed = sorted(EXTRA - set(original))
    if not needed:
        return lines, page, start_row, 0

    guides = [original[ord(letter)] for letter in "HAX"]
    height = max(4, round(median(g["height"] for g in guides)))
    bold = info.get("bold", 0) or "bold" in source.stem.lower()
    typeface = display if source.name.lower().startswith(("orbitron", "victor")) else body
    font = measure_font(typeface, height, 650 if bold else 400)
    monochrome = source.name.lower().startswith("victor")
    x_scale = max(0.78, min(1.28, median(g["xadvance"] for g in guides) / font.getlength("H")))

    glyphs = []
    x, y, line_height = 1, start_row, 0
    for cp in needed:
        letter = chr(cp)
        if monochrome and letter.upper() in ROWS:
            # Victor renders the original Latin alphabet in small capitals.
            letter = letter.upper()
        left, top, right, bottom = font.getbbox(letter, anchor="ls")
        glyph_width, glyph_height = max(1, right - left), max(1, bottom - top)
        bitmap = Image.new("L", (glyph_width, glyph_height))
        ImageDraw.Draw(bitmap).text((-left, -top), letter, anchor="ls", font=font, fill=255)
        advance = max(1, round(font.getlength(letter) * x_scale))
        glyph_width = max(1, round(glyph_width * x_scale))
        bitmap = bitmap.resize((glyph_width, glyph_height), Image.Resampling.LANCZOS)
        if monochrome:
            bitmap = bitmap.point(lambda level: 255 if level >= 105 else 0)
            if height <= 7 and letter in ROWS:
                bitmap = pixel_glyph(letter)
                glyph_width, glyph_height = bitmap.size
                advance = glyph_width + 1
                left, top = 0, -glyph_height
        if glyph_width + 2 > page.width:
            raise ValueError(f"A glyph is wider than the atlas: {source}")
        if x + glyph_width + 1 > page.width:
            x, y, line_height = 1, y + line_height + 1, 0
        if y + glyph_height + 1 > page.height:
            larger = Image.new("RGBA", (page.width, page.height * 2))
            larger.paste(page, (0, 0))
            page = larger
        image = Image.new("RGBA", bitmap.size, (255, 255, 255, 0))
        image.putalpha(bitmap)
        page.paste(image, (x, y))
        glyphs.append(
            f"char id={cp:<5} x={x:<4} y={y:<4} width={glyph_width:<4} height={glyph_height:<4} "
            f"xoffset={round(left * x_scale):<4} yoffset={common['base'] + top:<4} xadvance={advance:<4} "
            "page=0 chnl=15"
        )
        x += glyph_width + 1
        line_height = max(line_height, glyph_height)

    lines[characters_index] = f"chars count={len(original) + len(glyphs)}"
    return lines[:characters_end] + glyphs + lines[characters_end:], page, y + line_height + 1, len(glyphs)


def extend_all(source, target, display, body, font_names=None):
    groups = defaultdict(list)
    inputs = source.glob("*.fnt") if font_names is None else (source / name for name in font_names)
    for path in sorted(inputs):
        text = path.read_bytes().decode("cp1252")
        name = ATLAS.search(text)[1]
        if Path(name).name != name:
            raise ValueError(f"Unexpected atlas filename: {name}")
        groups[name].append((path, text.splitlines()))

    target.mkdir(parents=True, exist_ok=True)
    count = glyph_count = 0
    for name, aliases in groups.items():
        with Image.open(source / name) as original:
            page = original.convert("RGBA")
        size = page.size
        row = size[1] + 1
        extended = []
        for path, lines in aliases:
            lines, page, row, added = extend_font(path, lines, page, size, row, display, body)
            extended.append((path, lines))
            count += bool(added)
            glyph_count += added

        if page.size == size:
            continue
        page.save(target / name)
        for path, lines in extended:
            output = re.sub(r"(?m)^(common .*?\bscaleH=)\d+", rf"\g<1>{page.height}",
                            "\n".join(lines) + "\n", count=1)
            (target / path.name).write_bytes(output.encode("cp1252"))
    return count, glyph_count


def launcher_buttons(source, target, display):
    hashes = ("b8523351fbb1c93204c9f7805c8b16389bfd235a238f763aa2decbbeac508ac8",
              "ae53c13e7df1223381ea276f5360636ed5e1b58645291d65a864f4599ffa1ea5")
    font = measure_font(display, 14, 650)
    target.mkdir(parents=True, exist_ok=True)
    for state, checksum in enumerate(hashes):
        name = f"play_button{state}.png"
        path = source / name
        if sha256(path.read_bytes()).hexdigest() != checksum:
            raise ValueError(f"Unexpected RC9 launcher button: {path}")
        with Image.open(path) as original:
            button = original.convert("RGBA")
        # The stock fill is uniform across the centre of each scanline.
        draw = ImageDraw.Draw(button)
        for y in range(4, 28):
            draw.line((13, y, 159, y), fill=button.getpixel((10, y)))
        color = (195, 246, 255) if state else (139, 226, 255)
        draw.text((86, 16), "Играть", font=font, anchor="mm", fill=color,
                  stroke_width=1, stroke_fill=(16, 104, 226))
        button.save(target / name)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--display", type=Path, required=True, help="Original Exo 2 variable font")
    parser.add_argument("--body", type=Path, required=True, help="Original Golos Text variable font")
    options = parser.parse_args()
    display = verified_font(options.display, DISPLAY_BLOB)
    body = verified_font(options.body, BODY_BLOB)
    source = options.original.resolve(strict=True)
    target = options.output.resolve()
    if target == source:
        raise ValueError("Select a separate output directory")
    count, glyphs = extend_all(source, target, display, body)
    print(f"Extended fonts: {count}, added glyphs: {glyphs}")


if __name__ == "__main__":
    main()
