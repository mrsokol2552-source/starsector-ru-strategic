"""Visible colony stat explanations and modifier labels in the Windows RC9 classes."""

FACTORY = "campaign/command/MarketTooltipFactory"
INDUSTRY = "api/impl/campaign/econ/impl/"
IMPORT_LIMITS = {
    "Accessibility: %s": "Доступность: %s",
    "Same-faction imports and exports limited to %s units": "Предел поставок внутри фракции: %s ед.",
    "Other imports and exports limited to %s units": "Предел поставок между фракциями: %s ед.",
    "Market share of exports multiplied by %s": "Множитель доли экспортного рынка: %s",
    "The same-faction export bonus does not increase market share or income from exports.":
        "Бонус к поставкам внутри фракции не увеличивает долю рынка и доход от экспорта.",
}

CLASSES = {
    "campaign/ui/o0OO": {"Trade": "Торговля"},
    "ui/impl/Objectsuper$1": {
        "Stability": "Стабильность",
        "The colony's stability is a measure of the strength of the local government and its ability to effectively muster and leverage the resources of the colony.":
            "Стабильность показывает, насколько прочно положение местной власти и насколько эффективно она распоряжается ресурсами колонии.",
        "A more stable colony produces larger fleets with well-maintained ships.":
            "Чем стабильнее колония, тем крупнее её флоты и лучше состояние их кораблей.",
        "A stable colony is also more resistant to raids and invasions, and has less black market activity.":
            "Стабильная колония лучше сопротивляется налётам и вторжениям, а её чёрный рынок менее активен.",
        "A colony that's unstable for too long runs the risk of becoming decivilized.":
            "Если нестабильность затянется, колония может одичать.",
        "Economic factors:": "Экономические факторы:", "Other factors:": "Прочие факторы:",
        "Stability: %s": "Стабильность: %s",
    },
    "ui/impl/Objectsuper$2": {
        "Fleet Size & Ship Quality": "Размер флотов и качество кораблей", "Fleet size: %s": "Размер флота: %s",
        "Ship quality: %s, an average of %s ": "Качество кораблей: %s. В среднем %s ",
        "d-mods": "Д-мод.", "d-mod": "Д-мод.", " per hull.": " на корпус.",
    },
    "ui/impl/Objectsuper$3": {
        "Ground Defenses": "Наземная оборона", "Ground defense strength: %s": "Сила наземной обороны: %s",
        "The strength of the ground defenses affects the effectiveness of raids and other ground operations against the colony. It also increases the amount of fuel required to bombard it.":
            "Наземная оборона снижает эффективность налётов и других наземных операций против колонии. Чем она сильнее, тем больше топлива потребуется для бомбардировки.",
    },
    FACTORY + "$1": {
        "in the ": "в системе ", "in hyperspace": "в гиперпространстве",
        "A size %s %s colony located ": "Колония размера %s, фракция %s. Расположена ",
        ". Its current stability is %s.": ". Текущая стабильность: %s.",
        "Income modifiers:": "Поправки к доходам:", "Upkeep modifiers:": "Поправки к расходам:",
        "Industries & structures": "Предприятия и сооружения",
    },
    FACTORY + "$2": {
        "Hazard Rating": "Опасность планеты", "The hazard rating at ": "Опасность планеты ",
        " is %s. ": ": %s. ", "The following contributing factors were identified:": "Известные факторы:",
        "The hazard rating results in a %s upkeep multiplier.": "Множитель расходов из-за опасности планеты: %s.",
        "The hazard rating results in a %s upkeep multiplier, and ": "Множитель расходов из-за опасности планеты: %s. Опасность ",
        " the population growth rate by ": " темп роста населения на ",
        "reduces": "снижает", "increases": "повышает", "points": "п.", "point": "п.",
        ". The growth penalty increases with colony size.": ". Чем крупнее колония, тем сильнее штраф к росту.",
    },
    FACTORY + "$3": {
        "Monthly Income & Upkeep": "Доходы и расходы за месяц",
        "The net monthly income for this colony is %s.": "Чистая прибыль колонии за месяц: %s.",
        "The net monthly upkeep for this colony is %s.": "Чистый убыток колонии за месяц: %s.",
        "Income multiplier: %s": "Множитель дохода: %s", "Income modifiers:": "Поправки к доходам:",
        "Upkeep multiplier: %s": "Множитель расходов: %s", "Upkeep modifiers:": "Поправки к расходам:",
        "Income & Upkeep": "Доходы и расходы", "Income": "Доходы", "Local income: %s": "Местные доходы: %s",
        "Exports: %s": "Экспорт: %s", "Upkeep": "Расходы", "Industry and structure upkeep: %s": "Содержание предприятий и сооружений: %s",
        "Shortage countering: %s": "Покрытие дефицита: %s", "Hazard pay: %s": "Надбавки за риск: %s",
    },
    FACTORY + "$5": {
        "Growth Rate": "Рост населения",
        "The population growth rate is the percentage, per month, that a colony will progress towards a size increase. If the rate is negative, progress will be lost, but colony size will not be reduced even if progress reaches zero. The primary driver of colony growth is immigration.":
            "Темп роста показывает, на сколько процентов за месяц колония приближается к следующему размеру. При отрицательном значении накопленный прогресс убывает. Даже если он упадёт до нуля, размер колонии сохранится. Основной источник прироста — переселенцы.",
        "This colony has reached its maximum size.": "Колония достигла предельного размера.",
        "Growth point total: %s": "Всего очков роста: %s",
        "For a size %s colony, this translates into a %s monthly growth rate.": "Для колонии размера %s это даёт прирост %s в месяц.",
        "Factors that can affect population growth:": "На рост населения влияют:",
        "The planet's hazard rating\n": "опасность планеты\n", "The colony's accessibility\n": "доступность колонии\n",
        '"Free Port" status\n': "статус вольного порта\n", "Hazard pay\n": "надбавки за риск\n",
        "Certain industries and structures\n": "некоторые предприятия и сооружения\n", "    ... and other considerations": "    ... и другие факторы",
    },
    FACTORY + "$6": {
        "Colony Size": "Размер колонии",
        "Colony size is an approximate measure of the population level. A colony one size larger has many times the population.":
            "Размер колонии приблизительно отражает численность её населения. С каждой ступенью число жителей возрастает в несколько раз.",
        "Post-Collapse, lacking easy access to both population and resources, the maximum size a colony can reach in a reasonable time is %s.":
            "После Коллапса переселенцев и ресурсов не хватает. За обозримое время колония может вырасти лишь до размера %s.",
        "Colony size determines the base income and upkeep from all industries and structures, and the base production level for industries like Farming and Mining.":
            "Размер колонии определяет базовые доходы и расходы всех построек, а также объём производства таких отраслей, как земледелие и добыча руды.",
        "It also affects the strength and number of patrols and military fleets launched by the colony.":
            "От размера колонии также зависят численность и сила её патрулей и военных флотов.",
        "Population breakdown (dev mode only):": "Состав населения (режим разработчика):",
    },
    FACTORY + "$7": {
        **IMPORT_LIMITS, "Accessibility": "Доступность", "Effects": "Влияние на торговлю",
        "A colony with high accessibility is able to import and export more goods, and can claim a greater market share for any commodities it produces and exports.":
            "Хорошая доступность позволяет ввозить и вывозить больше товаров. Экспортируя собственную продукцию, такая колония может занять большую долю рынка.",
    },
    FACTORY + "$8": {
        **IMPORT_LIMITS, "in the ": "в системе ", "in hyperspace": "в гиперпространстве",
        " is a size %s %s colony located ": " — колония размера %s, фракция %s. Расположена ",
        ". Its current stability is %s.": ". Текущая стабильность: %s.", "Income modifiers:": "Поправки к доходам:",
        " production & availability": ": производство и наличие", "Available: %s": "В наличии: %s",
        "No local demand.": "Местного спроса нет.", "Maximum demand: %s": "Максимальный спрос: %s",
        "Excess stockpiles: %s units.": "Избыточные запасы: %s ед.", "Local deficit: %s units.": "Местный дефицит: %s ед.",
        "Can be bought for %s and sold for %s per unit, assuming a batch of %s units traded.":
            "Цена покупки: %s, продажи: %s за единицу при сделке на %s ед.",
        "Colony accessibility": "Доступность колонии",
    },
    FACTORY: {"Commodity": "Товар", "Market share": "Доля рынка", "Income": "Доход", "No exports": "Нет экспорта"},
    "campaign/econ/reach/CommodityMarketData": {
        "Proximity to other colonies": "Близость других колоний", "Isolation from other colonies": "Удалённость от других колоний",
        "Hostilities with other factions": "Вражда с другими фракциями", "Part of core worlds": "Принадлежность к Центральным мирам",
        "Local production": "Местное производство", "Insufficient accessibility": "Недостаточная доступность",
    },
}

