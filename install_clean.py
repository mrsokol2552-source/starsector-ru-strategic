"""Prepare, apply or roll back the standalone RC9 localization."""

import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from build_clean_core import build
from patch import atomic_write, deploy_files, digest, local_path, require


def prepare(core, state, display, body):
    from font_atlas import BODY_BLOB, DISPLAY_BLOB, extend_all, launcher_buttons, verified_font

    require(not (state / "manifest.json").exists(), "Select a separate state directory for a new build")
    display = verified_font(display, DISPLAY_BLOB)
    body = verified_font(body, BODY_BLOB)
    state.mkdir(parents=True, exist_ok=True)
    fonts = core / "graphics" / "fonts"
    expected = {}
    for line in Path(__file__).with_name("rc9-files.sha256").read_text(encoding="utf-8").splitlines():
        checksum, name = line.split("  ", 1)
        require(name not in expected, f"Duplicate baseline entry: {name}")
        expected[name] = checksum
        require(digest(local_path(core, name).read_bytes()) == checksum, f"Unexpected clean RC9 file: {name}")

    with TemporaryDirectory(prefix=".prepare-", dir=state) as staging:
        stage = Path(staging)
        overlay = stage / "candidate"
        build(core, overlay)
        font_overlay = overlay / "graphics" / "fonts"
        font_names = [path.name for path in map(Path, expected) if path.parent == Path("graphics/fonts")
                      and path.suffix == ".fnt"]
        count, _ = extend_all(fonts, font_overlay, display, body, font_names=font_names)
        launcher_buttons(core / "graphics/ui", overlay / "graphics/ui", display)
        require(count > 0, "No original font files found")

        manifest = {}
        for file in sorted(overlay.rglob("*")):
            if not file.is_file():
                continue
            relative = file.relative_to(overlay)
            before = (core / relative).read_bytes()
            after = file.read_bytes()
            manifest[relative.as_posix()] = {"before": digest(before), "after": digest(after)}
            atomic_write(stage / "before" / relative, before)

        require(set(expected) == set(manifest), "The overlay and the supported file list differ")
        require(all(manifest[name]["before"] == checksum for name, checksum in expected.items()),
                "An original file changed during preparation")
        for filename in manifest:
            atomic_write(state / "before" / filename, (stage / "before" / filename).read_bytes())
            atomic_write(state / "candidate" / filename, (overlay / filename).read_bytes())
        atomic_write(state / "manifest.json", (json.dumps(manifest, indent=2, sort_keys=True) + "\n").encode("utf-8"))
    print(f"Fonts extended: {count}. Files staged: {len(manifest)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("prepare", "install", "restore"))
    parser.add_argument("core", type=Path, help="Path to starsector-core")
    parser.add_argument("state", type=Path, help="Local directory for the patch and rollback files")
    parser.add_argument("--display", type=Path, help="Original Exo 2 variable font")
    parser.add_argument("--body", type=Path, help="Original Golos Text variable font")
    args = parser.parse_args()
    core = args.core.resolve(strict=True)
    state = args.state.resolve()
    require(not state.is_relative_to(core) and not core.is_relative_to(state),
            "Select a state directory separate from the game core")
    if args.action == "prepare":
        require(args.display is not None and args.body is not None, "Set both font paths to build")
        prepare(core, state, args.display, args.body)
    else:
        manifest = json.loads((state / "manifest.json").read_text(encoding="utf-8"))
        require(bool(manifest), "The manifest contains no files")
        expected = {name: hashes["before"] for name, hashes in manifest.items()}
        candidates = {name: hashes["after"] for name, hashes in manifest.items()}
        deploy_files(core, state, expected, args.action == "restore", candidates)


if __name__ == "__main__":
    main()
