"""Displayed RC9 names of factions, people, fleets and map objects."""

from spec_text import localized

FACTIONS = {
    "AI Remnants": "Остатки флота ИИ", "Remnants": "Остатки", "remnant": "Остатки", "Remnant": "Остатки",
    "Church of Galactic Redemption": "Церковь Галактического Искупления", "Luddic Church": "Церковь Лудда",
    "Derelict": "Заброшенный флот", "derelict": "Заброшенный флот", "Domain Exploration Derelict": "Заброшенный исследовательский флот Домена",
    "Hegemony": "Гегемония", "Knights of Ludd": "Рыцари Лудда", "Lion's Guard": "Львиная гвардия",
    "Luddic Path": "Путь Лудда", "Neutral": "Нейтральные", "Omega": "Омега", "Persean League": "Персеанская лига",
    "Shrouded Dweller": "Обитатель Завесы", "Sindrian Diktat": "Синдрийский диктат",
    "Sindrian Reformer": "Синдрийский реформатор", "Sindrian Reformers": "Синдрийские реформаторы",
    "Reformed Sindrian Diktat": "Обновлённый Синдрийский диктат", "Threat": "Угроза", "Tri-Tachyon": "Три-Тахион",
    "Tri-Tachyon Corporation": "Корпорация «Три-Тахион»", "Your": "Ваш", "independent": "Независимые",
    "independents": "Независимые", "mercenary": "Наёмники", "mercenaries": "Наёмники", "pirate": "Пиратский",
    "pirates": "Пираты", "refugee": "Беженец", "refugees": "Беженцы", "scavengers": "Сборщики обломков",
    "sleeper": "Спящие",
}

FLEETS = {
    "Academy Shuttle Service": "Шаттл Академии", "Armada": "Армада", "Attack Fleet": "Ударный флот",
    "Battlestation": "Боевая станция", "Blessed Arbiter": "Благословенный арбитр", "Blessed Mission": "Благословенная миссия",
    "Bounty Hunter": "Охотник за головами", "Capital Assurance Fleet": "Флот защиты капитала",
    "Commerce Raiders": "Рейдеры на торговых путях", "Corporate Trader": "Корпоративный торговец", "Corsair": "Корсар",
    "Crusade": "Крестовый поход", "Detachment": "Отряд", "Distribution Convoy": "Распределительный конвой",
    "Enforcer": "Отряд принуждения", "Expedited Trader": "Торговый экспресс", "Faithful Convoy": "Конвой верующих",
    "Faithful Trader": "Благочестивый торговец", "Fast Picket": "Быстроходный дозор", "First Strike": "Первый удар",
    "Fragment": "Фрагмент", "Grand Armada": "Великая армада", "Greater Manifestation": "Высшее воплощение",
    "Hallowed Arbiter": "Священный арбитр", "Holy Armada": "Священная армада", "Inspection Fleet": "Инспекционный флот",
    "Internal Security Fleet": "Флот внутренней безопасности", "Investigators": "Следственная группа",
    "Lesser Manifestation": "Малое воплощение", "Liner Convoy": "Конвой лайнеров",
    "Lion's Guard Detachment": "Отряд Львиной гвардии", "Lion's Guard Patrol": "Патруль Львиной гвардии",
    "Lion's Guard Recon": "Разведка Львиной гвардии", "Luddic Pilgrims": "Паломники Лудда",
    "Major Incursion": "Крупное вторжение", "Manifestation": "Воплощение", "Mercantile Convoy": "Торговый караван",
    "Mercenary Company": "Наёмная компания", "Mercenary Fleet": "Наёмный флот", "Mercenary Flotilla": "Флотилия наёмников",
    "Mercenary Patrol": "Патруль наёмников", "Mercenary Scout": "Разведчик наёмников", "Mercenary Squadron": "Эскадра наёмников",
    "Minor Apparition": "Малое явление", "Nexus": "Узел", "Ordo": "Ордо", "Passenger Convoy": "Пассажирский конвой",
    "Patrol": "Патруль", "Pilgrimage": "Паломничество", "Privateer": "Капер", "Prospector": "Старатель",
    "QA Inspector": "Инспектор качества", "Raider": "Рейдер", "Raiders": "Рейдеры", "Relief Convoy": "Конвой помощи",
    "Retrieval Contractor": "Подрядчик по возврату имущества", "Revenge Fleet": "Флот возмездия",
    "Righteous Flotilla": "Флотилия праведников", "Sacred Protectors": "Священные защитники",
    "Salvage Fleet": "Флот утилизаторов", "Scavenger": "Сборщик обломков", "Scout": "Разведчик",
    "Second Strike": "Второй удар", "Security Contractor": "Охранный подрядчик", "Security Flotilla": "Охранная флотилия",
    "Security Patrol": "Охранный патруль", "Smuggler": "Контрабандист", "Special Affairs Fleet": "Флот особого назначения",
    "Stable Incursion": "Устойчивое вторжение", "Sub-Ordo": "Субордо", "Supply Fleet": "Флот снабжения",
    "Task Force": "Оперативная группа", "Third Strike": "Третий удар", "Trade Convoy": "Торговый конвой",
    "Trader": "Торговец", "Transcendent Manifestation": "Запредельное воплощение",
    "TriWay Spaceline Flight": "Рейс космолинии TriWay", "Watchers": "Наблюдатели", "Fleet": "Флот",
}

