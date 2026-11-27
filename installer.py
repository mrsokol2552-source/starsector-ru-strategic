"""Install, verify and restore the Russian Starsector distribution on Windows."""

import argparse
import base64
from contextlib import contextmanager, redirect_stdout
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import uuid

from install_clean import prepare
from patch import atomic_write, deploy_files


RESOURCES = Path(__file__).resolve().parent
STATE_DIR = ".starsector-ru-strategic"
RECEIPT = "active.json"
PROFILE = "enabled_mods.json"
TRACKER = ".starsector-ru-owner"
VALID_ID = re.compile(r"[\w.-]+", re.ASCII)


def say(message):
    print(message, flush=True)


def fail(message):
    raise ValueError(message)


def digest_file(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def data_file(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path, document):
    atomic_write(path, (json.dumps(document, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))


def checked_child(parent, name):
    if not isinstance(name, str) or not VALID_ID.fullmatch(name) or name in (".", ".."):
        fail(f"Некорректное имя компонента: {name!r}")
    path = parent / name
    if path.resolve().parent != parent.resolve() or path.is_symlink() or path.is_junction():
        fail(f"Каталог ссылается на другое расположение: {path}")
    return path


def read_bytes_optional(path):
    return path.read_bytes() if path.is_file() else None


def packed(data):
    return base64.b64encode(data).decode("ascii") if data is not None else None


def unpacked(value):
    return base64.b64decode(value, validate=True) if value is not None else None


def read_profile(raw):
    value = json.loads(raw.decode("utf-8-sig")) if raw is not None else {"enabledMods": []}
    items = value.get("enabledMods") if isinstance(value, dict) else None
    if not isinstance(items, list) or not all(isinstance(item, str) for item in items):
        fail("Не удалось прочесть список активных модов в mods/enabled_mods.json.")
    return value


def updated_profile(before, ids):
    profile = read_profile(before)
    new = [key for key in ids if key not in profile["enabledMods"]]
    if not new:
        return before
    profile["enabledMods"].extend(new)
    return (json.dumps(profile, indent=2, ensure_ascii=False) + "\n").encode("utf-8")


def write_profile(destination, content):
    if content is None:
        destination.unlink(missing_ok=True)
    else:
        atomic_write(destination, content)


def game_root(path):
    path = path.expanduser().resolve(strict=True)
    if path.name.lower() == "starsector-core":
        path = path.parent
    core = checked_child(path, "starsector-core")
    if not (core / "starfarer_obf.jar").is_file() or not (core / "starfarer.api.jar").is_file():
        fail("В выбранном каталоге не найдены файлы Starsector. Укажите папку игры.")
    return path


def ensure_closed(game):
    if os.name != "nt":
        return
    command = (
        "$ErrorActionPreference='Stop';"
        "$gamePath=$env:STARSECTOR_INSTALL_TARGET.TrimEnd('\\')+'\\';"
        "$running=Get-CimInstance Win32_Process -Filter \"Name='starsector.exe' OR Name='javaw.exe' OR Name='java.exe'\" "
        "| Where-Object {$_.ExecutablePath -and $_.ExecutablePath.StartsWith($gamePath,[StringComparison]::OrdinalIgnoreCase) "
        "-and ($_.Name -ne 'java.exe' -or $_.CommandLine -match 'starfarer|starsector')};"
        "if($running){exit 42}"
    )
    proc = subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", command],
                          env={**os.environ, "STARSECTOR_INSTALL_TARGET": str(game)},
                          capture_output=True, creationflags=subprocess.CREATE_NO_WINDOW)
    if proc.returncode == 42:
        fail(f"Закройте игру и лаунчер из {game}, затем повторите команду.")
    if proc.returncode:
        fail("Windows не смогла проверить, запущена ли игра. Повторите команду после закрытия игры.")


@contextmanager
def locked(state):
    import msvcrt

    state.mkdir(parents=True, exist_ok=True)
    with (state / "installer.lock").open("a+b") as stream:
        if not stream.tell():
            stream.write(b"0")
            stream.flush()
        stream.seek(0)
        try:
            msvcrt.locking(stream.fileno(), msvcrt.LK_NBLCK, 1)
        except OSError as err:
            raise ValueError("Для этой папки уже работает установщик.") from err
        try:
            yield
        finally:
            stream.seek(0)
            msvcrt.locking(stream.fileno(), msvcrt.LK_UNLCK, 1)


def mod_id(directory):
    info = directory / "mod_info.json"
    if info.is_file():
        text = info.read_text(encoding="utf-8-sig", errors="replace")
        match = re.search(r'(?<![\w"])["\']?id["\']?\s*:\s*["\']([^"\']+)["\']', text)
        return match[1] if match else None
    return None


def existing_conflicts(mods, ids):
    if not ids:
        return
    found = []
    for directory in mods.iterdir() if mods.exists() else ():
        if directory.is_dir() and (directory.name in ids or mod_id(directory) in ids):
            found.append(directory.name)
    if found:
        fail("В игре уже установлены версии компонентов сборки: " + ", ".join(sorted(found))
             + ". Переместите эти папки из mods в резервный каталог и повторите установку.")


def mod_inventory(stage, ids):
    inventory = {}
    for key in ids:
        source = checked_child(stage, key)
        if mod_id(source) != key:
            fail(f"Идентификатор загруженного мода отличается от ожидаемого: {source}")
        files = {}
        for path in sorted(source.rglob("*")):
            if path.is_symlink() or path.is_junction():
                fail(f"Ссылка в составе мода: {path}")
            if path.is_file():
                files[path.relative_to(source).as_posix()] = digest_file(path)
        inventory[key] = files
    return inventory


def expected_mods(optional):
    lock = data_file(RESOURCES / "strategic-lock.json")
    available = {item["id"]: item["name"] for item in lock.get("optional", [])}
    if missing := set(optional) - available.keys():
        fail("Неизвестные дополнительные моды: " + ", ".join(sorted(missing)))
    return [item["id"] for item in lock["mods"]] + [key for key in available if key in optional]


def configure_graphics(stage):
    """Enable GraphicsLib's documented multisample-compatible renderer in the prepared mod."""
    graphics = checked_child(Path(stage), "shaderLib")
    if not graphics.is_dir():
        return
    settings = (
        (graphics / "data/config/LunaSettings.csv",
         rb'(?m)^(shaderLib,aaCompatMode,(?:"(?:[^"]|"")*"|[^,\r\n]*),Boolean,)(?:FALSE|TRUE)(?=,)', b"TRUE"),
        (graphics / "GRAPHICS_OPTIONS.ini",
         rb'(?m)^(\s*"aaCompatMode"\s*:\s*)(?:false|true)(?=\s*,)', b"true"),
    )
    changes = []
    for path, pattern, value in settings:
        original = path.read_bytes()
        changed, count = re.subn(pattern, lambda match: match[1] + value, original)
        if count != 1:
            fail(f"Не найден единственный параметр совместимости GraphicsLib: {path}")
        if changed != original:
            changes.append((path, changed))
    for path, changed in changes:
        atomic_write(path, changed)


def prepare_mods(session, cache, optional):
    from mods_fetch import fetch_all
    from mod_locale import apply_all

    stage = session / "mods"
    stage.mkdir()
    say("Загружаю и сверяю авторские архивы модов…")
    ids = list(fetch_all(lock=RESOURCES / "strategic-lock.json", destination=stage, cache=cache, optional=optional))
    if not ids or len(ids) != len(set(ids)):
        fail("Список установленных модов пуст или содержит повторения.")
    for key in ids:
        checked_child(stage, key)
    say("Применяю русский перевод к модам…")
    report = apply_all(stage)
    configure_graphics(stage)
    write_json(session / "mod-localization.json", report)
    for key in ids:
        marker = stage / key / TRACKER
        if marker.exists():
            fail(f"Файл регистрации уже присутствует в архиве: {key}")
        marker.write_text(session.name, encoding="ascii")
    write_json(session / "mod-files.json", mod_inventory(stage, ids))
    return ids


def transaction(game, state, cache, vanilla_only, optional):
    core = game / "starsector-core"
    mods = checked_child(game, "mods")
    profile_file = checked_child(mods, PROFILE)
    before = read_bytes_optional(profile_file)
    if not vanilla_only:
        read_profile(before)
        existing_conflicts(mods, expected_mods(optional))
    session = state / uuid.uuid4().hex
    session.mkdir()
    try:
        say("Проверяю исходные файлы RC9 и собираю русификатор…")
        with (session / "prepare.log").open("w", encoding="utf-8") as detail, redirect_stdout(detail):
            prepare(core, session / "core", RESOURCES / "assets/fonts/Exo2.ttf", RESOURCES / "assets/fonts/GolosText.ttf")
        ids = [] if vanilla_only else prepare_mods(session, cache, optional)
        if not vanilla_only and set(ids) != set(expected_mods(optional)):
            fail("Состав распакованных модов отличается от выбранного профиля.")
        existing_conflicts(mods, ids)
        if read_bytes_optional(profile_file) != before:
            fail("Список активных модов изменился во время подготовки. Повторите установку.")
    except BaseException:
        # The fresh session contains no live game paths. Keep its build log for diagnostics.
        if session.resolve().parent == state.resolve() and not session.is_junction() and not session.is_symlink():
            if (session / "prepare.log").is_file():
                shutil.copyfile(session / "prepare.log", state / "last-prepare.log")
            shutil.rmtree(session)
        raise
    after = updated_profile(before, ids) if ids else before
    return {"format": 1, "phase": "installing", "session": session.name, "ids": ids,
            "mod_inventory_sha256": digest_file(session / "mod-files.json") if ids else None,
            "before_profile": packed(before), "after_profile": packed(after)}


def core_hashes(session):
    manifest = data_file(session / "core/manifest.json")
    pinned = {}
    for line in (RESOURCES / "rc9-files.sha256").read_text(encoding="utf-8").splitlines():
        digest, name = line.split("  ", 1)
        pinned[name] = digest
    if not manifest or any(name.startswith(("/", "\\")) or ".." in Path(name).parts for name in manifest):
        fail("Повреждён список резервных файлов ядра.")
    expected = {name: values["before"] for name, values in manifest.items()}
    if expected != pinned:
        fail(f"Список файлов резервной копии неполон или отличается от этого выпуска "
             f"(требуется {len(pinned)}, записано {len(expected)}). Проверьте manifest.json исходного сеанса.")
    return expected, {name: values["after"] for name, values in manifest.items()}


def deploy_core(core, session, restore_files):
    expected, candidates = core_hashes(session)
    with (session / "deployment.log").open("a", encoding="utf-8") as detail, redirect_stdout(detail):
        deploy_files(core, session / "core", expected, restore_files, candidates)
    say(f"Проверены исходные и применённые файлы игры: {len(expected)}.")


def install_staged(game, state, record):
    session = checked_child(state, record["session"])
    core = checked_child(game, "starsector-core")
    mods = checked_child(game, "mods")
    ids = record["ids"]
    before, after = (unpacked(record[field]) for field in ("before_profile", "after_profile"))
    profile = checked_child(mods, PROFILE)
    if ids and read_bytes_optional(profile) not in (before, after):
        fail("Список активных модов изменился. Используйте команду restore для отката.")
    destinations = []
    for key in ids:
        destination = checked_child(mods, key)
        source = checked_child(session / "mods", key)
        located = destination if destination.exists() else source
        if (located / TRACKER).read_text(encoding="ascii") != session.name or (source.exists() and destination.exists()):
            fail(f"Конфликт папок мода: {key}")
        destinations.append((source, destination))
    ensure_closed(game)
    deploy_core(core, session, False)
    if ids:
        mods.mkdir(exist_ok=True)
        for source, destination in destinations:
            if source.exists():
                source.rename(destination)
        if read_bytes_optional(profile) != after:
            write_profile(profile, after)
    record["phase"] = "installed"
    write_json(state / RECEIPT, record)
    say(f"Русификатор установлен. Компонентов стратегической сборки: {len(ids)}.")


def restore(game, state, record):
    session = checked_child(state, record["session"])
    mods = checked_child(game, "mods")
    ids = record["ids"]
    profile = checked_child(mods, PROFILE)
    current = read_bytes_optional(profile)
    before, after = (unpacked(record[field]) for field in ("before_profile", "after_profile"))
    if ids and current not in (before, after):
        if current is None:
            reverted = None
        else:
            profile_data = read_profile(current)
            added = set(ids) - set(read_profile(before)["enabledMods"])
            profile_data["enabledMods"] = [key for key in profile_data["enabledMods"] if key not in added]
            reverted = (json.dumps(profile_data, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
            atomic_write(session / "profile-before-restore.json", current)
    else:
        reverted = before
    destinations = []
    for key in ids:
        directory = checked_child(mods, key)
        if directory.exists():
            marker = directory / TRACKER
            if read_bytes_optional(marker) != session.name.encode("ascii"):
                fail(f"Папку {directory} заменили после установки. Переместите её вручную и повторите откат.")
            archived = checked_child(session / "removed-mods", key)
            if archived.exists():
                fail(f"В архиве отката уже есть папка мода: {archived}")
            destinations.append((directory, archived))
    ensure_closed(game)
    record["phase"] = "restoring"
    write_json(state / RECEIPT, record)
    deploy_core(game / "starsector-core", session, True)
    if ids:
        for directory, archived in destinations:
            archived.parent.mkdir(exist_ok=True)
            directory.rename(archived)
        if read_bytes_optional(profile) != reverted:
            write_profile(profile, reverted)
    record["phase"] = "restored"
    write_json(session / "history.json", record)
    (state / RECEIPT).unlink()
    say(f"Исходные файлы восстановлены. Резервная копия: {session}")


def verify(game, state, record):
    if record["phase"] != "installed":
        fail("Предыдущая операция прервалась. Повторите install или выполните restore.")
    session = checked_child(state, record["session"])
    _, hashes = core_hashes(session)
    roots = [(game / "starsector-core", hashes)]
    if record["ids"]:
        inventory_file = session / "mod-files.json"
        if digest_file(inventory_file) != record.get("mod_inventory_sha256"):
            fail(f"Повреждён список установленных файлов модов: {inventory_file}")
        inventory = data_file(inventory_file)
        if set(inventory) != set(record["ids"]):
            fail("Список проверяемых модов отличается от установленного состава.")
        roots.extend((checked_child(game / "mods", key), inventory[key]) for key in record["ids"])
    missing = []
    for directory, entries in roots:
        for relative, expected in entries.items():
            path = (directory / relative).resolve()
            if not path.is_relative_to(directory) or not path.is_file() or digest_file(path) != expected:
                missing.append(str(path))
    if missing:
        write_json(session / "verification-failures.json", missing)
        fail(f"Отличаются или отсутствуют файлы ({len(missing)}). Подробности: {session / 'verification-failures.json'}")
    if record["ids"]:
        selected = read_profile(read_bytes_optional(game / "mods" / PROFILE))["enabledMods"]
        disabled = [key for key in record["ids"] if key not in selected]
        if disabled:
            fail("В лаунчере выключены компоненты сборки: " + ", ".join(disabled))
    say(f"Проверены файлы ({sum(len(entries) for _, entries in roots)}) и активные компоненты сборки.")


def run(action, game, cache, vanilla_only, optional=()):
    if optional and (vanilla_only or action != "install"):
        fail("Параметр --optional применяется при установке стратегического состава.")
    game = game_root(game)
    state = checked_child(game, STATE_DIR)
    if action in ("restore", "verify") and not (state / RECEIPT).is_file():
        if action == "restore":
            say("Для этой папки нет активной установки, которую нужно откатить.")
            return
        fail("Для этой папки нет активной установки.")
    with locked(state):
        receipt = state / RECEIPT
        record = data_file(receipt) if receipt.is_file() else None
        if record and (record.get("format") != 1 or not re.fullmatch("[a-f0-9]{32}", record.get("session", ""))):
            fail(f"Неизвестный формат состояния: {receipt}")
        if action == "restore":
            restore(game, state, record)
        elif action == "verify":
            verify(game, state, record)
        elif record and record["phase"] == "installed":
            selected = [] if vanilla_only else expected_mods(optional)
            if set(record["ids"]) != set(selected):
                fail("Установлен другой состав. Для его изменения сначала выполните restore.")
            verify(game, state, record)
            say("Этот состав уже установлен.")
        elif record and record["phase"] == "restoring":
            fail("Откат прервался. Повторите restore перед новой установкой.")
        else:
            if not record:
                ensure_closed(game)
                record = transaction(game, state, cache, vanilla_only, optional)
                write_json(receipt, record)
            try:
                install_staged(game, state, record)
            except BaseException as error:
                try:
                    restore(game, state, record)
                except BaseException as rollback_error:
                    raise RuntimeError(f"{error}\nДля завершения отката повторите restore. {rollback_error}") from error
                raise


def choose_folder():
    command = (
        "Add-Type -AssemblyName System.Windows.Forms;"
        "$picker=New-Object System.Windows.Forms.FolderBrowserDialog;"
        "$picker.Description='Starsector 0.98.5a-RC9';$picker.ShowNewFolderButton=$false;"
        "if($picker.ShowDialog() -eq 'OK'){"
        "[Console]::OutputEncoding=[System.Text.UTF8Encoding]::new($false);[Console]::Write($picker.SelectedPath)}"
    )
    result = subprocess.run(["powershell.exe", "-NoProfile", "-STA", "-Command", command], capture_output=True)
    return Path(result.stdout.decode("utf-8").strip()) if result.returncode == 0 and result.stdout else None


def main():
    if os.name != "nt":
        say("Установщик рассчитан на Windows x64 и Starsector 0.98.5a-RC9.")
        return 2
    for stream in (sys.stdout, sys.stderr):
        if not stream.isatty():
            stream.reconfigure(encoding="utf-8", errors="replace")
    interactive = len(sys.argv) == 1
    parser = argparse.ArgumentParser(description="Starsector 0.98.5a-RC9 — русский перевод и стратегические моды")
    parser.add_argument("action", choices=("install", "verify", "restore"))
    parser.add_argument("--game", type=Path, required=True, help="каталог установленной игры")
    parser.add_argument("--cache", type=Path, default=Path(os.environ.get("LOCALAPPDATA", Path.home())) / "Starsector-RU-Strategic/cache",
                        help="каталог кэша авторских архивов")
    parser.add_argument("--vanilla-only", action="store_true", help="установить только перевод основной игры")
    parser.add_argument("--optional", action="append", default=[], metavar="ID",
                        help="включить дополнительный мод (speedUp или secretsofthefrontier); можно повторять")
    try:
        if interactive:
            say("Starsector 0.98.5a-RC9\n1. Установить перевод и стратегические моды\n2. Установить только перевод игры\n"
                "3. Проверить установку\n4. Восстановить исходные файлы\n0. Выход")
            choice = input("Выберите действие: ").strip()
            if choice == "0":
                return 0
            actions = {"1": "install", "2": "install", "3": "verify", "4": "restore"}
            if choice not in actions:
                fail("Неизвестное действие.")
            folder = choose_folder()
            if folder is None:
                return 0
            options = ["--vanilla-only"] if choice == "2" else []
            if choice == "1":
                available = data_file(RESOURCES / "strategic-lock.json").get("optional", [])
                for mod in available:
                    answer = input(f"Включить {mod['name']}? [д/Н] ").strip().lower()
                    if answer in ("д", "да", "y", "yes"):
                        options.extend(("--optional", mod["id"]))
            args = parser.parse_args([actions[choice], "--game", str(folder), *options])
        else:
            args = parser.parse_args()
        run(args.action, args.game, args.cache.expanduser().resolve(), args.vanilla_only, args.optional)
        return 0
    except (ValueError, OSError, RuntimeError, subprocess.CalledProcessError, KeyboardInterrupt) as error:
        message = str(error)
        for prefix, description in {
            "Unexpected clean RC9 file: ": "Файл отличается от оригинальной английской RC9: ",
            "Unexpected current file: ": "После установки файл изменился: ",
            "Unexpected backup for ": "Повреждена резервная копия файла: ",
            "Unexpected candidate for ": "Повреждена сохранённая копия переведённого файла: ",
        }.items():
            if message.startswith(prefix):
                message = description + message.removeprefix(prefix)
                break
        say(f"Операция остановлена. {message}")
        return 1
    finally:
        if interactive:
            try:
                input("Нажмите Enter для выхода.")
            except (EOFError, KeyboardInterrupt):
                pass


if __name__ == "__main__":
    raise SystemExit(main())
