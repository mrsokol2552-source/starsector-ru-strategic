"""Display text for intel reports and the colonial production contract."""

from struct import pack, unpack_from

INTEL = "api/impl/campaign/intel/"
MISSIONS = "api/impl/campaign/missions/"
PAYMENT = {
    "Payment depends on the number and size of ships destroyed. Standing with ":
        "Награда зависит от числа и размеров уничтоженных кораблей. Отношения с фракцией ",
}
CLASSES = {
    "campaign/comms/v2/EventsPanel": {"Show on map": "На карте", "No items matching all selected tags": "Нет сводок со всеми выбранными метками"},
    "campaign/ui/intel/J": {"Show on map": "На карте"},
}
API_CLASSES = {
    INTEL + "SystemBountyIntel": {
        **PAYMENT, "%s received": "Получено %s", "%s share based on damage dealt": "Доля по нанесённому урону: %s",
        "%s base reward per frigate": "Базовая награда за фрегат: %s", "remaining": "до окончания", "Faction: ": "Фракция: ",
        "System Bounty": "Награда за вражеские флоты", "Bounty Ended - ": "Выплаты завершены — ",
        "System Bounty - ": "Награда за флоты — ", "near ": "вблизи ", "in or near the ": "в окрестностях системы ",
        "%s commercial concerns ": "Торговые компании фракции «%s» ", "%s authorities ": "Власти фракции «%s» ",
        " have banded together and posted a modest but long-term bounty on all ":
            " совместно учредили небольшую долгосрочную награду за все ",
        "hostile fleets ": "вражеские флоты ", " have posted a bounty on all hostile fleets ": " объявили награду за все вражеские флоты ",
        "The bounty stipulates that trade fleets are an exception - attacking them will not result in a reward, regardless of their faction.":
            "Торговые флоты исключены из договора. За нападение на них награду не выплатят, к какой бы фракции они ни принадлежали.",
        "This bounty is no longer on offer.": "Выплата этой награды прекращена.",
        "Likely triggered by %s activity.": "Вероятная причина — действия фракции %s.",
        "Triggered by the presence of Commerce on one of your colonies in-system, and by the level of hostile activity.":
            "Поводом стали торговая деятельность одной из ваших колоний в системе и активность вражеских флотов.",
        " may also improve.": " также могут улучшиться.", " not currently hostile to any major factions.": "сейчас не враждует ни с одной из крупных фракций.",
        " currently hostile to:": "сейчас враждует со следующими фракциями:", "Most recent bounty:": "Последняя выплата:",
    },
    INTEL + "bases/PirateActivityIntel": {
        "Pirates have been targeting colonies and shipping in the ": "Пираты нападают на колонии и транспорты в системе ",
        "The pirates are based out of ": "Пиратская база — ", " in the ": ", система ",
        "The location of the pirate base is unknown, but it's likely to be somewhere nearby.": "Местоположение пиратской базы неизвестно. Вероятно, она где-то поблизости.",
        "The location of the pirate base is unknown, but there are indications that it's quite distant.": "Местоположение пиратской базы неизвестно. По имеющимся сведениям, она довольно далеко.",
        "Colonies affected": "Пострадавшие колонии", "Pirate Activity": "Пиратская активность", " - Over": " — завершено",
    },
    INTEL + "bases/PirateActivity": {
        "Pirate activity": "Пиратская активность", "%s stability, %s accessibility.": "Стабильность: %s, доступность: %s.",
        "%s stability.": "Стабильность: %s.", "%s accessibility.": "Доступность: %s.",
        "No perceptible impact on operations as of yet.": "Пока заметных последствий для колонии нет.",
    },
    MISSIONS + "PirateSystemBounty": {
        **PAYMENT, "in or near the ": "в окрестностях системы ", "Applies to all %s fleets ": "Награда назначена за все флоты фракции %s ",
        ", which is home to ": ". Здесь находится ", ", a pirate base.": " — пиратская база.",
        "This bounty is no longer on offer.": "Выплата этой награды прекращена.", "%s base reward per frigate": "Базовая награда за фрегат: %s",
        "remaining": "до окончания", ", as well as ": ", а также ", "with ": "с фракцией ", ", will improve.": " улучшатся.",
        "Most recent bounty payment:": "Последняя выплата:", "%s received": "Получено %s",
        "%s share based on damage dealt": "Доля по нанесённому урону: %s", " - Over": " — завершено", "Pirate Fleet Bounty": "Награда за пиратские флоты",
    },
    "api/impl/codex/CodexUpdateIntel": {
        "Codex Update": "Обновление кодекса", "%s new Codex ": "Новых записей в кодексе: %s", "entry": "", "entries": "",
        "New Codex entries available.": "В кодексе появились новые записи.", "New entries": "Новые записи",
    },
    MISSIONS + "CommodityProductionMission": {
        "contract": "контракт", " Production": " — производство",
        "Produce at least %s units of ": "Производите не менее %s ед. товара «", " at ": "» в ",
        "a colony under your control.": "одной из ваших колоний.", "a colony": "вашей колонии",
        "Once these terms are met, you will receive %s per month for the next %s cycles, for a total of %s, as long as production is maintained.":
            "Когда производство достигнет нужного уровня, вы будете получать %s в месяц в течение %s циклов. Общая сумма — %s, если объём производства сохранится.",
        "You will need to survey a suitable planet and establish a colony to complete this mission.":
            "Для выполнения контракта исследуйте подходящую планету и основайте на ней колонию.",
        "You've met the initial terms of the contract to produce %s units of ": "Начальное условие выполнено: вы производите %s ед. товара «",
        "As long these terms are met, you will receive %s per month over %s cycles for a total payout of %s, assuming there is no interruption in production.":
            "При непрерывном производстве вам будут платить %s в месяц в течение %s циклов. Всего вы получите %s.",
        "Months remaining: %s": "Осталось месяцев: %s", "You are currently meeting the terms of the contract.": "Сейчас вы выполняете условия контракта.",
        "You are not currently meeting the terms of the contract.": "Сейчас условия контракта не выполнены.",
        "The contract is completed.": "Контракт выполнен.", "Receiving %s per month": "Ежемесячная выплата: %s",
        "Terms of contract met": "Условия контракта выполнены", "Terms of contract not met": "Условия контракта не выполнены",
    },
    MISSIONS + "hub/BaseHubMission": {
        "to complete": "до истечения срока", " given by ": ". Заказчик: ", ", affiliated with ": ". Фракция: ",
        " - Completed": " — выполнено", " - Failed": " — провалено", " - Abandoned": " — отменено",
        " - Ended": " — завершено", " - Accepted": " — принято", "%s received": "Получено %s", "%s reward": "Награда: %s",
    },
}


