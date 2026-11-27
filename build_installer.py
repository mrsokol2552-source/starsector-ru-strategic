"""Build the Windows player distribution from the translation source and its licensed resources."""

import argparse
import hashlib
from importlib import metadata
from pathlib import Path
import platform
import posixpath
import re
import shutil
import subprocess
import sys
import uuid
from zipfile import ZIP_DEFLATED, ZipFile

from display_hooks import compile_helpers


ROOT = Path(__file__).resolve().parent
RUNTIME_DATA = ("rc9-files.sha256", "ui_translations.json", "combat_tutorial.json", "locale/campaign.json.gz",
                "locale/encounters.json", "locale/base-ui-extra.json.gz", "mission_stories", "assets/fonts")
STRATEGIC_DATA = ("strategic-lock.json", "locale/mods.json.gz")


def run_build(core, destination, vanilla_dev):
    if sys.platform != "win32" or platform.machine().lower() not in ("amd64", "x86_64"):
        raise SystemExit("Сборка производится на Windows x64.")
    if not (core / "starfarer_obf.jar").is_file():
        raise SystemExit("Укажите каталог starsector-core в исходной игре RC9.")
    if not vanilla_dev:
        for required in (*STRATEGIC_DATA, "mods_fetch.py", "mod_locale.py"):
            if not (ROOT / required).is_file():
                raise SystemExit(f"Не хватает ресурса полного выпуска: {required}")
    version = "Starsector-RU-RC9-Windows-x64" + ("-vanilla-dev" if vanilla_dev else "")
    work = ROOT / ".local" / "installer-build" / uuid.uuid4().hex[:12]
    work.mkdir(parents=True)
    adapters = work / "installer-adapters"
    adapters.mkdir()
    for filename, content in compile_helpers(core).items():
        (adapters / Path(filename).name).write_bytes(content)

    args = [sys.executable, "-m", "PyInstaller", "--noconfirm", "--onefile", "--noupx",
            "--console", "--name", "Starsector-RU", "--distpath", str(work / "dist"),
            "--workpath", str(work / "build"), "--specpath", str(work),
            "--add-data", f"{adapters};installer-adapters"]
    for item in (*RUNTIME_DATA, *(STRATEGIC_DATA if not vanilla_dev else ())):
        source = ROOT / item
        inside = Path(item) if source.is_dir() else Path(item).parent
        args.extend(["--add-data", f"{source};{inside}"])
    args.append(str(ROOT / "installer.py"))
    subprocess.run(args, cwd=ROOT, check=True)
    licenses = {
        "Python-LICENSE.txt": Path(sys.base_prefix) / "LICENSE.txt",
        "Pillow-LICENSE.txt": distribution_license("pillow", "LICENSE"),
        "PyInstaller-COPYING.txt": distribution_license("pyinstaller", "COPYING.txt"),
        **{name: ROOT / "assets/fonts" / name for name in ("Exo2-OFL.txt", "GolosText-OFL.txt")},
    }
    destination.mkdir(parents=True, exist_ok=True)
    archive = destination / f"{version}.zip"
    staged = work / archive.name
    with ZipFile(staged, "w", compression=ZIP_DEFLATED, compresslevel=6) as release:
        release.write(work / "dist/Starsector-RU.exe", "Starsector-RU.exe")
        release.write(ROOT / "INSTALL.md", "INSTALL.md")
        release.write(ROOT / "README.md", "README.md")
        for name, source in licenses.items():
            release.write(source, f"licenses/{name}")
            if source.parent == ROOT / "assets/fonts":
                release.write(source, f"assets/fonts/{name}")
        if not vanilla_dev:
            release.write(ROOT / "strategic-lock.json", "strategic-lock.json")
            if (ROOT / "locale/mods.md").is_file():
                release.write(ROOT / "locale/mods.md", "locale/mods.md")
    with ZipFile(staged) as release:
        if broken := release.testzip():
            raise RuntimeError(f"Повреждён файл внутри ZIP: {broken}")
        if not vanilla_dev:
            members = set(release.namelist())
            for doc in sorted(name for name in members if name.endswith(".md")):
                content = release.read(doc).decode("utf-8")
                for target in re.findall(r"\]\(([^)]+)\)", content):
                    if target.startswith(("https:", "http:", "#")):
                        continue
                    local_target = target.split("#", 1)[0]
                    resolved = posixpath.normpath(posixpath.join(posixpath.dirname(doc), local_target))
                    if resolved not in members:
                        raise RuntimeError(f"Нерабочая ссылка в дистрибутиве: {doc} → {target}")
    shutil.copy2(staged, archive)
    checksum = hashlib.sha256(archive.read_bytes()).hexdigest()
    archive.with_suffix(".zip.sha256").write_text(f"{checksum}  {archive.name}\n", encoding="ascii")
    print(f"{archive}\nSHA-256 {checksum}\nEXE {work / 'dist/Starsector-RU.exe'}")


def distribution_license(package, filename):
    dist = metadata.distribution(package)
    paths = [dist.locate_file(f) for f in dist.files or () if f.name == filename and ".dist-info/licenses/" in f.as_posix()]
    if len(paths) != 1:
        raise ValueError(f"Не найдена лицензия {package}: {filename}")
    return paths[0]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--core", required=True, type=Path, help="официальный каталог starsector-core версии 0.98.5a-RC9")
    parser.add_argument("--destination", type=Path, default=ROOT / "dist")
    parser.add_argument("--vanilla-dev", action="store_true", help="создать пакет для изолированной проверки базовой игры")
    args = parser.parse_args()
    run_build(args.core.resolve(strict=True), args.destination.resolve(), args.vanilla_dev)
