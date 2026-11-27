"""Localize the missions that ship in the RC9 menu."""

import csv
from pathlib import Path
import re

from patch import require
from spec_text import localized

TITLES = {
    "afistfulofcredits": "За пригоршню кредитов", "ambush": "Засада", "coralnebula": "Коралловая туманность",
    "direstraits": "Меж двух огней", "forlornhope": "Обречённый арьергард", "forthegreaterlud": "Во славу Лудда",
    "hornetsnest": "Осиное гнездо", "nothingpersonal": "Ничего личного", "predatororprey": "Хищник или добыча?",
    "randombattle1": "Случайное сражение", "sinkingthebismarck": "Потопить Bismar", "thelasthurrah": "Последний бой",
    "thewolfpack": "Волчья стая", "turningthetables": "Перелом",
}
BRIEFINGS = {
    "'Just an honest trader trying to make a living, officer.'": "«Я честный торговец, офицер. Пытаюсь заработать на жизнь».",
    "No-good two-timing 'High Rad' Moon Salazar in a rustbucket mule": "Двуличная негодяйка Мун «Фонит» Салазар на ржавом Mule",
    "Show 'High Rad' Moon what it means to break a deal": "Покажите Мун, чем кончаются попытки вас надуть",
    "Don't lose 'Stranger II' - it's my most valuable possession": "Сберегите Stranger II: это самое ценное, что у меня есть",
    "Moon's ship has delicate engine mods; use Salamander Missiles to leave her adrift":
        "Двигатели у Мун доработаны и уязвимы. Обездвижьте её корабль ракетами Salamander",
    "Persean League task force led by Navarch Kato": "Оперативная группа Персеанской лиги под командованием наварха Като",
    "Detachment from the 3rd Holy Armada and Pather irregulars": "Отряд 3-й Священной армады и ополченцы Пути Лудда",
    "Using your torpedo bombers is key to victory": "Победа зависит от ваших торпедоносцев",
    "Keep the Astral carrier 'Sirocco' on the field to repair and rearm them":
        "Оставьте в бою Sirocco, авианосец класса Astral, чтобы пополнять боезапас торпедоносцев и ремонтировать их",
    "Defeat all enemy forces": "Разгромите все силы противника",
    "Tri-Tachyon phase group Gamma III": "Фазовая группа «Гамма III» корпорации «Три-Тахион»",
    "Hegemony special anti-raider patrol force": "Специальный противорейдерский патруль Гегемонии",
    "Use Sabot SRMs to overload tough targets before finishing them off with Reaper torpedos":
        "Перегрузите щиты хорошо защищённой цели ракетами Sabot, затем добейте её торпедами Reaper",
    "Remember: Your armor can safely absorb hits from anti-fighter missiles":
        "Помните: ваша броня выдержит попадания противоистребительных ракет",
    "The TTS Invincible": "Линкор TTS Invincible", "Leading elements of the Hegemony Defense Fleet": "Передовые части оборонительного флота Гегемонии",
    "The TTS Invincible must survive": "TTS Invincible должен уцелеть", "Hegemony patrol": "Патруль Гегемонии",
    "Tri-Tachyon carrier detachment": "Авианосный отряд Три-Тахиона", "Defeat the enemy forces": "Разгромите противника",
    "Retreating enemy fighters will lead you to their carrier": "Отступающие истребители выведут вас к авианосцу",
    "Time your advance against the rhythm of enemy torpedo attacks": "Наступайте в перерывах между атаками вражеских торпедоносцев",
    "Hegemony relief fleet with mercenary escort": "Конвой помощи Гегемонии под охраной наёмников",
    "Tri-Tachyon containment task force": "Блокадная группа Три-Тахиона", "ISS Black Star must survive": "ISS Black Star должен уцелеть",
    "At least 25% of the Hegemony forces must escape": "Выведите из боя не менее 25% сил Гегемонии",
    "ISS Athena at the head of a survey fleet": "ISS Athena во главе исследовательского флота",
    "HSS Phoenix and Hegemony facility guard detachments": "HSS Phoenix и охрана объекта Гегемонии",
    "ISS Enki must survive - it carries irreplacable scientific equipment": "Сохраните ISS Enki: на его борту незаменимое научное оборудование",
    "Destroy the enemy escort ships first, then strike at the heart of their fleet.":
        "Сначала уничтожьте корабли охранения, затем ударьте по основным силам.",
    "ISS Van Rijn and salvage fleet": "ISS Van Rijn и флот сборщиков трофеев", "Kanta pirate coalition forces": "Коалиция пиратов Канты",
    "You have very limited Command Points": "У вас очень мало командных очков",
    "Concentrate your superior forces to defeat the enemy in detail": "Сосредоточьтесь на одной группе противника за раз и разбейте его по частям",
    "ISS Hamatsu and ISS Black Star with drone escort": "ISS Hamatsu и ISS Black Star под прикрытием дронов",
    "Luddic Path forces": "Силы Пути Лудда", "ISS Black Star & ISS Hamatsu must survive": "ISS Black Star и ISS Hamatsu должны уцелеть",
    "Stay with the ISS Hamatsu (friendly cruiser) for safety": "Держитесь под прикрытием союзного крейсера ISS Hamatsu",
    "Tri-Tachyon recon detachment and supply craft": "Разведотряд Три-Тахиона и судно снабжения",
    "HSS Bismar": "Линкор HSS Bismar", "Destroy the HSS Bismar": "Уничтожьте HSS Bismar",
    "The TTS Chimera is a valuable prototype and must survive": "TTS Chimera — ценный прототип. Он должен уцелеть",
    "ISS Black Star and Luddic Path strike force": "ISS Black Star и ударный отряд Пути Лудда",
    "PLS Praxis with escort and Tri-Tachyon allies": "PLS Praxis с эскортом и союзниками из Три-Тахиона",
    "Distract the enemy flagship to allow your bombers to flank it": "Отвлеките вражеский флагман, чтобы бомбардировщики зашли с фланга",
    "Mayasurian navy with heavy fighter complement": "Флот Майясуры с многочисленной истребительной авиацией",
    "Hegemony fleet under Commodore Jensulte": "Флот Гегемонии под командованием коммодора Йенсульте",
    "MSS Garuda must survive": "MSS Garuda должен уцелеть",
    "Maintain tactical awareness and use superior mobility to choose your battles.":
        "Следите за обстановкой. Превосходство в скорости позволяет вам выбирать, где и когда вступать в бой.",
    "Remember: If you engage the enemy flagship in a fair fight, you will lose.":
        "В бою на равных вражеский флагман вас одолеет.",
    "Your forces": "Ваш флот", "Enemy forces": "Флот противника", "Mercenary raiders": "Рейдеры-наёмники",
    "Hegemony convoy with escort": "Конвой Гегемонии с охранением",
    "The Hegemony convoy will attempt to flee towards the top of the map": "Конвой Гегемонии попытается уйти за верхний край карты",
    "Controlling the Nav Buoys is critical to preventing a quick escape": "Захватите навигационные буи, чтобы конвой не смог быстро уйти",
    "Ordering a fleetwide search & destroy will make your ships more aggressive":
        "Общий приказ «Найти и уничтожить» заставит корабли действовать агрессивнее",
    "Ordering your ships to eliminate a target will make them more aggressive":
        "Корабли действуют решительнее, если вы прикажете уничтожить конкретную цель",
}
CALL = re.compile(r'(?m)^([ \t]*api\.(?:setFleetTagline\(FleetSide\.(?:PLAYER|ENEMY),\s*|addBriefingItem\()"'
                  r')([^"\r\n]*?)("\);)')