API_CLASSES = {
    "api/impl/campaign/econ/CommRelayCondition": {"Comm relay": "Ретранслятор связи", "Makeshift comm relay": "Временный ретранслятор связи"},
    INDUSTRY + "PopulationAndInfrastructure": {
        "Domestic goods demand met": "Спрос на потребительские товары удовлетворён",
        "Luxury goods demand met": "Спрос на предметы роскоши удовлетворён", "Base value": "Базовое значение",
        "No spaceport": "Космопорт отсутствует", "Colony size": "Размер колонии", "Stability": "Стабильность",
        " fleet doctrine": ": доктрина флота", "Base value for a size ": "Базовое значение для колонии размера ",
        " colony": "", "Colony hazard rating": "Опасность планеты", "demand met": "— спрос удовлетворён",
        "Stability bonus: %s": "Бонус к стабильности: %s", "Stability penalty: %s": "Штраф к стабильности: %s",
        "Maximum number of industries exceeded": "Превышен лимит предприятий", "Hazard rating": "Опасность планеты",
        "Demand supplied in-faction (": "Поставки внутри фракции (", "All demand supplied in-faction": "Все поставки обеспечены фракцией",
        "All demand supplied out-of-faction; no upkeep reduction": "Все поставки из других фракций, скидки на содержание нет",
        "Mismanagement penalty": "Штраф за перегрузку управления", "Management bonus": "Бонус управления",
        "No active comm relay in-system": "В системе нет действующего ретранслятора",
        "Stability increased by %s.": "Стабильность повышена на %s.", "Increases stability by %s.": "Повышает стабильность на %s.",
    },
    INDUSTRY + "BaseIndustry": {
        "Base value": "Базовое значение", "Base value for colony size": "Базовое значение для размера колонии",
        "Various shortages": "Дефицит нескольких товаров", "Market income multiplier": "Множитель доходов колонии",
        "Market upkeep multiplier": "Множитель расходов колонии", "Administrator": "Администратор",
        "Stability bonus: %s": "Бонус к стабильности: %s", "Stability penalty: %s": "Штраф к стабильности: %s",
        "Ground defense strength: %s": "Сила наземной обороны: %s",
    },
    INDUSTRY + "HeavyIndustry": {
        "Orbital works": "Орбитальные верфи", " - low stability": " — низкая стабильность", "Ship quality: %s": "Качество кораблей: %s",
        "*Quality bonus only applies for the largest ship producer in the faction.":
            "*Бонус к качеству действует только у крупнейшего производителя кораблей во фракции.",
    },
    INDUSTRY + "GroundDefenses": {
        "Increases ground defenses by %s.": "Укрепляет наземную оборону на %s.",
        "Ground defenses increased by %s.": "Наземная оборона усилена на %s.",
    },
    INDUSTRY + "Spaceport": {
        "Accessibility bonus: %s": "Бонус к доступности: %s", "Accessibility penalty: %s": "Штраф к доступности: %s",
        "Population growth: %s": "Рост населения: %s", "Hyperspace topography": "Топография гиперпространства",
        "Accessibility increased by %s.": "Доступность повышена на %s.", "Increases accessibility by %s.": "Повышает доступность на %s.",
    },
    INDUSTRY + "MilitaryBase": {"Requires a functional spaceport": "Требуется действующий космопорт", "Increases fleet size by %s.": "Увеличивает размер флота на %s."},
    INDUSTRY + "OrbitalStation": {
        "Requires a functional spaceport": "Требуется действующий космопорт",
        "Stability increased by %s.": "Стабильность повышена на %s.", "Increases stability by %s.": "Повышает стабильность на %s.",
    },
}
