"""Download pinned Starsector mod releases to a staging folder."""

import argparse
import contextlib
import filecmp
import hashlib
import json
import os
from pathlib import Path, PureWindowsPath
import re
import shutil
import stat
import subprocess
import tempfile
import time
from urllib.request import Request, urlopen
import zipfile


DEFAULT_LOCK = Path(__file__).with_name("strategic-lock.json")
CHUNK = 1024 * 1024


def sha256(path):
    value = hashlib.sha256()
    with path.open("rb") as stream:
        for part in iter(lambda: stream.read(CHUNK), b""):
            value.update(part)
    return value.hexdigest()


def archive_for(mod, cache):
    target = cache / mod["filename"]
    if target.is_file() and target.stat().st_size == mod["bytes"] and sha256(target) == mod["sha256"]:
        return target
    last_error = None
    for attempt in range(3):
        with tempfile.NamedTemporaryFile(dir=cache, suffix=".part", delete=False) as tmp:
            temporary = Path(tmp.name)
        try:
            request = Request(mod["url"], headers={"User-Agent": "Starsector-RU-Strategic/1"})
            print(f'{mod["name"]}: {mod["url"]}', flush=True)
            with urlopen(request, timeout=60) as incoming, temporary.open("wb") as output:
                if not incoming.geturl().lower().startswith("https://"):
                    raise ValueError("Download redirected outside HTTPS")
                length = 0
                for part in iter(lambda: incoming.read(CHUNK), b""):
                    length += len(part)
                    if length > mod["bytes"]:
                        raise ValueError("Archive exceeds its pinned size")
                    output.write(part)
            if length != mod["bytes"] or sha256(temporary) != mod["sha256"]:
                raise ValueError("Archive differs from its pinned SHA-256 or size")
            os.replace(temporary, target)
            return target
        except (OSError, ValueError) as error:
            last_error = error
            if attempt < 2:
                time.sleep(1 + attempt)
        finally:
            temporary.unlink(missing_ok=True)
    raise RuntimeError(f'{mod["name"]}: {last_error}') from last_error


def safe_parts(name):
    """Validate portable Windows archive paths even when inspecting on another OS."""
    name = name.rstrip("/")
    parts = name.split("/")
    if not name or PureWindowsPath(name).anchor or any(
        part in ("", ".", "..")
        or part.endswith((".", " "))
        or re.search(r'[<>:"|?*\\\x00-\x1f]', part)
        or re.fullmatch(r"(?:CON|PRN|AUX|NUL|COM[1-9]|LPT[1-9])(?:\..*)?", part, re.I)
        for part in parts
    ):
        raise ValueError(f"Invalid archive path: {name!r}")
    return parts


def check_member(name, root, seen):
    parts = safe_parts(name)
    if parts[0] != root or name.rstrip("/").casefold() in seen:
        raise ValueError(f"Unexpected archive entry: {name!r}")
    seen.add(name.rstrip("/").casefold())
    return parts


def extract_mod(archive, mod, stage):
    root = mod["archiveRoot"]
    seen = set()
    if archive.suffix.lower() == ".zip":
        with zipfile.ZipFile(archive) as package:
            for entry in package.infolist():
                parts = check_member(entry.filename, root, seen)
                kind = stat.S_IFMT(entry.external_attr >> 16)
                if kind not in (0, stat.S_IFDIR, stat.S_IFREG):
                    raise ValueError(f"Unsupported archive entry type: {entry.filename}")
                file = stage.joinpath(*parts)
                if entry.is_dir():
                    file.mkdir(parents=True, exist_ok=True)
                else:
                    file.parent.mkdir(parents=True, exist_ok=True)
                    with package.open(entry) as source, file.open("xb") as out:
                        shutil.copyfileobj(source, out, CHUNK)
    elif archive.suffix.lower() == ".7z":
        # Windows ships libarchive as tar.exe. GNU tar does not understand 7z.
        if os.name == "nt":
            tar = Path(os.environ.get("SystemRoot", "C:/Windows")) / "System32" / "tar.exe"
        else:
            tar = shutil.which("bsdtar")
        if not tar or not Path(tar).is_file():
            raise RuntimeError("Required: Windows tar.exe or bsdtar from libarchive")
        names = subprocess.check_output([tar, "-tf", archive]).decode("utf-8").splitlines()
        details = subprocess.check_output([tar, "-tvf", archive]).splitlines()
        if len(names) != len(details) or any(item[:1] not in (b"-", b"d") for item in details):
            raise ValueError("Unsupported entry type in 7z archive")
        for name in names:
            check_member(name, root, seen)
        subprocess.run([tar, "-xf", archive, "-C", stage], check=True)
    else:
        raise ValueError(f"Unsupported archive type: {archive.name}")
    folder = stage / root
    if read_id(folder) != mod["id"]:
        raise ValueError(f'Archive mod ID does not match {mod["id"]}')
    return folder


