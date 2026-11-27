"""Approved base-game names and frequently repeated dialog options."""

import argparse
import json
from pathlib import Path

from catalog import read_items
from draft_llm import validate
from equipment_names import SYSTEMS, WEAPONS
from fleet_terms import BY_ID, BY_SOURCE
from patch import atomic_write, fit_fonts, require

NAMES = {
    "data/shipsystems/ship_systems.csv": SYSTEMS,
    "data/weapons/weapon_data.csv": WEAPONS,
    "data/characters/skills/aptitude_data.csv": {
        "combat": "Бой", "leadership": "Командование", "technology": "Технологии", "industry": "Промышленность",
    },
    "data/characters/skills/skill_data.csv": {
        "helmsmanship": "Пилотирование", "combat_endurance": "Боевая выносливость",
        "impact_mitigation": "Защита от попаданий", "damage_control": "Борьба за живучесть",
        "field_modulation": "Модуляция полей", "point_defense": "Ближняя оборона", "target_analysis": "Анализ целей",
        "ballistic_mastery": "Баллистическое оружие", "systems_expertise": "Корабельные системы",
        "missile_specialization": "Ракетное оружие", "tactical_drills": "Тактические учения",
        "coordinated_maneuvers": "Согласованные манёвры", "wolfpack_tactics": "Волчья стая",
        "crew_training": "Подготовка экипажей", "fighter_uplink": "Связь с истребителями", "carrier_group": "Авианосная группа",
        "officer_training": "Подготовка офицеров", "officer_management": "Офицерский состав",
        "best_of_the_best": "Лучшие из лучших", "support_doctrine": "Доктрина поддержки",
        "force_concentration": "Сосредоточение сил", "navigation": "Навигация", "sensors": "Сенсоры",
        "gunnery_implants": "Стрелковые импланты", "energy_weapon_mastery": "Энергетическое оружие",
        "electronic_warfare": "Радиоэлектронная борьба", "flux_regulation": "Управление нагрузкой",
        "cybernetic_augmentation": "Кибернетические улучшения", "phase_corps": "Настройка фазовых катушек",
        "special_modifications": "Особые модификации", "neural_link": "Нейросвязь", "automated_ships": "Беспилотные корабли",
        "bulk_transport": "Грузовые перевозки", "salvaging": "Сбор трофеев", "field_repairs": "Полевой ремонт",
        "ordnance_expert": "Оснащение корабля", "polarized_armor": "Поляризованная обшивка",
        "containment_procedures": "Аварийные протоколы", "makeshift_equipment": "Подручное оборудование",
        "industrial_planning": "Промышленное планирование", "derelict_contingent": "Эксплуатация изношенных кораблей",
        "hull_restoration": "Восстановление корпуса", "omega_ecm": "РЭБ Омеги", "hypercognition": "Сверхмышление",
        "space_operations": "Космические операции", "planetary_operations": "Наземные операции",
        "colony_management": "Управление колонией", "strike_commander": "Командир ударной авиации",
        "ranged_specialization": "Дальний бой", "shield_modulation": "Модуляция щитов",
        "phase_mastery": "Владение фазой", "reliability_engineering": "Инженерная надёжность",
        "weapon_drills": "Орудийные учения", "auxiliary_support": "Вспомогательные силы",
    },
    "data/campaign/abilities.csv": {
        "transponder": "Транспондер",
        "go_dark": "Скрытный ход",
        "sensor_burst": "Импульс сенсоров",
        "emergency_burn": "Экстренное ускорение",
        "sustained_burn": "Постоянное ускорение",
        "interdiction_pulse": "Импульсный подавитель",
        "scavenge": "Сбор обломков",
        "gravitic_scan": "Детектор нейтрино",
        "fracture_jump": "Поперечный прыжок",
        "remote_survey": "Дистанционное обследование",
        "distress_call": "Сигнал бедствия",
        "reverse_polarity": "Смена полярности",
        "generate_slipsurge": "Создание гипервсплеска",
    },
    "data/campaign/commodities.csv": {
        "supplies": "Припасы",
        "fuel": "Топливо",
        "crew": "Экипаж",
        "marines": "Десантники",
        "parts": "Комплектующие Домена",
        "food": "Продовольствие",
        "organics": "Органика",
        "volatiles": "Летучие вещества",
        "ore": "Руда",
        "rare_ore": "Трансплутониевая руда",
        "metals": "Металлы",
        "rare_metals": "Трансплутониевые материалы",
        "heavy_machinery": "Тяжёлая техника",
        "domestic_goods": "Товары первой необходимости",
        "organs": "Донорские органы",
        "drugs": "Наркотики",
        "hand_weapons": "Тяжёлое вооружение",
        "luxury_goods": "Предметы роскоши",
        "lobster": "Вольтурнский омар",
        "ships": "Корпуса и вооружение кораблей",
        "ai_cores": "Ядра ИИ",
        "alpha_core": "Альфа-ядро",
        "beta_core": "Бета-ядро",
        "gamma_core": "Гамма-ядро",
        "omega_core": "Омега-ядро",
        "survey_data": "Данные обследования",
        "survey_data_1": "Данные обследования класса I",
        "survey_data_2": "Данные обследования класса II",
        "survey_data_3": "Данные обследования класса III",
        "survey_data_4": "Данные обследования класса IV",
        "survey_data_5": "Данные обследования класса V",
        "blueprints": "Чертежи",
        "ship_weapons": "Корабельное оборудование",
        "credits": "Кредиты",
    },
    "data/campaign/industries.csv": {
        "population": "Население и инфраструктура",
        "farming": "Земледелие",
        "aquaculture": "Аквакультура",
        "mining": "Горнодобыча",
        "techmining": "Раскопки технологий",
        "refining": "Переработка сырья",
        "spaceport": "Космопорт",
        "megaport": "Мегапорт",
        "lightindustry": "Лёгкая промышленность",
        "heavyindustry": "Тяжёлая промышленность",
        "orbitalworks": "Орбитальный комплекс",
        "fuelprod": "Производство топлива",
        "commerce": "Торговля",
        "station_base": "Орбитальная станция",
        "orbitalstation": "Орбитальная станция (низкие технологии)",
        "battlestation": "Боевая станция (низкие технологии)",
        "starfortress": "Звёздная крепость (низкие технологии)",
        "orbitalstation_mid": "Орбитальная станция (средние технологии)",
        "battlestation_mid": "Боевая станция (средние технологии)",
        "starfortress_mid": "Звёздная крепость (средние технологии)",
        "orbitalstation_high": "Орбитальная станция (высокие технологии)",
        "battlestation_high": "Боевая станция (высокие технологии)",
        "starfortress_high": "Звёздная крепость (высокие технологии)",
        "grounddefenses": "Наземная оборона",
        "heavybatteries": "Тяжёлые батареи",
        "patrolhq": "Штаб патрулей",
        "militarybase": "Военная база",
        "highcommand": "Высшее командование",
        "lionsguard": "Штаб Львиной гвардии",
        "planetaryshield": "Планетарный щит",
        "waystation": "Перевалочная база",
        "cryosanctum": "Криосвятилище",
        "cryorevival": "Центр разморозки",
    },
}