RANKS = {
    "Academician": "Академик", "Activist": "Активист", "Administrator": "Администратор", "Admiral": "Адмирал",
    "Agent": "Агент", "Alpha Core": "Альфа-ядро", "Archcurate": "Архикурат", "Aristocrat": "Аристократ",
    "Arms Dealer": "Торговец оружием", "Artificial Intelligence": "Искусственный интеллект",
    "Assistant Academician": "Помощник академика", "Associate Academician": "Младший академик",
    "Base Commander": "Комендант базы", "Beta Core": "Бета-ядро", "Boss": "Главарь", "Brother": "Брат",
    "Captain": "Капитан", "Chief": "Старшина", "Chief High Inspector": "Главный инспектор",
    "Chief Investigator": "Главный следователь", "Citizen": "Гражданин", "Clone": "Клон", "Colonel": "Полковник",
    "Commander": "Командир", "Commodities Agent": "Товарный брокер", "Commune Leader": "Глава общины",
    "Crew Boss": "Бригадир", "Criminal": "Преступник", "Curate": "Курат", "Curate Sacraria": "Курат Сакрарии",
    "Deputy Star Marshal": "Заместитель звёздного маршала", "Director of Intelligence": "Начальник разведки",
    "Director of Special Forces": "Начальник сил особого назначения", "Doctor": "Врач", "Elder": "Старейшина",
    "Ensign": "Энсин", "Entrepreneur": "Предприниматель", "Excubitor Orbis": "Эксубитор Орбиса",
    "Executive": "Управляющий", "Exile": "Изгнанник", "Father": "Отец", "Fence": "Скупщик краденого",
    "Fleet Commander": "Командующий флотом", "Freedom Fighter": "Борец за свободу",
    "Freelance Administrator": "Вольный администратор", "Fugitive": "Беглец", "Gamma Core": "Гамма-ядро",
    "Gangster": "Бандит", "General": "Генерал", "Guard High Deputy Executor": "Старший заместитель экзекутора гвардии",
    "Guildmaster": "Глава гильдии", "Hacker": "Хакер", "Heretic": "Еретик", "Hermit": "Отшельник",
    "High Commander": "Верховный командующий", "House Matriarch": "Матриарх дома", "House Parriarch": "Глава дома",
    "House Patriarch": "Патриарх дома", "Initiate": "Посвящённый", "Investor": "Инвестор", "Knight-Captain": "Рыцарь-капитан",
    "Lieutenant": "Лейтенант", "Major": "Майор", "Medical Supplier": "Поставщик медикаментов",
    "Mercenary Officer": "Офицер наёмников", "Merchant": "Купец", "Military Governor": "Военный губернатор",
    "Mother": "Мать", "Nanoforge Engineer": "Инженер нанокузницы", "Novice": "Послушник", "Officer": "Офицер",
    "Officer (available for hire)": "Офицер (доступен для найма)", "Outpost Commander": "Комендант аванпоста",
    "Patrol Commander": "Командир патруля", "Pensioner": "Пенсионер", "Personnel Officer": "Кадровый офицер",
    "Pilgrim": "Паломник", "Pilot": "Пилот", "Portmaster": "Начальник порта", "Private": "Рядовой",
    "Provost": "Проректор", "Quartermaster": "Интендант", "Scientist": "Учёный", "Security Chief": "Начальник охраны",
    "Senior Executive": "Старший управляющий", "Sergeant": "Сержант", "Shady Character": "Подозрительная личность",
    "Sister": "Сестра", "Small-time Criminal": "Мелкий преступник", "Smuggler": "Контрабандист",
    "Space Marshal": "Маршал флота", "Spacer": "Космолётчик", "Special Agent": "Спецагент",
    "Station Commander": "Комендант станции", "Subcurate": "Младший курат", "Supply Manager": "Начальник снабжения",
    "Synod Subcurate": "Младший курат Синода", "Terrorist": "Террорист", "Trader": "Торговец",
    "Underworld Boss": "Криминальный авторитет", "Unknown": "Неизвестно", "Warlord": "Военачальник",
    "Archon": "Архонт", "Base Director": "Директор базы", "Bishop-Governor": "Епископ-губернатор",
    "Blessed Walker": "Благословенный странник", "CEO": "Генеральный директор", "Controller-General": "Генеральный контролёр",
    "Curate-Commander": "Курат-командир", "Deacon-Captain": "Диакон-капитан", "Demi-Navarch": "Деми-наварх",
    "Director of Special Acquisitions": "Директор по особым закупкам", "Fleet Director": "Директор флота",
    "Fleet Master": "Повелитель флота", "Gens Matriarch": "Матриарх рода", "Gens Parriarch": "Глава рода",
    "Gens Patriarch": "Патриарх рода", "Hammer": "Молот", "High Hegemon": "Верховный гегемон",
    "Knight-Commander": "Рыцарь-командор", "Leader of Executive Guard": "Командир гвардии экзекутора",
    "Navarch": "Наварх", "Operation Manager": "Руководитель операций", "Patrol Director": "Директор патруля",
    "Portboss": "Хозяин порта", "Portwatcher": "Смотритель порта", "Prime Demarchon": "Первый демархон",
    "Prime Navarch": "Первый наварх", "Purser": "Казначей", "Senior Operation Manager": "Старший руководитель операций",
    "Shepherd-metropolitan": "Пастырь-митрополит", "Shepherd-militant": "Пастырь-воитель",
    "Station King": "Король станции", "Sub-presbyter Orbis": "Младший пресвитер Орбиса", "Supplicant": "Проситель",
    "Supreme Executor": "Верховный экзекутор", "Warboss": "Военный вожак",
}

