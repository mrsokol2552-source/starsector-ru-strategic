"""RC9 player-faction form, character labels and compact campaign calendar."""

from struct import pack


FACTION = "campaign/ui/marketinfo/o0Oo"
CHARACTER = "coreui/ooO0"
CALENDAR = "campaign/ui/whilesuper"
TARGETS = {"com/fs/starfarer/" + name + ".class" for name in (FACTION, CHARACTER, CALENDAR)}

INTRO = ("Now that you have planet-based or otherwise static assets, you'll need to set up your faction's "
         "name and flag. You can always change these later, by clicking on your faction's name in the colony screen.")
INTRO_RU = ("У вас появилась постоянная база. Выберите название и флаг своей фракции. "
            "Чтобы изменить их позже, нажмите на название фракции на экране колонии.")

# This class uses these nouns only in its picker for a freshly generated player name.
ORGANIZATIONS = {
    "Administration": "Администрация", "Accord": "Содружество", "AG": "Концерн",
    "Agency": "Агентство", "Alliance": "Альянс", "Armada": "Армада", "Assembly": "Ассамблея",
    "Association": "Ассоциация", "Authority": "Управление", "Bond": "Союз", "Cabal": "Кабал",
    "Cartel": "Картель", "Cell": "Ячейка", "Charter": "Хартия", "Chorus": "Хор",
    "Co": "Компания", "Coalition": "Коалиция", "Compact": "Союз", "Commonwealth": "Содружество",
    "Corpus": "Корпус", "Council": "Совет", "Collective": "Коллектив", "Collaboration": "Содружество",
    "Collusion": "Альянс", "Column": "Колонна", "Consciousness": "Сознание", "Conspiracy": "Заговор",
    "Corp": "Корпорация", "Corps": "Корпус", "Corporation": "Корпорация", "Complot": "Братство",
    "Combine": "Комбинат", "Company": "Компания", "Conglomerate": "Конгломерат",
    "Cooperative": "Кооператив", "Cosmopol": "Космополис", "Crown": "Корона",
    "Demarchy": "Демархия", "Division": "Дивизион", "Empire": "Империя", "Faction": "Фракция",
    "Federation": "Федерация", "Fleet": "Флот", "Formation": "Соединение", "Foundation": "Фонд",
    "Fraction": "Фракция", "Fusion": "Объединение", "Gang": "Банда", "Group": "Группа",
    "Guild": "Гильдия", "House": "Дом", "Imperium": "Империум", "Inc": "Корпорация",
    "League": "Лига", "Legion": "Легион", "LTD": "Компания", "MC": "Клуб", "Megacorp": "Мегакорпорация",
    "Mutuality": "Содружество", "Pact": "Пакт", "Partnership": "Товарищество", "PLC": "Общество",
    "Plot": "Заговор", "Polity": "Республика", "Project": "Проект", "Republic": "Республика",
    "Society": "Общество", "Syncretism": "Единство", "Sovereignty": "Держава", "Syndicate": "Синдикат",
    "Swarm": "Рой", "Traders": "Гильдия торговцев", "Trust": "Трест", "Tech": "Техноцентр",
    "Unit": "Отряд", "Unity": "Единство", "United": "Объединение", "Union": "Союз",
}