def class_file(name):
    return "com/fs/starfarer/" + name + ".class"


CHIPS = class_file("campaign/command/M")
BOUNTY = class_file(INTEL + "SystemBountyIntel")
PIRATE = class_file(INTEL + "bases/PirateActivityIntel")
PIRATE_BOUNTY = class_file(MISSIONS + "PirateSystemBounty")
HUB = class_file(MISSIONS + "hub/BaseHubMission")
OBF_HOOK_TARGETS = {CHIPS}
API_HOOK_TARGETS = {BOUNTY, PIRATE, PIRATE_BOUNTY, HUB}


def add_bridge(body, name, descriptor, code, stack, locals_count, text, add):
    """Append a straight-line static display method without moving any existing instruction."""
    def u2(at):
        return unpack_from(">H", body, at)[0]

    def skip_members(at):
        count = u2(at)
        pos = at + 2
        for _ in range(count):
            attributes = u2(pos + 6)
            pos += 8
            for _ in range(attributes):
                pos += 6 + unpack_from(">I", body, pos + 2)[0]
        return pos

    methods = skip_members(8 + 2 * u2(6))
    end = skip_members(methods)
    method_name, method_type = text(name), text(descriptor)
    bytecode = pack(">HHI", stack, locals_count, len(code)) + code + bytes(4)
    method = pack(">HHHHHI", 0x100a, method_name, method_type, 1, text("Code"), len(bytecode)) + bytecode
    nt = add(b"\x0c" + pack(">HH", method_name, method_type))
    ref = add(b"\x0a" + pack(">HH", u2(2), nt))
    return (body[:methods] + pack(">H", u2(methods) + 1) + body[methods + 2:end] + method + body[end:],
            b"\xb8" + pack(">H", ref))


