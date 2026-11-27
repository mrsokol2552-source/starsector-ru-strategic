"""Build game-facing display adapters against the player's own RC9 Java classes."""

from pathlib import Path
from struct import pack
import subprocess
from tempfile import TemporaryDirectory
from strategic_ui import API_TARGETS as STRATEGIC_API_TARGETS, TARGETS as STRATEGIC_TARGETS, strategic_hooks

PACKAGE = "ru/starsector/localization/"
CHARACTER = "com/fs/starfarer/campaign/save/oooO.class"
ROLE_SITES = {
    # Only the calls whose result is stored in the displayed role variable.
    "com/fs/starfarer/coreui/refit/T.class": ("19 0a", 270, "3a 16"),
    "com/fs/starfarer/ui/impl/CargoTooltipFactory.class": ("2a", 605, "3a 2f"),
}
TARGETS = {CHARACTER, *ROLE_SITES}
DIFFICULTY = "com/fs/starfarer/title/Object/I.class"
VARIANT = "com/fs/starfarer/loading/specs/HullVariantSpec.class"
DIALOG = "com/fs/starfarer/api/impl/campaign/CoreRuleTokenReplacementGeneratorImpl.class"
TARGETS.update((DIFFICULTY, VARIANT))
TARGETS.update(STRATEGIC_TARGETS)


def compile_helpers(core):
    compiler = core.parent / "jre/bin/javac.exe"
    source = Path(__file__).resolve().parent
    names = ("HonorificSelector", "WeaponLabels", "DisplayText")
    packaged = source / "installer-adapters"
    if packaged.is_dir():
        classes = {PACKAGE + name + ".class": (packaged / (name + ".class")).read_bytes() for name in names}
        if any(not data.startswith(b"\xca\xfe\xba\xbe") for data in classes.values()):
            raise ValueError("Invalid packaged localization adapter")
        return classes
    with TemporaryDirectory() as directory:
        subprocess.run([str(compiler), "--release", "8", "-encoding", "UTF-8", "-g:none",
                        "-classpath", str(core / "*"), "-d", directory,
                        *(str(source / (name + ".java")) for name in names)], check=True)
        classes = [PACKAGE + name + ".class" for name in names]
        return {path: (Path(directory) / path).read_bytes() for path in classes}


def utf8(value):
    data = value.encode("utf-8")
    return b"\x01" + pack(">H", len(data)) + data


def method_ref(appended, pool_count, owner, method, descriptor):
    first = pool_count + len(appended)
    appended.extend([utf8(PACKAGE + owner), b"\x07" + pack(">H", first),
                     utf8(method), utf8(descriptor), b"\x0c" + pack(">HH", first + 2, first + 3),
                     b"\x0a" + pack(">HH", first + 1, first + 4)])
    return b"\xb8" + pack(">H", first + 5)


def replace_site(body, name, lead, before, after, tail):
    source = lead + before + tail
    if len(after) != len(before) or body.count(source) != 1:
        raise ValueError(f"Unexpected display code in {name}")
    return body.replace(source, lead + after + tail)


def replace_formatter(body, constants, target, call):
    """Replace a no-argument string formatter while preserving all other class members."""
    def u2(at):
        return int.from_bytes(body[at:at + 2], "big")

    position = 8 + 2 * u2(6)
    for kind in ("field", "method"):
        count = u2(position)
        position += 2
        for _ in range(count):
            name = constants[u2(position + 2)]
            signature = constants[u2(position + 4)]
            attributes = u2(position + 6)
            position += 8
            for _ in range(attributes):
                attr = constants[u2(position)]
                size = int.from_bytes(body[position + 2:position + 6], "big")
                end = position + 6 + size
                if kind == "method" and name == target and signature == b"()Ljava/lang/String;" and attr == b"Code":
                    code = b"\x2a" + call + b"\xb0"
                    # max stack 1, local 0 = this, no exception table or nested code attributes.
                    payload = pack(">HHI", 1, 1, len(code)) + code + pack(">HH", 0, 0)
                    return body[:position + 2] + pack(">I", len(payload)) + payload + body[end:]
                position = end
    raise ValueError(f"Requested RC9 formatter was not found: {target}")


def display_hooks(name, pool, body, pool_count, appended, constants):
    if name in STRATEGIC_TARGETS or name in STRATEGIC_API_TARGETS:
        body = strategic_hooks(name, body, pool_count, appended, method_ref, replace_site, utf8)
    if name == CHARACTER:
        parent = "com/fs/starfarer/ui/returnsuper"
        selector = PACKAGE + "HonorificSelector"
        for old, new in ((parent, selector), (f"L{parent};", f"L{selector};"),
                         ("getSelected", "getCanonical"), ("setSelected", "setCanonical")):
            before = utf8(old)
            if pool.count(before) != 1:
                raise ValueError(f"Unexpected honorific selector in {name}: {old}")
            pool = pool.replace(before, utf8(new))
    if name in ROLE_SITES:
        prefix, method, suffix = ROLE_SITES[name]
        lead, tail = bytes.fromhex(prefix), bytes.fromhex(suffix)
        descriptor = "(Lcom/fs/starfarer/api/loading/WeaponSpecAPI;)Ljava/lang/String;"
        after = method_ref(appended, pool_count, "WeaponLabels", "role", descriptor)
        body = replace_site(body, name, lead, b"\xb6" + pack(">H", method), after, tail)
    if name == DIFFICULTY:
        after = method_ref(appended, pool_count, "DisplayText", "difficulty", "(Ljava/lang/String;)Ljava/lang/String;")
        body = replace_site(body, name, bytes.fromhex("2d b6 00 2d"), bytes.fromhex("b6 00 30"),
                            after, bytes.fromhex("b6 00 35"))
    if name == VARIANT:
        after = method_ref(appended, pool_count, "DisplayText", "variant",
                           "(Lcom/fs/starfarer/api/combat/ShipVariantAPI;)Ljava/lang/String;")
        body = replace_formatter(body, constants, b"getFullDesignationForShip", after)
    if name == DIALOG:
        after = method_ref(appended, pool_count, "DisplayText", "putHonorific",
                           "(Ljava/util/Map;Ljava/lang/String;Ljava/lang/String;)Ljava/lang/Object;")
        for prefix in ("12 80 19 0d b8 00 bb", "12 84 19 0d"):
            body = replace_site(body, name, bytes.fromhex(prefix), bytes.fromhex("b9 00 4b 03 00"),
                                after + b"\x00\x00", b"\x57")
    return pool, body