CLASSES = {
    FACTION: {
        **ORGANIZATIONS,
        INTRO: INTRO_RU,
        INTRO.replace("flag. You", "flag. \n\nYou"): INTRO_RU.replace("фракции. Чтобы", "фракции.\n\nЧтобы"),
        "Continue": "Продолжить",
        "Faction name:": "Название фракции",
        "Generate": "Подобрать",
        'Does the name require a "the" in front of it, where appropriate?':
            "Нужен ли артикль the перед названием в английском тексте?",
        'Should "is" or "are" be used with the name, where appropriate?':
            "Какую форму глагола использовать в английском тексте?",
        'Should "a" or "an" be used with the name, where appropriate?':
            "Какой неопределённый артикль использовать в английском тексте?",
        'Use "a"': "Артикль a", 'Use "an"': "Артикль an", 'Use "the"': "Артикль the",
        'No "the"': "Без the", 'Use "is"': "Ед. число (is)", 'Use "are"': "Мн. число (are)",
        "What ship name prefix should be used? Can be empty.": "Префикс названий кораблей. Можно оставить пустым.",
        "Cancel": "Отмена", "Confirm": "Принять", "Example usage:": "Пример сообщения",
        "Selected flag": "Выбранный флаг", "Intrepid": "Неустрашимый",
    },
    **{name: {"Level ": "Уровень "} for name in
       ("coreui/H", "coreui/Oo0o", CHARACTER, "ui/impl/L$1", "ui/impl/StandardTooltipV2$3")},
}
API_CLASSES = {"api/impl/campaign/OfficerLevelupPluginImpl": {"Level ": "Уровень "}}
SKILL_TIERS = "api/impl/campaign/skills/AptitudeDesc$Level0"
API_CLASSES.update({
    SKILL_TIERS: {
        ("    - Choose enough skills in lower tiers to unlock the next tier\n"
         "    - It's possible to skip a tier by taking more skills in lower tiers instead\n"
         "    - Reaching the top tier requires 4 skill points, plus 1 more to take one of the top skills\n"
         "    - Taking the second top tier skill requires an additional 2 points spent in lower tier skills\n"
         '    - Skills that only affect the piloted ship can be made "elite" at the cost of a '):
            ("    - Открывайте новые ступени, изучая умения на предыдущих.\n"
             "    - Ступень можно пропустить, вложив больше очков в предыдущие умения.\n"
             "    - Чтобы открыть высшую ступень, вложите 4 очка навыков. Ещё 1 очко нужно для её первого умения.\n"
             "    - Для второго умения высшей ступени вложите ещё 2 очка в предыдущие ступени.\n"
             "    - Умения, действующие только на ваш корабль, можно улучшить до элитных за "),
        " point\n": " очко.\n", " point": " очко",
        "Skills that have been made elite in the past can be re-made elite at no cost\n":
            "Если у умения уже был элитный статус, его можно вернуть бесплатно.\n",
    },
    "api/impl/campaign/procgen/SectorProcGen": {
        "Generating sector...": "Создание сектора...", "Generating constellations...": "Создание созвездий...",
        "Generating objects...": "Создание объектов...", "Finishing generation...": "Завершение подготовки сектора...",
    },
})

# These labels are local to the save cards. Unit abbreviations work with every value.
SAVE_CARD = {
    "Cycle ": "Цикл ", "Month ": "Месяц ", "Day ": "День ",
    "EEE, MMM d, yyyy, hh:mm a": "dd.MM.yyyy HH:mm",
    "Incompatible with enabled mods": "Несовместимо с активными модами",
    "Mod compatibility warning": "Состав модов изменился",
}
CLASSES.update({
    "campaign/save/LoadGameDialog$o": {
        **SAVE_CARD,
        "   <<< CURRENT SLOT": "   <<< ТЕКУЩАЯ ЯЧЕЙКА", "<<< CURRENT SLOT": "<<< ТЕКУЩАЯ ЯЧЕЙКА",
        "AUTO": "АВТО", "easy": "лёгкая", ", easy": ", лёгкая", "Survival mode": "Режим выживания",
        "minute": "мин", "minutes": "мин", "hour": "ч", "hours": "ч", "day": "дн", "days": "дн",
        " ago": " назад",
    },
    "campaign/save/LoadGameDialogOld$o": {
        **SAVE_CARD, "Level %d": "Уровень %d", "Save date: ": "Дата сохранения: ", "Difficulty: ": "Сложность: ",
    },
    "ui/newui/W$3": {"Right-click to assign another ability": "ПКМ — назначить другое действие"},
    **{name: {"Press %s for more info": "%s — подробнее", "Press %s to hide": "%s — свернуть"}
       for name in ("ui/impl/StandardTooltipV2", "ui/impl/CargoTooltipFactory$2", "ui/impl/CargoTooltipFactory$2$1")},
})

