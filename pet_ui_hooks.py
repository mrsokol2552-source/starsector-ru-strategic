"""Display-only bytecode sites in the pinned Industrial.Evolution 5.0.b JAR."""

from struct import pack

from display_hooks import method_ref

PLUGINS = "indevo/industries/petshop/plugins/"
ADOPTION = PLUGINS + "PetAdoption.class"
DISPOSITIONS = {
    PLUGINS + "PetCard.class": (1053, 1058, 3),
    PLUGINS + "PetYoungDialog.class": (776, 779, 1),
    PLUGINS + "PetHusbandry.class": (1404, 1406, 2),
}
TARGETS = {ADOPTION, *DISPOSITIONS}


def replace_site(body, before, after, name, count=1):
    if len(before) != len(after) or body.count(before) != count:
        raise ValueError(f"Не совпал участок интерфейса питомцев: {name}")
    return body.replace(before, after)


def patch_display(name, body, count, appended):
    def static_call(method, signature):
        return method_ref(appended, count, "DisplayText", method, signature)

    if name in DISPOSITIONS:
        field, original, occurrences = DISPOSITIONS[name]
        prefix = b"\xb4" + pack(">H", field)
        call = static_call("petDisposition", "(Ljava/lang/String;)Ljava/lang/String;")
        return replace_site(body, prefix + b"\xb8" + pack(">H", original), prefix + call, name, occurrences)

    # addHead passes COLUMNS to Ui.thead once; its other accesses are sort keys.
    heading = static_call("petAdoptionColumns", "()[Ljava/lang/String;")
    tail = bytes.fromhex("b2 00 e4 b2 00 e8 b2 00 eb b8 00 ef")
    body = replace_site(body, bytes.fromhex("b2 00 e0") + tail, heading + tail, name)
    # Measure the display label for the sort arrow, with the original column index and font.
    width = static_call("petAdoptionColumnWidth", "(ILjava/lang/String;)F")
    font = bytes.fromhex("13 01 0e")
    return replace_site(body, bytes.fromhex("19 05") + font + bytes.fromhex("b8 01 10"),
                        bytes.fromhex("15 04") + font + width, name)