PLANETS = {
    "Arid": "Засушливый мир", "Barren": "Безжизненный мир", "Barren-Bombarded": "Выжженный бомбардировками мир",
    "Barren-Desert": "Безжизненная пустыня", "Black Hole": "Чёрная дыра", "Blue Giant": "Голубой гигант",
    "Blue Supergiant": "Голубой сверхгигант", "Brown Dwarf": "Коричневый карлик", "Cryovolcanic": "Криовулканический мир",
    "Desert": "Пустынный мир", "Frozen": "Ледяной мир", "Gas Giant": "Газовый гигант", "Ice Giant": "Ледяной гигант",
    "Irradiated": "Радиоактивный мир", "Jungle": "Мир джунглей", "Nebula": "Туманность",
    "Nebula (Old)": "Старая туманность", "Nebula (Young)": "Молодая туманность", "Neutron Star": "Нейтронная звезда",
    "Orange Giant": "Оранжевый гигант", "Orange Star": "Оранжевая звезда", "Red Dwarf": "Красный карлик",
    "Red Giant": "Красный гигант", "Red Supergiant": "Красный сверхгигант", "Rocky Ice": "Каменисто-ледяной мир",
    "Rocky Metallic": "Каменисто-металлический мир", "Rocky Unstable": "Нестабильный каменистый мир",
    "Terran": "Землеподобный мир", "Terran Eccentric": "Землеподобный мир с вытянутой орбитой",
    "Toxic": "Токсичный мир", "Tundra": "Мир тундры", "Volcanic": "Вулканический мир", "Water": "Мир-океан",
    "White Dwarf": "Белый карлик", "Yellow Star": "Жёлтая звезда",
}
OBJECTS = {
    "Domain-era Gate Hauler": "транспорт врат эпохи Домена", "Domain-era cryosleeper": "корабль криосна эпохи Домена",
    "Domain-era mothership": "корабль-носитель эпохи Домена", "Domain-era probe": "зонд эпохи Домена",
    "Domain-era survey ship": "исследовательский корабль эпохи Домена", "asteroid base": "база на астероиде",
    "cache": "тайник", "cargo pod": "грузовая капсула", "cargo pods": "грузовые капсулы", "comm relay": "ретранслятор связи",
    "coronal hypershunt": "корональный гипершунт", "debris field": "поле обломков", "derelict ship": "брошенный корабль",
    "derelict structure": "заброшенный объект", "equipment cache": "тайник оборудования", "hidden cache": "скрытый тайник",
    "inactive gate": "неактивные врата", "mining station": "добывающая станция", "minor equipment cache": "малый тайник оборудования",
    "minor supply cache": "малый тайник припасов", "minor weapons cache": "малый оружейный тайник", "nav buoy": "навигационный буй",
    "orbital habitat": "орбитальное поселение", "probe": "зонд", "research station": "исследовательская станция",
    "sensor array": "сенсорная станция", "sensor ghost": "фантом на сенсорах", "shielded cache": "экранированный тайник",
    "stable location": "стабильная точка", "supply cache": "тайник припасов", "target location": "точка назначения",
    "technology cache": "тайник технологий", "weapons cache": "оружейный тайник",
}
CONFIG = {
    "planets.json": PLANETS, "custom_entities.json": OBJECTS,
    "battle_objectives.json": {"Nav Buoy": "Навигационный буй", "Comm Relay": "Ретранслятор связи", "Sensor Jammer": "Пост помех"},
    "contact_tag_data.json": {"Military": "Военные", "Pather": "Путь Лудда", "Science": "Наука", "Trade": "Торговля", "Underworld": "Криминал"},
    "tag_data.json": {"Accepted": "Принятые", "Colony threats": "Угрозы колониям", "Exploration": "Исследования",
                      "Fleet log": "Бортжурнал", "Important": "Важное", "Luddic shrines": "Святыни Лудда",
                      "Major events": "Крупные события", "New": "Новое", "Story": "Сюжет"},
}