ABILITY_CLASSES = "api/impl/campaign/abilities/"
ABILITY_STATES = {" (off)": " (выкл.)", " (on)": " (вкл.)"}
API_CLASSES.update({
    ABILITY_CLASSES + "BaseDurationAbility": {
        "Disables the following abilities while active:": "На время действия блокирует:",
        "Expand tooltip to view conflicting abilities": "Разверните подсказку, чтобы увидеть несовместимые действия",
    },
    ABILITY_CLASSES + "BaseToggleAbility": {
        "Interrupts the following abilities when activated:": "При включении прерывает:",
        "Expand tooltip to view conflicting abilities": "Разверните подсказку, чтобы увидеть несовместимые действия",
    },
    ABILITY_CLASSES + "SustainedBurnAbility": {
        **ABILITY_STATES, "Sustained burn": "Постоянное ускорение", "Sustained Burn": "Постоянное ускорение",
        "Switch the drives of all ships in the fleet to a mode suited for long-distance travel. The fleet has to stop briefly to make the switch-over. ":
            "Переводит двигатели флота в режим дальнего хода. Для переключения флоту нужно ненадолго остановиться.",
        "Increases the maximum burn level by %s, at the expense of lower acceleration, especially in the direction of the fleet's movement. Also increases the range at which the fleet can be detected by %s.":
            "Повышает максимальную скорость хода на %s. Флот разгоняется медленнее, особенно по ходу движения, и заметен с расстояния на %s больше обычного.",
        "The burn level increase does not apply to flat burn bonuses, such as those from Nav Buoys or tugs.":
            "Фиксированные прибавки к скорости хода от навигационных буёв и буксиров не умножаются.",
        "Out of fuel.": "Закончилось топливо.",
    },
    ABILITY_CLASSES + "GoDarkAbility": {
        **ABILITY_STATES, "Going dark": "Переход на скрытный ход",
        "Turns off all non-essential systems, reducing the range at which the fleet can be detected by %s and forcing the fleet to %s*.":
            "Отключает вспомогательные системы. Дальность обнаружения флота снижается на %s, а флот вынужден %s*.",
        "move slowly": "идти малым ходом",
        "*A fleet is considered slow-moving at a burn level of half that of its slowest ship.":
            "*Скорость малого хода равна половине скорости самого медленного корабля флота.",
    },
    ABILITY_CLASSES + "GraviticScanAbility": {
        **ABILITY_STATES, "Neutrino detector activated": "Детектор нейтрино включён",
        "Gravimetric scan": "Гравиметрическое сканирование",
        "Reconfigures the fleet's drive field to act as a neutrino detector, allowing detection of human-made artifacts - and occasionally fleets - at extreme ranges. ":
            "Перенастраивает поле двигателей флота для обнаружения нейтрино. Позволяет засечь рукотворные объекты, а иногда и флоты, с огромного расстояния.",
        "Notoriously unreliable and almost guaranteed to produce numerous false readings.":
            "Обнаружение ненадёжно. Ложные сигналы будут появляться часто.",
        "Cannot activate while inside slipstream.": "Нельзя включить внутри гиперпотока.",
    },
    ABILITY_CLASSES + "ReversePolarityToggle": {
        **ABILITY_STATES, "Reverse Polarity": "Смена полярности",
        "Drive field polarity reversed": "Полярность поля двигателей изменена",
        "Reverse the polarity of the drive field, causing the fleet to travel against the current of slipstreams.":
            "Меняет полярность поля двигателей и позволяет идти против гиперпотока.",
    },
    ABILITY_CLASSES + "EmergencyBurnAbility": {
        "Emergency Burn": "Экстренное ускорение", "Emergency burn": "Экстренное ускорение",
        " suffers damage from Emergency Burn activation": " получает повреждения при экстренном ускорении",
        "Not enough fuel.": "Недостаточно топлива.",
        "Prevents combat readiness recovery while active.": "Пока режим действует, боеготовность не восстанавливается.",
        "Ships with insufficient combat readiness may suffer damage when the ability is activated.":
            "При включении режима корабли с низкой боеготовностью могут получить повреждения.",
    },
    ABILITY_CLASSES + "FractureJumpAbility": {
        "Transverse Jump": "Поперечный прыжок", "Transverse jump": "Поперечный прыжок",
        " suffers damage from Transverse Jump activation": " получает повреждения при поперечном прыжке",
        "Not enough fuel.": "Недостаточно топлива.",
        "Jumping into a star system is free.": "Прыжок в звёздную систему не расходует топливо.",
        "Must be near a nascent gravity well.": "Нужно подойти к зарождающемуся гравитационному колодцу.",
    },
    ABILITY_CLASSES + "InterdictionPulseAbility": {
        "Interdiction Pulse": "Импульсный подавитель", "Interdiction pulse": "Импульсный подавитель",
        "Interdict avoided!": "Подавления удалось избежать!",
        "Sustained Burn": "Постоянное ускорение", "Emergency Burn": "Экстренное ускорение",
        "The disruption interrupts any movement-related abilities (such as %s or %s) and prevents their use for some time afterwards. Also interrupts charging interdiction pulses.":
            "Прерывает действия, связанные с движением (например, «%s» и «%s»), и на время блокирует их. Также сбрасывает зарядку импульсного подавителя.",
    },
    ABILITY_CLASSES + "SensorBurstAbility": {
        "Active sensor burst": "Импульс сенсоров", "move slowly": "идти малым ходом",
        "Turn off engines to reduce interference and link all sensors in the fleet into a single network.":
            "Отключает двигатели, чтобы снизить помехи, и объединяет сенсоры флота в одну сеть.",
    },
    ABILITY_CLASSES + "RemoteSurveyAbility": {
        "Remote survey": "Дистанционное обследование",
        "Remote survey already performed in this star system.": "Дистанционное обследование этой системы уже проведено.",
        "No suitable planets in the star system.": "В системе нет подходящих планет.",
    },
    ABILITY_CLASSES + "TransponderAbility": {
        **ABILITY_STATES, "Transponder on": "Транспондер включён",
        "Your identity is revealed and linked to your recent hostile actions!":
            "Вас опознали и связали с недавними враждебными действиями!",
        "Transponders transmit identifying information to all fleets within range.":
            "Транспондер передаёт ваш опознавательный сигнал всем флотам в радиусе действия.",
        "When the transponder is on, your fleet can be detected at longer range and full information on its composition is available at maximum range.":
            "С включённым транспондером флот виден с большего расстояния, а состав флота известен наблюдателю сразу после обнаружения.",
        "Transponder shutdown initiated - use again to deactivate":
            "Транспондер готов к отключению. Нажмите снова, чтобы его отключить.",
        "Activating the transponder will reveal your identity - use again to confirm":
            "Включение транспондера раскроет вашу личность. Нажмите снова для подтверждения.",
        "Transponder primed - use again to activate":
            "Транспондер готов. Нажмите снова, чтобы его включить.",
    },
})


