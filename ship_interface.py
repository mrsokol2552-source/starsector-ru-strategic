"""Display constants used in the ship and fighter specifications and equipment panels."""

HULL_SIZES = {"Capital": "Крупный", "Cruiser": "Крейсер", "Destroyer": "Эсминец",
              "Frigate": "Фрегат", "Fighter": "Истребитель"}
STATS = {
    "Ordnance points": "Очки оснащения", "Hull integrity": "Прочность корпуса",
    "Armor rating": "Броня", "Phase Cloak": "Фазовая маскировка",
    "Defense": "Защита", "Special": "Особая", "Top speed": "Макс. скорость",
}
SHIP_PANELS = {
    "loading/specs/O00o": {" class": "", "-class": "", " class ": ", ", "-class ": ", "},
    "campaign/ui/trade/B": {
        **HULL_SIZES, **STATS,
        "Logistical data": "Снабжение", " (mothballed)": " (на консервации)",
        "Combat performance": "Боевые характеристики", "Hull size": "Размер корпуса",
        "Relative size": "Размер", "Cloak activation cost": "Вход в фазу",
        "Cloak upkeep/sec": "В фазе, ед./с", "Front Shield": "Лобовой щит", "Omni Shield": "Поворотный щит",
        "Shield arc": "Дуга щита", "Shield upkeep/sec": "Щит, ед./с", "Flux/damage": "Нагрузка/урон",
        "None": "Нет", "Flux capacity": "Запас нагрузки", "Flux dissipation": "Рассеивание",
        "Combat speed": "Скорость в бою", "Maneuverability": "Манёвренность", "Not available (module)": "Недоступно для модуля",
        "Maintenance (supplies/mo)": "Снабжение (прип./мес.)", "Fuel / light year, jump cost": "Топливо / св. год, за прыжок",
        "Peak performance (sec)": "Время в бою (с)", "  Recovery cost (supplies)": "  Восстановление (прип.)",
        "  Recovery rate (per day)": "  Восстановление за сутки", "Skeleton crew required": "Мин. экипаж",
        "Maintenance (sup/mo)": "Припасы/мес.", "Fuel / ly, jump cost": "Топл./св. год, прыжок",
        "Peak performance": "Время в бою", "  Recovery (supplies)": "  На ремонт, прип.",
        "Skeleton crew": "Мин. экипаж", "  Recovery (/ day)": "  Ремонт за сутки",
        "CR per fighter deployed": "БГ за истребитель", "CR per deployment": "БГ за ввод в бой",
        "  Deployment points": "  Очки развёртывания", "Unlimited": "Без ограничения",
        "Crew complement": "Экипаж", "Crew salary / month": "Жалованье в месяц", "Crew salary": "Жалованье",
        "Sensor profile": "Заметность", "Sensor strength": "Мощность сенсоров", "Cargo capacity": "Трюм",
        "Maximum crew": "Места для экипажа", "Fuel capacity": "Запас топлива", "Maximum burn": "Макс. ход",
        "Parts / d-mod repaired": "Детали за дефект", "Shield upkeep / sec": "Расход щита/с",
        "Shield flux / damage": "Нагрузка щита/урон",
    },
    "campaign/ui/trade/Object": {
        **STATS, "Technical data": "Характеристики", "Primary role": "Назначение",
        "Crew per fighter": "Экипаж машины", "Maximum support range": "Дальность поддержки",
        "Maximum engagement range": "Боевой радиус", "Fighters in wing": "Машин в звене",
        "Base replacement time (seconds)": "Время замены (с)", "Front shield": "Лобовой щит",
        "Omni shield": "Поворотный щит",
    },
    "prototype/Utils": {
        **HULL_SIZES, "Station": "Станция", "hull size": "размер корпуса", "relative size": "размер",
        "Design type: ": "Разработка: ",
    },
    "ui/impl/FleetMemberOrdnancePanel": {
        "Special:": "Особое:", "System:": "Система:", "Mounts:": "Точки подвески:",
        "Armaments:": "Вооружение:", "Hull mods:": "Модификации:", "None": "Нет",
        "Large": "Большая", "Medium": "Средняя", "Small": "Малая", " Ballistic": " баллистическая",
        " Energy": " энергетическая", " Missile": " ракетная", " Universal": " универсальная",
        " Hybrid": " гибридная", " Synergy": " синергетическая", " Composite": " комбинированная",
        "Fighter Bay": "Ангар", " flux vents": " рассеивателей", " flux vent": " рассеиватель",
        " flux capacitors": " конденсаторов", " flux capacitor": " конденсатор",
    },
}
