"""Russian battle controls, mission panels and scripted tutorial text for RC9."""

from io import BytesIO
import json
from pathlib import Path
from zipfile import ZipFile

from catalog import string_constants
from patch import require

CLASSES = {
    "title/Object/A": {
        "armament": "вооружение", "armor": "броня", "hull": "корпус", "shield efficiency": "эффективность щита",
        "shield upkeep": "поддержание щита", "flux capacity": "запас нагрузки", "flux dissipation": "рассеивание нагрузки",
        "top speed": "предельная скорость", "maneuverability": "манёвренность", "flight decks: ": "полётных палуб: ",
    },
    "title/Object/C": {
        "Mission: ": "Миссия: ", "This will reset your fleet for this mission to its original state.\n\nAre you sure?":
            "Восстановить исходное оснащение флота для этой миссии?", "Yes": "Да", "No": "Нет",
        "Error loading mission preview.\n": "Не удалось загрузить описание миссии.\n",
        "\n\nCheck starfarer.log for details.": "\n\nПодробности в журнале игры.",
    },
    "title/Object/D": {"Refit": "Ангар", "Reset": "Сброс"},
    "title/Object/" + "OOo" + "O" * 253: {
        "Click on an icon for more info": "Щёлкните по значку, чтобы узнать больше",
        "Attacking": "Атакует", "Escaping": "Отступает",
    },
    "ui/impl/O": {
        "Deployment Pts": "Очки развёрт.", "Command Points": "Очки команд.", "Clean Disengage": "Отрыв",
        "Reinforcements": "Подкрепления", "Standing Orders": "Общие приказы",
        "Search & Destroy": "Найти и уничтожить", "Full Retreat!": "Общий отход!",
    },
    "ui/impl/oO0O": {
        "Allies": "Союзники", "Opponents": "Противники", "Show advanced options >>>": "Другие настройки >>>",
        "<<< Hide advanced options": "<<< Скрыть настройки", "Deploy": "В бой", "All": "Все", "Cancel": "Отмена",
        "Deployed": "В бою", "Combat time: ": "Время в бою: ", " seconds": " с",
        "No ships deployed": "В бою пока нет кораблей", "No allied ships deployed": "Союзники ещё не вступили в бой",
        "Deploy opposing ships for simulation": "Выберите противников для симуляции",
        "Select ships from other categories\n                  to add them here": "Выберите корабли в других разделах,\nчтобы добавить их сюда",
        "      Destroy ships in battle\nto unlock them for simulation": "Уничтожайте корабли в бою,\nчтобы открыть их в симуляторе",
        "Projected deployment recovery cost: ": "На восстановление потребуется: ",
        " supplies": " припасов", ", officer combat bonus: ": ", боевой бонус офицера: ",
    },
    "ui/ooo0": {"Search & Destroy": "Найти и уничтожить", "Full Assault!": "Общий штурм!",
                "Full Assault!   (on)": "Общий штурм!   (вкл.)"},
    "combat/ooOO/super": {
        "Paused. Press ": "Пауза. Нажмите ", " to unpause.": ", чтобы продолжить.",
        " again to unpause.": " ещё раз, чтобы продолжить.",
        "Click on an icon to assign the ship to a task": "Выберите значок задачи для корабля",
        "No valid task target for ": "Нет подходящей цели для задачи ",
    },
    "combat/CombatState": {
        "The enemy fleet is defeated. Press ESCAPE to end the battle at any time.":
            "Вражеский флот разбит. Нажмите ESCAPE, когда захотите завершить бой.",
        "Camera: standard": "Камера: обычная", "Camera: free pan": "Камера: свободная",
        "Camera: locked on ship": "Камера: следует за кораблём", "Paused. Press ": "Пауза. Нажмите ",
        " again to unpause.": " ещё раз, чтобы продолжить.",
        "Ship is not combat-ready, controls are locked.": "Корабль не готов к бою. Управление заблокировано.",
        "Order your flagship to retreat? You will be able to transfer command to another ship.":
            "Приказать флагману отступить? Вы сможете перенести флаг на другой корабль.",
        "Are you sure?\n\nOrdering a full assault will cancel all existing assignments and make your ships engage the enemy forces more aggressively, potentially exposing them to greater danger.\n\nCreating a new assignment (other than \"Eliminate\" or \"Fighter Strike\") will cancel this order; toggling it off directly uses a command point.":
            "Приказать флоту начать общий штурм?\n\nВсе текущие задачи будут отменены. Корабли станут действовать решительнее и могут подвергнуться большей опасности.\n\nЛюбая новая задача, кроме уничтожения цели или удара авиации, отменит штурм. Чтобы отменить его вручную, нужно очко командования.",
        "Station autopilot enabled and may not be disengaged.": "Станцией управляет автопилот. Отключить его нельзя.",
        "Autopilot enabled. Any attempt at manual ship control will disable it.":
            "Автопилот включён. Ручное управление кораблём отключит его.", "Autopilot disabled.": "Автопилот выключен.",
        "Ok": "Хорошо", "Yes": "Да", "No": "Нет", "Cancel": "Отмена",
    },
}
for edge, direction in (("bottom", "нижнего"), ("top", "верхнего")):
    CLASSES["combat/CombatState"][
        "Order a full retreat?\n\nAll ships not already retreating will be issued a \"Retreat\" order. "
        "You will not be able to deploy reinforcements or give any more orders.\n\n"
        f"Your flagship can retreat from the battlefield by reaching the {edge} edge of the map."
    ] = ("Приказать всему флоту отступить?\n\nВсе оставшиеся корабли начнут отход. Вводить подкрепления "
         f"и отдавать новые приказы больше не получится.\n\nЧтобы вывести флагман из боя, достигните {direction} края карты.")

PRONOUNS = {
    "sir": "сэр", "brother": "брат", "his": "его", "him": "его", "he": "он", "ma'am": "мэм", "sister": "сестра",
    "her": "её", "she": "она", "walker": "странник", "himself": "сам", "herself": "сама", "man": "мужчина", "woman": "женщина",
}
TOKENS = {key: ru for en, value in PRONOUNS.items()
          for key, ru in ((en, value), (en.capitalize(), value.capitalize()))}
TOKENS.update({" star system": " (звёздная система)", "hyperspace": "гиперпространство", "fleet": "флот", "ship": "корабль"})


def indexed_tutorial(archive):
    records = json.loads(Path(__file__).with_name("combat_tutorial.json").read_text(encoding="utf-8"))
    result = {}
    with ZipFile(BytesIO(archive)) as jar:
        for name, rows in records.items():
            constants = dict(string_constants(jar.read("com/fs/starfarer/" + name + ".class")))
            changes = result[name] = {}
            for index, russian in rows.items():
                original = constants[int(index)]
                for marker in ("|", "<highlight>", "</highlight>"):
                    require(original.count(marker) == russian.count(marker), f"Tutorial marker mismatch: {name}/{index}")
                changes[original] = russian
    return result