CLASSES.update({
    "campaign/command/F": {
        "Colonies": "Колонии", "Income": "Доходы", "Doctrine & blueprints": "Доктрина и чертежи",
        "Custom production": "Производство на заказ",
    },
    "ui/impl/classsuper$1": {"Doctrine & blueprints": "Доктрина и чертежи"},
    "campaign/command/OutpostListPanel": {
        "Name": "Название", "Conditions": "Условия", "Location": "Положение", "St.": "Стаб.",
        "Size": "Размер", "Net income": "Прибыль", "Items": "Предметы", "Admin": "Упр.",
        "Manage administrators": "Управление администраторами",
        "Colonies under personal control:": "Колонии под вашим управлением:",
        "Waystations under personal control:": "Ваши перевалочные базы:",
        "Administrators in use:": "Назначено администраторов:",
        "Total administrators:": "Всего администраторов:",
        "Colonies under AI core control:": "Колонии под управлением ИИ:",
        "Colonies under personal control": "Ваши колонии",
        "No colonies or in-use rented storage": "Нет колоний или арендованных складов",
        "Mismanagement penalty": "Штраф за перегрузку управления", "Management bonus": "Бонус управления",
        "Colony name.\n\nSorts colonies by date established.": "Название колонии.\n\nСортировка по дате основания.",
        "Colony's stability.": "Стабильность колонии.", "Colony size.": "Размер колонии.",
        "Net monthly income or expenses.": "Прибыль или убыток за месяц.",
        "Administrator in charge of the colony, if any.": "Администратор, назначенный управлять колонией.",
        "Planetary/local conditions. Does not include conditions added by human activity.\n\nSorts by number of conditions.":
            "Природные условия. Последствия деятельности человека здесь не учитываются.\n\nСортировка по числу условий.",
        "Location, relative to your fleet's current position. Mouse over for distance/travel time/fuel costs.\n\nSorts by distance to your current location.":
            "Положение относительно вашего флота. Наведите курсор, чтобы увидеть расстояние, время в пути и расход топлива.\n\nСортировка по расстоянию.",
        "AI cores and special items in use by any industries.\n\nSorts by total number of AI cores and items, regardless of type.":
            "Ядра ИИ и особые предметы на предприятиях.\n\nСортировка по их общему количеству.",
    },
    "campaign/command/AdminPickerDialog": {
        "Manage administrators": "Управление администраторами", "Select administrator for ": "Назначить администратора для ",
        "Administrators: ": "Администраторы: ", "Storage": "Склад", "No administrators employed": "Вы не наняли администраторов",
        "Finish": "Готово", "Can only move admins under your command": "Можно перевести только ваших администраторов",
    },
    "campaign/command/IntelIncomePanel": {
        "Item description": "Статья", "Income": "Доход", "Upkeep": "Расходы", "Net": "Итого",
        "Item description.": "Описание статьи.", "Monthly income, in credits. ": "Доход за месяц в кредитах. ",
        "Monthly upkeep, in credits. ": "Расходы за месяц в кредитах. ",
        "Income minus upkeep, in credits. ": "Разница между доходами и расходами в кредитах. ",
        "No data for last month": "За прошлый месяц данных нет", "Expand all": "Развернуть всё",
        "Expand top": "Развернуть разделы", "Collapse all": "Свернуть всё",
        "Net income for last month": "Прибыль за прошлый месяц", "Unpaid debt": "Непогашенный долг",
        "Fleet Location": "Положение флота",
    },
    "campaign/command/CustomProductionPanel": {
        "Ship hulls": "Корпуса кораблей", "Weapons": "Оружие", "Fighters": "Авиакрылья",
        "Show on map": "На карте", "Reset": "Сбросить", "Confirm": "Принять", "Cancel": "Отмена",
        "Clear orders": "Очистить заказы", "Production gathering point": "Пункт выдачи",
        "Custom order": "Новый заказ", "Production plan": "План производства",
        "Maximum order value": "Лимит заказа", "Current order value": "Текущая стоимость",
        "Production capacity per month": "Производительность за месяц", "Total order value": "Весь заказ",
        "Item": "Изделие", "Qty": "Кол-во", "Cost": "Цена", "Item description.": "Описание изделия.",
        "No production orders": "Заказов нет", "Item goes over maximum order value": "Превышен лимит заказа",
        "View blueprints": "Чертежи", "Yes": "Да", "No": "Нет",
    },
    "campaign/ui/o0OO": {
        "Colony Info": "Сведения о колонии", "Back to colony list": "К списку колоний",
        "Return to\nColony List": "К списку\nколоний", "Return to\nMap": "Вернуться\nк карте",
        "Show on map": "На карте", "Uninhabited": "Необитаемый мир", "No cost": "Бесплатно",
        "You receive": "Вы получаете", "You pay": "Вы платите", "No tariffs": "Без пошлин",
        "Tariffs (": "Пошлины (", "Financial transaction confirmed": "Операция подтверждена",
    },
    "campaign/ui/oOOO/o0OO": {"In-system": "В системе"},
    "coreui/oOOO/V": {"In-system": "В системе", "Distance": "Расстояние", "Fuel": "Топливо", "Days": "Дни"},
    "campaign/ui/K": {"Stability": "Стабильность"}, "campaign/ui/OOOo": {"Access": "Доступ"},
    "campaign/ui/d": {"Defenses": "Оборона"}, "campaign/ui/o00O": {"Fleets": "Флоты"},
    "campaign/ui/MarketConditionsWidget": {"Colony conditions": "Условия колонии", "Planetary conditions": "Условия планеты"},
    "campaign/ui/marketinfo/E": {"Credits/month": "Кредитов/мес.", "Hazard rating": "Опасность"},
    "campaign/ui/marketinfo/MarketInfoPanel": {"Commodities": "Товары", "Events": "События"},
    "campaign/ui/marketinfo/CommodityPanel": {"Commodities": "Товары"},
    "campaign/ui/marketinfo/ShippingPanel": {
        "Target stockpile level": "Целевой объём запасов", "Use stockpiles during shortages": "Брать со склада при нехватке",
    },
    "campaign/ui/marketinfo/o0o0": {
        "Administrator": "Администратор", "Stabilize": "Стабилизировать", "Abandon": "Оставить",
        "Never mind": "Отмена",
    },
    "campaign/ui/marketinfo/oOo" + "O" * 253: {
        "Free Port": "Вольный порт", "Hazard Pay": "Надбавки за риск", "Colony size": "Размер колонии", "Growth": "Рост",
    },
    "campaign/ui/marketinfo/IndustryListPanel": {"   Add industry or structure...": "Начать строительство", "Spent %s": "Потрачено %s"},
    "campaign/ui/marketinfo/IndustryListPanel$2": {"Credits available.": "Доступные средства."},
    "campaign/ui/marketinfo/IndustryListPanel$3": {
        "Maximum number of industries, based on the size of a colony and other factors.":
            "Предельное количество предприятий зависит от размера колонии и других факторов.",
        "Colony size": "Размер колонии", "Base industries": "Базовый лимит", "Industries on %s:": "Предприятия на %s:",
        " (upgrading to ": " (улучшение до ", " (queued)": " (в очереди)", "None": "Нет",
    },
    "campaign/ui/marketinfo/IndustryListPanel$4": {"Maximum number of industries reached.": "Достигнут предел предприятий."},
    "campaign/ui/marketinfo/IndustryPickerDialog": {
        "Dismiss": "Закрыть", "Build": "Построить", "Go back": "Назад", "Name": "Название", "Type": "Тип",
        "Build time": "Срок", "Cost": "Цена", "Base upkeep": "Баз. расходы", "Upkeep": "Расходы",
        "Name of the industry or structure.": "Название предприятия или сооружения.",
        "Whether it's an industry or a structure. The number of industries at a colony is limited, based on its size.":
            "Тип постройки. Размер колонии ограничивает число предприятий.",
        "Build time, in days. Until the industry or structure finishes construction, it will not provide any of its benefits, but any demand for commodities starts immediately.":
            "Срок строительства в днях. Постройка начинает потреблять товары сразу, а приносить пользу — после завершения работ.",
        "One-time cost to begin construction, in credits.": "Единовременная плата за начало строительства в кредитах.",
        "Base upkeep cost, in credits per month, without taking into account the planet's hazard rating.\n\nThe upkeep cost will go up as the market gets larger.":
            "Базовые месячные расходы без учёта опасности планеты.\n\nРасходы растут вместе с колонией.",
        "Actual upkeep cost, in credits per month, after taking into account the planet's hazard rating.\n\nThe upkeep cost will go up as the market gets larger.":
            "Фактические месячные расходы с учётом опасности планеты.\n\nРасходы растут вместе с колонией.",
        "No industries or structures available": "Нет доступных строек",
        "No industries or structures for this category": "В этой категории нет построек",
    },
    "campaign/ui/marketinfo/d": {"Other": "Прочее", "Structure": "Сооружение", "Industry": "Предприятие",
                                  "days": "дн.", "day": "дн.", "Variable": "Переменные"},
    "campaign/ui/marketinfo/e": {
        "Cancel": "Отмена", "Confirm": "Принять", "Colony size": "Размер колонии",
        "Credits available": "Доступные средства", "Growth incentives": "Стимулирование роста",
        "Cost modifiers:": "Поправки к цене:", "Spent %s": "Потрачено %s", "Recovered %s": "Возвращено %s",
    },
    "campaign/ui/marketinfo/H": {"Accessibility": "Доступность"},
    "ui/oO0o": {"Credits: ": "Кредиты: ", "Industries: ": "Предприятия: "},
    "ui/newui/Oo0o": {"Don't show this again": "Больше не показывать"},
})

