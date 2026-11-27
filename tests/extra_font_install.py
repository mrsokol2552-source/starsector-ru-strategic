"""Exercise install and restore with two additional player-provided font descriptors."""

import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory


EXTRA_NAMES = ("outine thickness.fnt", "true type hinting.fnt")


def test_distribution(exe, official_core, temporary_parent, extra_from=None):
    repo = Path(__file__).resolve().parents[1]
    pinned = {}
    for line in (repo / "rc9-files.sha256").read_text().splitlines():
        checksum, name = line.split("  ", 1)
        pinned[name] = checksum
    with TemporaryDirectory(prefix="ru-font-regression-", dir=temporary_parent) as folder:
        game = Path(folder)
        core = game / "starsector-core"
        shutil.copytree(official_core, core)
        fonts = core / "graphics/fonts"
        supplied = {}
        for name in EXTRA_NAMES:
            source = (extra_from / name) if extra_from else (official_core / "graphics/fonts/arial10.fnt")
            supplied[name] = source.read_bytes()
            (fonts / name).write_bytes(supplied[name])

        subprocess.run([exe, "install", "--game", game, "--vanilla-only"], check=True)
        state = game / ".starsector-ru-strategic"
        receipt = json.loads((state / "active.json").read_text(encoding="utf-8"))
        manifest = json.loads((state / receipt["session"] / "core/manifest.json").read_text(encoding="utf-8"))
        assert {name: entry["before"] for name, entry in manifest.items()} == pinned
        assert all((fonts / name).read_bytes() == data for name, data in supplied.items())
        subprocess.run([exe, "verify", "--game", game], check=True)
        subprocess.run([exe, "restore", "--game", game], check=True)
        assert all((fonts / name).read_bytes() == data for name, data in supplied.items())
        for name, expected in pinned.items():
            with (core / name).open("rb") as stream:
                assert hashlib.file_digest(stream, "sha256").hexdigest() == expected, name
    print(f"PASS: {len(supplied)} external fonts preserved during install and restore; {len(pinned)} stock files restored.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("exe", type=Path)
    parser.add_argument("official_core", type=Path)
    parser.add_argument("--temporary-parent", type=Path)
    parser.add_argument("--extra-from", type=Path, help="optional directory containing the two external font files")
    args = parser.parse_args()
    test_distribution(args.exe.resolve(strict=True), args.official_core.resolve(strict=True), args.temporary_parent, args.extra_from)