def read_id(folder):
    info = folder / "mod_info.json"
    if not info.is_file():
        return None
    text = info.read_text(encoding="utf-8-sig", errors="replace")
    text = re.sub(r"(?m)^\s*#.*$", "", text)
    match = re.search(r"""["']id["']\s*:\s*["']([^"']+)["']""", text)
    return match[1] if match else None


def reparse_point(path):
    attrs = os.lstat(path)
    return stat.S_ISLNK(attrs.st_mode) or bool(getattr(attrs, "st_file_attributes", 0) & 0x400)


def identical_tree(new, old):
    if reparse_point(old) or not old.is_dir():
        return False
    incoming = {path.name: path for path in new.iterdir()}
    existing = {path.name: path for path in old.iterdir()}
    if incoming.keys() != existing.keys():
        return False
    for name, src in incoming.items():
        dst = existing[name]
        if reparse_point(dst):
            return False
        if src.is_dir():
            if not identical_tree(src, dst):
                return False
        elif not dst.is_file() or not filecmp.cmp(src, dst, shallow=False):
            return False
    return True


def fetch_all(lock=DEFAULT_LOCK, destination=None, cache=None, optional=()):
    """Fetch the required profile and selected optional IDs. Return the IDs in lock order."""
    manifest = json.loads(Path(lock).read_text(encoding="utf-8-sig"))
    if manifest["schema"] != 1:
        raise ValueError("Unknown strategic lock schema")
    selected = set(optional)
    available = {mod["id"] for mod in manifest["optional"]}
    if selected - available:
        raise ValueError(f"Unknown optional mod IDs: {', '.join(sorted(selected - available))}")
    mods = manifest["mods"] + [mod for mod in manifest["optional"] if mod["id"] in selected]
    ids = [mod["id"] for mod in mods]
    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate mod ID in lock")
    for mod in mods:
        for key in ("id", "archiveRoot", "filename"):
            if len(safe_parts(mod[key])) != 1:
                raise ValueError(f"Invalid {key} in lock")
        if not re.fullmatch(r"[a-f0-9]{64}", mod["sha256"]) or not mod["url"].startswith("https://"):
            raise ValueError(f'Invalid download settings for {mod["id"]}')
        missing = set(mod["dependencies"]) - set(ids)
        if missing:
            raise ValueError(f'{mod["id"]}: missing dependencies {missing}')
    destination, cache = Path(destination).resolve(), Path(cache).resolve()
    destination.mkdir(parents=True, exist_ok=True)
    cache.mkdir(parents=True, exist_ok=True)
    for folder in destination.iterdir():
        if folder.is_dir() and folder.name not in ids:
            mod_id = read_id(folder)
            if mod_id in ids:
                raise FileExistsError(f"Existing mod {mod_id} uses another directory: {folder}")
    with contextlib.ExitStack() as work:
        pending = []
        for mod in mods:
            archive = archive_for(mod, cache)
            temp = work.enter_context(tempfile.TemporaryDirectory(dir=destination.parent))
            unpacked = extract_mod(archive, mod, Path(temp))
            target = destination / mod["id"]
            if target.exists() or target.is_symlink():
                if not identical_tree(unpacked, target):
                    raise FileExistsError(f"Existing mod differs from the author archive: {target}")
            else:
                pending.append((unpacked, target))
        for source, target in pending:
            if target.exists() or target.is_symlink():
                raise FileExistsError(f"Destination appeared during installation: {target}")
            source.rename(target)
    return ids


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lock", type=Path, default=DEFAULT_LOCK)
    parser.add_argument("--dest", type=Path, required=True)
    parser.add_argument("--cache", type=Path, required=True)
    parser.add_argument("--optional", action="append", default=[], metavar="MOD_ID")
    args = parser.parse_args()
    print(", ".join(fetch_all(args.lock, args.dest, args.cache, args.optional)))


if __name__ == "__main__":
    main()