# When the game's original type is English it still needs " World". Localized
# planet specs already contain their noun (e.g. «Засушливый мир»).
# Each tuple identifies a consecutive ldc[_w] and StringBuilder.append call.
WORLD_SUFFIXES = {
    "campaign/CampaignPlanet": [(491, 493, 2), (505, 493, 1)],
    "campaign/ui/intel/J": [(119, 121, 1), (128, 121, 1)],
    "campaign/ui/o0OO": [(364, 366, 1), (373, 366, 1)],
    "coreui/oOOO/ooOO": [(572, 269, 1)],
    "ui/impl/JumpPointTooltipFactory$1": [(347, 349, 2)],
    "ui/impl/StarSystemTooltipFactory$1": [(178, 180, 1)],
    "ui/impl/return$1": [(91, 67, 1)],
    "api/impl/campaign/CoreScript": [(638, 640, 1)],
    "api/util/Misc": [(2583, 404, 1)],
}
API_TARGETS = {"com/fs/starfarer/" + name + ".class" for name in WORLD_SUFFIXES if name.startswith("api/")}
API_TARGETS.add("com/fs/starfarer/" + SKILL_TIERS + ".class")
TARGETS.update("com/fs/starfarer/" + name + ".class" for name in WORLD_SUFFIXES if not name.startswith("api/"))