def select(file, leaf):
    keys, text = leaf.keys, leaf.text
    if not text:
        return None
    if file.name in CONFIG and keys[-1] in ("name", "nameInText", "nameWithArticle", "displayName"):
        return CONFIG[file.name][text]
    if file.name == "default_fleet_type_names.json" or file.suffix == ".faction" and keys[0] == "fleetTypeNames":
        return FLEETS[text]
    if file.name == "default_ranks.json" or file.suffix == ".faction" and keys[0] == "ranks":
        if keys[-1] in ("name", "nameMale", "nameFemale"):
            return RANKS[text]
    if file.suffix == ".faction":
        if len(keys) == 1 and keys[0] in ("displayName", "displayNameWithArticle", "displayNameLong",
                                          "displayNameLongWithArticle", "entityNamePrefix"):
            return FACTIONS[text.removeprefix("the ")]
        if keys[0] == "fleetCompositions" and keys[-1] == "displayName":
            return FLEETS[text]
    return None


def render_sector(core):
    faction_dir = core / "data/world/factions"
    files = [*sorted(faction_dir.glob("*.faction")), faction_dir / "default_ranks.json",
             faction_dir / "default_fleet_type_names.json", *(core / "data/config" / name for name in CONFIG)]
    changes = {}
    for file in files:
        data, count = localized(file.read_bytes(), lambda leaf: select(file, leaf))
        if count:
            changes[file.relative_to(core).as_posix()] = data
    return changes