def apply_hooks(name, pool, body, pool_count, appended, constants):
    if name not in OBF_HOOK_TARGETS and name not in API_HOOK_TARGETS:
        return pool, body

    def add(data):
        index = pool_count + len(appended)
        appended.append(data)
        return index

    def text(value):
        encoded = value.encode("utf-8")
        return add(b"\x01" + pack(">H", len(encoded)) + encoded)

    def literal(value):
        return b"\x13" + pack(">H", add(b"\x08" + pack(">H", text(value))))

    def method(owner, member, desc, interface=False):
        owner_class = add(b"\x07" + pack(">H", text(owner)))
        nt = add(b"\x0c" + pack(">HH", text(member), text(desc)))
        return add((b"\x0b" if interface else b"\x0a") + pack(">HH", owner_class, nt))

    def swap(old, new, how_many=1):
        if len(old) != len(new) or body.count(old) != how_many:
            raise ValueError(f"Unexpected intel display code in {name}: {old.hex()}")
        return body.replace(old, new)

    def interface_call(index):
        return b"\xb9" + pack(">H", index) + b"\x01\0"

    if name == CHIPS:
        # The tag record has a separate key (#175) and display label (#241).
        # Translate only the read used to paint a chip; all filtering still uses the game key.
        ref = method("ru/starsector/localization/DisplayText", "intelFilter", "(Ljava/lang/String;)Ljava/lang/String;")
        code = bytes.fromhex("2a b400f1 b8") + pack(">H", ref) + b"\xb0"
        body, bridge = add_bridge(body, "ruIntelLabel", "(Lcom/fs/starfarer/campaign/command/M$Oo;)Ljava/lang/String;",
                                  code, 1, 1, text, add)
        body = swap(bytes.fromhex("1907 b400f1 3a0b"), bytes.fromhex("1907") + bridge + bytes.fromhex("3a0b"))
    elif name == HUB:
        # "Abandon" is both the button text and a public constant used by integrations.
        # Carry the localized label into the overload that accepts it; leave the key intact.
        descriptor = "(Lcom/fs/starfarer/api/impl/campaign/missions/hub/BaseHubMission;Lcom/fs/starfarer/api/ui/TooltipMakerAPI;F)V"
        code = bytes.fromhex("2a 2b 24") + literal("Отказаться") + bytes.fromhex("b60783 b1")
        body, bridge = add_bridge(body, "ruAbandonButton", descriptor, code, 4, 3, text, add)
        body = swap(bytes.fromhex("2a 2b 24 1287 b60783 b1"), bytes.fromhex("2a 2b 24") + bridge + bytes.fromhex("0000 b1"))
        desc = "()Ljava/lang/String;"
        get_name = method("com/fs/starfarer/api/campaign/FactionAPI", "getDisplayName", desc, True)
        lead = bytes.fromhex("13076b b601ad 1908")
        body = swap(lead + interface_call(1901), lead + interface_call(get_name))
    elif name == BOUNTY:
        body = swap(interface_call(639), b"\x57" + literal("на") + b"\0", 2)
        body = swap(interface_call(682), b"\x57" + literal("") + b"\0")
        body = swap(interface_call(650), interface_call(559), 3)  # proper names in authorities, commerce and enemy activity
        body = swap(interface_call(677), interface_call(559), 3)
        body = swap(interface_call(634), interface_call(598))
    elif name == PIRATE:
        body = swap(interface_call(267), interface_call(411), 2)
    else:
        desc = "()Ljava/lang/String;"
        get_name = method("com/fs/starfarer/api/campaign/FactionAPI", "getDisplayName", desc, True)
        base_name = method("com/fs/starfarer/api/campaign/StarSystemAPI", "getBaseName", desc, True)
        body = swap(interface_call(472), interface_call(get_name))
        body = swap(interface_call(363), interface_call(base_name), 2)
    return pool, body