OPTIONS = {
    "Continue": "Продолжить",
    "Cut the comm link": "Закрыть канал связи",
    "Leave": "Уйти",
    "Decline": "Отказаться",
    "Accept": "Согласиться",
    "Cut the comms": "Закрыть канал связи",
    "Say nothing": "Промолчать",
    "Back": "Назад",
    "back": "Назад",
    "Cut the link": "Закрыть канал связи",
    '"Yes?"': "«Да?»",
    "Return to the bar": "Вернуться в бар",
    '"Glory to the Sindrian Diktat."': "«Слава Синдрийскому диктату».",
    '"Yes."': "«Да».",
    "Transfer the credits": "Перевести кредиты",
    "Speak of other things": "Сменить тему",
    '"No."': "«Нет».",
    '"I accept."': "«Я согласен».",
    "Return to file directory": "Вернуться к списку файлов",
    '"Glory to the Sindrian Diktat!"': "«Слава Синдрийскому диктату!»",
    '"Never mind."': "«Неважно».",
    "Refuse and cut the comm link": "Отказаться и закрыть канал связи",
    "Never mind": "Неважно",
    "Return to your shuttle": "Вернуться к шаттлу",
    '"Let\'s talk about something else."': "«Давайте сменим тему».",
    '"Patch it through to my TriPad."': "«Соедините с моим TriPad».",
    "Look back to the bar": "Оглянуться на бар",
    "Explore the ruins": "Осмотреть руины",
    "Cut the commlink": "Закрыть канал связи",
    "Assess the ship's salvage value": "Оценить трофейную ценность корабля",
    "End the conversation": "Закончить разговор",
    "Take a shuttle to visit the Luddic shrine": "Лететь на шаттле к святилищу Лудда",
    "Leave this place": "Уйти отсюда",
    "Decline, close comms, and power up weapons": "Отказать, закрыть связь и включить оружие",
    '"Perhaps another time."': "«Может быть, в другой раз».",
    '"Put them through."': "«Соедините».",
    "Refuse": "Отказаться",
    "Talk your way out of it": "Попытаться договориться",
    "Say your good-byes and leave": "Попрощаться и уйти",
    "Pay the bribe": "Дать взятку",
    "Remain standing": "Остаться стоять",
    "Close comms": "Закрыть канал связи",
    '"It\'s a deal."': "«Договорились».",
    "Decline and cut the comm link": "Отказаться и закрыть канал связи",
    "Decline, but trace the comms for a target for a marine raid": "Отказаться, но отследить сигнал для высадки десанта",
    "Decline, close comms": "Отказаться и закрыть канал связи",
    '"Nope, nothing yet." (lie)': "«Нет, пока ничего». (солгать)",
    '"Burn bright."': "«Гори ярко».",
    "Say your farewells and cut the comm link": "Попрощаться и закрыть канал связи",
    "Transfer the data": "Передать данные",
    "Belay the order": "Отменить приказ",
    '"Maybe later." (back)': "«Может быть, позже». (назад)",
}