def render_missions(core):
    directory = core / "data/missions"
    with (directory / "mission_list.csv").open(encoding="utf-8", newline="") as stream:
        listed = [r["mission"].strip() for r in csv.DictReader(stream) if r["mission"].strip()]
    require(set(listed) == set(TITLES), "Unexpected RC9 mission roster")
    changes = {}
    seen = set()
    for mission in listed:
        dest = f"data/missions/{mission}/"
        descriptor = (core / dest / "descriptor.json").read_bytes()
        data, count = localized(descriptor, lambda x: TITLES[mission] if x.keys == ("title",) else None)
        require(count == 1, f"Mission title missing: {mission}")
        changes[dest + "descriptor.json"] = data
        # ASCII Unicode escapes work regardless of the host JRE's Java source encoding.
        def caption(match):
            text = match[2]
            seen.add(text)
            value = "".join(c if 32 <= ord(c) < 127 else f"\\u{ord(c):04x}" for c in BRIEFINGS[text])
            require('"' not in value, f"Unescaped Java quote: {mission}")
            return match[1] + value + match[3]

        name = dest + "MissionDefinition.java"
        raw = (core / name).read_bytes()
        updated, count = CALL.subn(caption, raw.decode("utf-8", "surrogateescape"))
        require(count >= 3, f"Mission briefing missing: {mission}")
        changes[name] = updated.encode("utf-8", "surrogateescape")
        story = Path(__file__).parent / "mission_stories" / (mission + ".txt")
        source = (core / dest / "mission_text.txt").read_bytes()
        before = [line.strip() for line in source.decode("utf-8", "surrogateescape").splitlines() if line.strip()]
        lines = story.read_text(encoding="utf-8").splitlines()
        after = [line.strip() for line in lines if line.strip()]
        require(len(before) == len(after) and before[1].startswith("Date: "), f"Mission structure changed: {mission}")
        date = before[1][6:]
        require(after[1] == "Дата: " + ("неизвестна" if date == "Unknown" else date), f"Mission date changed: {mission}")
        require(all(a == b for a, b in zip(before, after) if set(a) <= {" ", "*"}), f"Missing scene break: {mission}")
        eol = "\r\n" if b"\r\n" in source else "\n"
        changes[dest + "mission_text.txt"] = (eol.join(lines) + eol).encode("utf-8")
    require(seen == BRIEFINGS.keys(), "Unexpected briefing text in the RC9 campaign")
    return changes