def strategic_hooks(name, body, pool_count, appended, method_ref, replace_site, utf8):
    def static(method, result, *arguments):
        return method_ref(appended, pool_count, "DisplayText", method, "(" + "".join(arguments) + ")" + result)

    def ldc(text):
        index = pool_count + len(appended)
        appended.extend([utf8(text), b"\x08" + pack(">H", index)])
        return b"\x13" + pack(">H", index + 1)

    def replace(before, code):
        original = bytes.fromhex(before)
        if len(code) > len(original):
            raise ValueError("Insufficient instruction space")
        return replace_site(body, name, b"", original, code.ljust(len(original), b"\0"), b"")

    string = "Ljava/lang/String;"
    if name == "com/fs/starfarer/" + SKILL_TIERS + ".class":
        builder = "Ljava/lang/StringBuilder;"
        key = bytes.fromhex("b2 0019 b6 001f")
        if body.count(key) != 2:
            raise ValueError("Unexpected skill-panel story point text")
        # The label and its highlight use the same dynamic value from the game.
        body = body.replace(key, bytes.fromhex("b2 0019") + static("appendStoryKind", builder, builder, string))
    suffixes = WORLD_SUFFIXES.get(name.removeprefix("com/fs/starfarer/").removesuffix(".class"))
    if suffixes:
        builder = "Ljava/lang/StringBuilder;"
        call = static("appendWorld", builder, builder, string)
        for index, append, expected in suffixes:
            get = b"\x12" + bytes([index]) if index < 256 else b"\x13" + pack(">H", index)
            original = get + b"\xb6" + pack(">H", append)
            if body.count(original) != expected:
                raise ValueError(f"Unexpected planet label formatter in {name}")
            body = body.replace(original, get + call)
    if name == "com/fs/starfarer/" + FACTION + ".class":
        # Only the preview's final concatenation changes. The form continues to save
        # the original English grammar tokens in Faction, just like an unmodified game.
        preview = static("factionExample", string, *(string,) * 5)
        body = replace("bb 011b 59 1907 b8011d b70121 1904 b60126 130124 b60126 2b b60126 "
                       "13031c b60126 b6012a 3a07",
                       bytes.fromhex("1904 1905 2b 2c 2d") + preview + bytes.fromhex("3a07"))
        # Russian organization names put the type first: «Гильдия Орион».
        generated = static("factionName", string, string, string)
        body = replace("bb011b 59 2d b8011d b70121 130124 b60126 1904 b60126 b6012a 4e",
                       bytes.fromhex("2d 1904") + generated + b"\x4e")
        body = replace("bb011b 59 1906 b8011d b70121 130124 b60126 2a b60114 b60126 b6012a 3a06",
                       bytes.fromhex("1906 2a b60114") + generated + bytes.fromhex("3a06"))
    elif name == "com/fs/starfarer/" + CHARACTER + ".class":
        body = replace("b201a5 b801a9 b801ad", ldc("Сюжетные") + bytes.fromhex("b801ad"))
        # The remaining eight reads qualify a singular "point" in a tooltip or highlight.
        original = bytes.fromhex("b201a5 b60174")
        if body.count(original) != 8:
            raise ValueError("Unexpected number of character story-point labels")
        body = body.replace(original, ldc("сюжетное") + bytes.fromhex("b60174"))
    elif name == "com/fs/starfarer/" + CALENDAR + ".class":
        month = static("hudMonth", string, "Lcom/fs/starfarer/api/campaign/CampaignClockAPI;")
        body = replace("2b b60071 2d 2c", b"\x2b" + month + b"\x2d\x2c")
        body = replace("2a b40036 b60071 b600ae", bytes.fromhex("2a b40036") + month + bytes.fromhex("b600ae"))
    return body