def select(rows):
    translations = {}
    for row in rows:
        key = (row["file"], row.get("column"), row["sha256"])
        scope = key[:2]
        if scope in BY_SOURCE:
            value = BY_SOURCE[scope].get(row["source"])
        elif scope in BY_ID:
            value = BY_ID[scope].get(row["id"])
        elif row.get("column") == "options":
            value = OPTIONS.get(row["source"])
        elif row.get("column") == "name":
            value = NAMES.get(row["file"], {}).get(row["id"])
        else:
            continue
        if value is None or value == row["source"]:
            continue
        value = fit_fonts(value)
        reason = validate(row["source"], value)
        require(reason is None, f"Invalid reviewed text for {row['file']}/{row['id']}: {reason}")
        require(translations.get(key, value) == value, f"Ambiguous source: {key}")
        translations[key] = value

    return translations


def build(catalog, output):
    translations = select(read_items(catalog))
    content = "".join(
        json.dumps({"file": file, "column": col, "sha256": key, "translation": value, "status": "reviewed"},
                   ensure_ascii=False) + "\n"
        for (file, col, key), value in sorted(translations.items())
    )
    atomic_write(output, content.encode("utf-8"))
    print(f"Reviewed translations: {len(translations)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("catalog", type=Path)
    parser.add_argument("output", type=Path)
    options = parser.parse_args()
    build(options.catalog, options.output)
