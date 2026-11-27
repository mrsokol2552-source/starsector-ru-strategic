"""Player fleet status, ship statistics, and logistics tooltips in Windows RC9."""

LOGISTICS = "ui/impl/LogisticsTooltipFactory"
REPORT = "ui/impl/StandardTooltipV2"
MOTHBALLED = {" (mothballed)": " (законсервирован)"}
DAMAGE_AND_DEFENSE = {
    "Hull integrity": "Прочность корпуса",
    "Armor rating": "Броня",
    "Phase Cloak": "Фазовая маскировка",
    "Defense": "Защита",
    "Special": "Особое",
    "Top speed": "Максимальная скорость",
}
DEPLOYMENT = {
    "CR per fighter deployed": "Расход боеготовности на истребитель",
    "CR per deployment": "Расход боеготовности за бой",
    "Peak performance (sec)": "Время пиковой эффективности (с)",
    "Unlimited": "Без ограничений",
}

CLASSES = {
    f"{LOGISTICS}$1": {
        "Supply Use": "Расход припасов",
        "The fleet is carrying %s supplies and requires %s supplies per day.":
            "Припасов на борту: %s. Суточный расход: %s.",
        "Daily supply use:": "Суточный расход припасов",
        "Ship maintenance: %s": "Содержание кораблей: %s",
        "Ship repairs & CR recovery: %s": "Ремонт и восстановление боеготовности: %s",
        "Ship maintenance (mothballed): %s": "Содержание законсервированных кораблей: %s",
        "Crew upkeep: %s": "Содержание экипажа: %s",
        "Marine upkeep: %s": "Содержание десанта: %s",
        "Extra cargo capacity: %s": "Груз сверх вместимости: %s",
        "Extra fuel capacity: %s": "Топливо сверх вместимости: %s",
        "Extra personnel capacity: %s": "Люди сверх вместимости: %s",
        "Number of ships above maximum (": "Превышение лимита кораблей (",
    },
    f"{LOGISTICS}$2": {
        "Fleetwide Repairs": "Ремонт флота",
        "All ships are fully repaired.": "Все корабли отремонтированы.",
        "No supplies: repairs not possible.": "Для ремонта нужны припасы.",
        "All repairs should be finished in around %s days.": "До окончания ремонта примерно %s сут.",
    },
    f"{LOGISTICS}$3": {
        "Fleetwide Combat Readiness": "Боеготовность флота",
        "The average combat readiness of non-mothballed ships is %s. The average maximum combat readiness is %s.":
            "Средняя боеготовность действующих кораблей: %s. Средний максимум: %s.",
        "However, the fleet's crew is understrength, and the effective average combat readiness is %s.":
            "Из-за нехватки экипажа фактическая средняя боеготовность составляет %s.",
        "The fleet's ships are, on average, losing CR at a rate of %s per day due to a lack of supplies.":
            "Из-за нехватки припасов боеготовность кораблей падает в среднем на %s в сутки.",
        "The fleet's ships are, on average, losing CR at a rate of %s per day due to CR being above the maximum the fleet's crew can achieve.":
            "С текущей численностью экипажа флот не может поддерживать такую боеготовность. Она падает в среднем на %s в сутки.",
        "The fleet's ships are, on average, losing CR at a rate of %s per day.":
            "Боеготовность кораблей падает в среднем на %s в сутки.",
        "The fleet's ships are, on average, recovering CR at a rate of %s per day.":
            "Боеготовность кораблей восстанавливается в среднем на %s в сутки.",
    },
    f"{LOGISTICS}$4": {
        "Fleetwide Hull & Armor Status": "Состояние корпуса и брони",
        "Displays the average hull and armor status of the ships in your fleet. Larger ships are weighed more.\n\nDoes not include mothballed ships.":
            "Среднее состояние корпуса и брони действующих кораблей. Чем крупнее корабль, тем сильнее он влияет на показатель.",
    },
    f"{LOGISTICS}$5": {
        "Burn Level": "Скорость хода",
        "Maximum burn level: %s": "Максимальная скорость хода: %s",
        "Burn level of slowest ship": "Скорость самого медленного корабля",
        "This burn level translates to %s light years per day while in hyperspace.":
            "В гиперпространстве эта скорость соответствует %s св. г. в сутки.",
        "The following ships are the slowest ships in your fleet:": "Самые медленные корабли флота:",
        "Maximum burn level of the ships in your fleet:": "Максимальная скорость кораблей флота:",
    },
    f"{LOGISTICS}$6": {
        "Fuel Capacity": "Вместимость баков",
        "The total fuel capacity of your fleet is %s. The fleet is carrying %s fuel. Maintaining the excess capacity is costing %s supplies per day.":
            "Вместимость баков: %s. Топлива на борту: %s. Хранение излишков расходует %s ед. припасов в сутки.",
        "The total fuel capacity of your fleet is %s. The fleet is carrying %s fuel.":
            "Вместимость баков: %s. Топлива на борту: %s.",
        "The following ships are providing the most fuel capacity:": "Корабли с самыми вместительными баками:",
        "The following ships are providing fuel capacity:": "Вместимость баков по кораблям:",
        "Traveling in hyperspace requires %s fuel per equivalent normal-space light year. At the maximum burn level of %s, this translates to %s fuel and %s light years per day.":
            "В гиперпространстве флот расходует %s ед. топлива на световой год в пересчёте на обычное пространство. При скорости хода %s за сутки расходуется %s ед. топлива и флот проходит %s св. г.",
        "Ships consuming the most fuel per light year:": "Корабли с наибольшим расходом топлива на световой год:",
        "Fuel consumption per light year:": "Расход топлива на световой год:",
    },
    f"{LOGISTICS}$7": {
        "Personnel Capacity": "Места для персонала",
        "The total personnel capacity of your fleet is %s. There are %s crew and %s marine(s) - requiring %s capacity. Maintaining the excess capacity is costing %s supplies per day.":
            "Всего мест: %s. Экипаж: %s, десант: %s. Занято мест: %s. Содержание людей сверх нормы расходует %s ед. припасов в сутки.",
        "The total personnel capacity of your fleet is %s. There are %s crew and %s marine(s) using %s of the capacity.":
            "Всего мест: %s. Экипаж: %s, десант: %s. Занято мест: %s.",
        "The following ships are providing the most personnel capacity:": "Больше всего мест на этих кораблях:",
        "The following ships are providing personnel capacity:": "Места по кораблям:",
        "The fleet requires %s skeleton crew for all ships to function optimally.":
            "Минимальный экипаж для нормальной работы всех кораблей: %s чел.",
        "The following ships require the most crew:": "Самые многочисленные экипажи:",
        "The following ships require crew:": "Требуемый экипаж по кораблям:",
    },
    f"{LOGISTICS}$8": {
        "Cargo Capacity": "Вместимость трюмов",
        "The total cargo capacity of your fleet is %s. The fleet's cargo requires %s capacity. Maintaining the excess capacity is costing %s supplies per day.":
            "Вместимость трюмов: %s. Занято: %s. Хранение лишнего груза расходует %s ед. припасов в сутки.",
        "The total cargo capacity of your fleet is %s. The fleet's cargo is using %s of the capacity.":
            "Вместимость трюмов: %s. Занято: %s.",
        "The following ships are providing the most cargo capacity:": "Корабли с самыми вместительными трюмами:",
        "The following ships are providing cargo capacity:": "Вместимость трюмов по кораблям:",
    },
    **{f"{LOGISTICS}${suffix}": MOTHBALLED for suffix in ("6$2", "7$2", "7$4", "8$2")},
    f"{REPORT}$1": {
        **DEPLOYMENT,
        "Hull integrity": "Прочность корпуса",
        "Combat readiness": "Боеготовность",
        "Disabled or destroyed": "Выведен из строя или уничтожен",
        "Mothballed, can not be deployed": "Законсервирован. Развёртывание невозможно.",
        "Not combat-ready, can not be deployed": "Боеготовность слишком низкая для развёртывания.",
        "Risks hull damage and critical malfunctions": "Возможны повреждения корпуса и серьёзные отказы",
        "Risks malfunctions during deployment": "Возможны отказы при развёртывании",
        "Ready for deployment": "Готов к развёртыванию",
        "Special modifications: ": "Особые модификации: ",
        "Replacement chassis": "Сменный корпус",
        "Deployment points": "Очки развёртывания",
        "Deployment recovery cost (supplies)": "Восстановление после боя (припасы)",
    },
    f"{REPORT}$4": {
        "Personnel Report": "Отчёт по персоналу",
        "Crew capacity (skeleton crew required)": "Места (минимальный экипаж)",
        "Total skeleton crew needed": "Минимальный экипаж флота",
        "Marines": "Десант",
        "Supplies/day consumed by personnel": "Припасы на персонал в сутки",
    },
    f"{REPORT}$5": {"Cargo Capacity": "Вместимость трюмов"},
    f"{REPORT}$6": {
        "Fuel Report": "Отчёт по топливу",
        "Fuel capacity (used per light year)": "Объём баков (расход на св. г.)",
        "Total fuel used per light year": "Общий расход на световой год",
        "Travel range (light years)": "Дальность перелёта (св. г.)",
    },
    f"{REPORT}$7": {"Fleet Points": "Очки флота"},
    f"{REPORT}$8": {"Logistics Report": "Отчёт по снабжению"},
    f"{REPORT}$9": {
        "Unidentified Fleet": "Неопознанный флот",
        "Unidentified Entity": "Неопознанный объект",
        "Unidentified Contact": "Неопознанный сигнал",
        "Unidentified sensor contact. If it's a fleet, it's running with its transponder turned off.":
            "Сенсоры засекли неизвестный объект. Если это флот, его транспондер выключен.",
        "Maximum burn: ": "Макс. скорость хода: ",
        "Hostile": "Враждебный", "Friendly": "Дружественный", "Neutral": "Нейтральный", "Unknown": "Неизвестно",
    },
    f"{REPORT}$15": {"Sells for: ": "Цена продажи: ", " per unit.": " за ед.", "Base value: ": "Базовая цена: "},
    f"{REPORT}$16": {"Cargo space: ": "Место в трюме: "},
    "campaign/ui/trade/return": {
        "Cargo": "Груз", "Cargo Manifest": "Грузовой манифест", "Jettison": "Сброс груза",
        "Salvaged Items": "Найденные предметы", "Manifest": "Манифест", "Credits": "Кредиты",
    },
    "ui/newui/W": {"Click to assign an ability": "Нажмите, чтобы назначить действие"},
    "campaign/ui/trade/B": {
        **MOTHBALLED,
        **DAMAGE_AND_DEFENSE,
        **DEPLOYMENT,
        "Logistical data": "Снабжение",
        "Combat performance": "Боевые характеристики",
        "Hull size": "Размер корпуса",
        "Relative size": "Относительный размер",
        "Cloak activation cost": "Поток при включении маскировки",
        "Cloak upkeep/sec": "Поток маскировки в сек.",
        "Front Shield": "Фронтальный щит",
        "Omni Shield": "Круговой щит",
        "Shield arc": "Сектор щита",
        "Shield upkeep/sec": "Поток щита в сек.",
        "Flux/damage": "Поток на ед. урона",
        "Flux capacity": "Ёмкость потока",
        "Flux dissipation": "Рассеивание потока",
        "Combat speed": "Скорость в бою",
        "Maneuverability": "Манёвренность",
        "Not available (module)": "Недоступно для модуля",
        "Capital": "Линкор",
        "Cruiser": "Крейсер",
        "Destroyer": "Эсминец",
        "Frigate": "Фрегат",
        "Fighter": "Истребитель",
        "Ordnance points": "Очки оснащения",
        "Maintenance (supplies/mo)": "Содержание (припасы в мес.)",
        "Fuel / light year, jump cost": "Топливо на св. г. и прыжок",
        "  Recovery cost (supplies)": "  Восстановление (припасы)",
        "  Recovery rate (per day)": "  Восстановление в сутки",
        "Skeleton crew required": "Минимальный экипаж",
        "Maintenance (sup/mo)": "Содержание (прип./мес.)",
        "Fuel / ly, jump cost": "Топливо на св. г. и прыжок",
        "Peak performance": "Пиковая эффективность",
        "  Recovery (supplies)": "  Восстановление (прип.)",
        "Skeleton crew": "Минимальный экипаж",
        "  Recovery (/ day)": "  Восстановление в сутки",
        "  Deployment points": "  Очки развёртывания",
        "Crew complement": "Экипаж",
        "Crew salary / month": "Жалованье экипажа в мес.",
        "Crew salary": "Жалованье экипажа",
        "Sensor profile": "Заметность",
        "Sensor strength": "Мощность сенсоров",
        "Cargo capacity": "Вместимость трюма",
        "Maximum crew": "Мест для персонала",
        "Fuel capacity": "Объём баков",
        "Maximum burn": "Макс. скорость хода",
        "Parts / d-mod repaired": "Детали на устранение дефекта",
        "Shield upkeep / sec": "Поток щита в сек.",
        "Shield flux / damage": "Поток щита на ед. урона",
        "maneuverability": "манёвренность",
    },
    "campaign/ui/trade/Object": {
        **DAMAGE_AND_DEFENSE,
        "Technical data": "Технические характеристики",
        "Primary role": "Основная роль",
        "Ordnance points": "Очки оснащения",
        "Crew per fighter": "Экипаж истребителя",
        "Maximum support range": "Дальность поддержки",
        "Maximum engagement range": "Дальность атаки",
        "Fighters in wing": "Истребителей в звене",
        "Base replacement time (seconds)": "Время пополнения звена (с)",
        "Front shield": "Фронтальный щит",
        "Omni shield": "Круговой щит",
    },
}
