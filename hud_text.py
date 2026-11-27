"""Combat HUD, fleet status, pause menu and after-action reports."""

CLASSES = {
    "campaign/CampaignState": {"Game paused": "Пауза", "Game resumed": "Время идёт"},
    "coreui/voidnew": {"Game paused": "Пауза", "Game resumed": "Время идёт"},
    "campaign/ui/whilesuper": {"cycle": "цикл"},
    "campaign/comms/OOoO": {"Planets": "Планеты", "Factions": "Фракции", "Intel": "Сводки"},
    "campaign/comms/v2/super": {"New!": "Новое!"},
    "campaign/ui/intel/SelectedFactionInfo": {
        "Select a faction to view detailed information": "Выберите фракцию, чтобы открыть её досье",
        "Attitude: ": "Отношение: ", "Known allies": "Известные союзники",
        "Known enemies": "Известные противники", "No known allies": "Известных союзников нет",
        "No known enemies": "Известных противников нет",
    },
    "campaign/ui/intel/String": {
        "Illegal commodities": "Запрещённые товары", "Illegal commodities: none": "Запрещённых товаров нет",
    },
    "coreui/oOOO/R": {"Starscape": "Карта звёзд", "Fuel range": "Запас хода",
                      "Show fuel range": "Показать запас хода"},
    "E/new/B": {"NO ACTIVE SYSTEM": "НЕТ АКТИВНОЙ СИСТЕМЫ", "READY": "ГОТОВО", "ACTIVE": "АКТИВНО"},
    "E/new/E": {"replacement rate: ": "Пополнение: ", "      orders: regroup": "      Приказ: сбор",
                "      orders: engage": "      Приказ: атака"},
    "E/new/F": {"speed": "Скорость"},
    "E/new/O0OO": {
        "flux": "Нагрузка", "hull": "Корпус", "HOLDING FIRE": "ОГОНЬ ПРЕКРАЩЁН", "STRAFE LOCK": "БОКОВАЯ ТЯГА",
        "Press %s to retreat": "Нажмите %s для отхода", "Shuttle ready for command transfer": "Командный челнок готов к вылету",
        "\nPress %s to open map and select new flagship": "\nНажмите %s и выберите новый флагман на карте",
        "Press %s to transfer command to selected ship": "Нажмите %s, чтобы перенести флаг на выбранный корабль",
        "No ships currently deployed": "В бою пока нет кораблей", "\nPress %s to select which ships to deploy":
            "\nНажмите %s, чтобы выбрать корабли для боя", "Flagship not currently deployed": "Флагман в резерве",
        "\n--- Or ---": "\n--- Или ---",
    },
    "E/new/ooOO": {
        "Zero Flux Engine Boost": "Форсаж без нагрузки", "+0 top speed": "+0 к предельной скорости",
        " top speed": " к пределу скорости", "Engine Damage": "Двигатели повреждены",
        "% engine capability": "% тяги двигателей", "Venting Flux": "Сброс нагрузки", " seconds remaining": " с до конца",
        "Overloaded": "Перегрузка", "minor": "Мало", "no": "Нет", " enemy presence": " сил противника рядом",
        "peak performance steady": "Боевая форма стабильна", "Inside Nebula": "В туманности", "top speed at ": "Предел скорости: ",
    },
    "renderers/A/B": {"flux": "Нагрузка", "hull": "Корпус"},
    "renderers/A/I": {
        "hull": "Корпус", "flux": "Нагрузка", "TARGET: NONE": "ЦЕЛИ НЕТ", " Wing": " (звено)", "TARGET: %s": "ЦЕЛЬ: %s",
        "RANGE": "ДАЛЬНОСТЬ", "SPEED": "СКОРОСТЬ", "----m": "---- м", "----m/s": "---- м/с",
        "%4d su": "%4d ед.", "%4d su/s": "%4d ед./с", " variant": " (вариант)", "FRIENDLY": "СВОЙ",
        "ALLIED": "СОЮЗНИК", "NEUTRAL": "НЕЙТРАЛ", "NEUTRALIZED": "ОБЕЗВРЕЖЕН", "HOSTILE": "ПРОТИВНИК",
        "DISABLED": "ПОДБИТ", "cr: ": "БГ: ", "  fighters: ": "  истребителей: ",
    },
    "renderers/A/OOoO": {"WEAPON GROUPS": "ГРУППЫ ОРУДИЙ"},
    "renderers/A/Object$o": {"dmg: ": "урон: ", "dmg: ---": "урон: ---"},
    "renderers/A/Object": {"ALTERNATING": "ПО ОЧЕРЕДИ", "AUTOFIRE:": "АВТООГОНЬ:"},
    "renderers/A/oOoO": {"IN RANGE": "В РАДИУСЕ"},
    "combat/ooOO/null": {"flux": "Нагрузка", "hull": "Корпус", "cr": "БГ"},
    "combat/ooOO/null$o": {"flux": "Нагрузка", "hull": "Корпус"},
    "ui/OoOO/OoOO": {"DEPLOY": "В БОЙ", "Deploy\n  x": "В бой\n  x",
                     " DEPLOY\nLEFT": " В БОЙ\nСЛЕВА", "DEPLOY\n  RIGHT": "В БОЙ\n  СПРАВА"},
    "combat/ooOO/oooo": {"Assignments": "Задачи", "Direct Orders": "Прямые приказы", "Other": "Прочее",
                        "No valid task target for ": "Нет подходящей цели для задачи "},
    "combat/CombatFleetManager": {
        "Incoming vessels: ": "Вступают в бой: ", "Retreated": "Отступил", "Captured": "Захвачен",
        "In Reserve": "В резерве", "Destroyed": "Уничтожен", "Disabled": "Подбит", "Deployed": "В бою",
    },
    "combat/E": {
        "End Battle": "Завершить бой", "Finish the battle as a victory? (dev-mode-only)": "Засчитать победу? (режим разработчика)",
        "Exit the simulation?": "Завершить симуляцию?", "End Simulation": "Завершить симуляцию",
        "Exit the game?\n\nYour current progress will not be saved.": "Выйти из игры?\n\nТекущий прогресс будет потерян.",
        "Exit Game": "Выйти из игры", "Go back to the main menu?\n\nYour current progress will not be saved.":
            "Вернуться в главное меню?\n\nТекущий прогресс будет потерян.", "Exit Campaign": "Выйти из кампании",
        "The enemy is defeated.\n\nLeaving now will allow any remaining ships to retreat unhindered. Proceed?":
            "Противник разбит.\n\nЕсли завершить бой сейчас, уцелевшие корабли смогут беспрепятственно отступить. Закончить бой?",
        "Claim Victory": "Завершить бой", "Surrender and and go back to main menu?": "Сдаться и вернуться в меню?",
        "End Mission": "Завершить миссию", "Settings": "Настройки", "Dismiss": "Продолжить", "Ok": "Да", "Cancel": "Отмена",
    },
    "combat/B/oOOO": {"Continue": "Продолжить", "Tutorial ": "Урок ", "Total Victory!": "Полная победа!",
                      "Your forces rout the enemy.  Score: 76%": "Силы противника разбиты. Результат: 76%"},
    "combat/B/D": {
        "Inconclusive": "Исход не решён", "Your forces quit the battlespace before the engagement is over.":
            "Ваш флот покинул поле боя до конца сражения.", "Total Victory!": "Полная победа!",
        "Your forces rout the enemy.": "Противник обращён в бегство.", "Your forces make a clean getaway.":
            "Весь ваш флот ушёл от погони.", "Major Victory!": "Крупная победа!", "Your forces soundly defeat the enemy.":
            "Ваш флот одержал убедительную победу.", "Most of your fleet is able to get to safety.":
            "Большей части флота удалось уйти в безопасное место.", "Significant Victory!": "Весомая победа!",
        "Your forces defeat the enemy.": "Ваш флот одолел противника.", "A good number of your ships manage to escape.":
            "Многим вашим кораблям удалось уйти.", "Pyrrhic Victory": "Пиррова победа", "Your forces win... but at what cost?":
            "Ваш флот победил... но какой ценой?", "Some of your forces escape, but at great cost.":
            "Часть вашего флота ушла ценой тяжёлых потерь.", "Costly Victory": "Дорогая победа",
        "Your forces are battered, but victorious.": "Ваш флот сильно потрёпан, но победа за вами.",
        "Many of your ships are captured, but a few do escape.": "Многие ваши корабли захвачены. Лишь немногим удалось уйти.",
        "Minor Victory": "Тактическая победа", "Your forces achieve a minor tactical victory.": "Ваш флот добился небольшого тактического успеха.",
        "Many of your ships are captured, but a fair number escape.": "Многие корабли захвачены, но немалой части флота удалось уйти.",
        "  Score: %d%%": "  Результат: %d%%", "Crushing Failure!": "Полный провал!",
        "The enemy forces make a clean getaway,": "Весь вражеский флот ушёл от погони.", "Crushing Defeat!": "Разгром!",
        "Your forces are crushed.": "Ваш флот разгромлен.", "Major Failure!": "Крупная неудача!",
        "Most of the enemy forces escape.": "Большая часть флота противника ушла.", "Major Defeat!": "Тяжёлое поражение!",
        "Your forces are soundly defeated.": "Ваш флот потерпел тяжёлое поражение.", "Significant Failure!": "Серьёзная неудача!",
        "A large portion of the enemy forces escapes.": "Значительной части вражеского флота удалось уйти.",
        "Significant Defeat!": "Серьёзное поражение!", "Your forces are defeated.": "Ваш флот потерпел поражение.",
        "Significant Setback": "Серьёзная потеря", "A good number of enemy ships escape, but their fleet is hardly unscathed.":
            "Многие корабли противника ушли, но его флот понёс заметные потери.", "Bitterly Contested Defeat": "Упорное сопротивление",
        "Your forces are defeated, but the enemy can hardly call the result a victory.":
            "Ваш флот проиграл, но и противнику этот исход трудно назвать победой.", "Minor Setback": "Небольшая неудача",
        "Hard-fought Defeat": "Поражение в упорном бою", "Your forces are defeated in a evenly fought battle.":
            "Ваш флот проиграл равный бой.", "Minor Engagement": "Стычка", "Minor Defeat": "Тактическое поражение",
        "Your forces suffer a minor tactical defeat.": "Ваш флот потерпел небольшое тактическое поражение.",
    },
}

API = {
    "api/campaign/RepLevel": {
        "Vengeful": "Непримиримое", "Hostile": "Враждебное", "Inhospitable": "Неприязненное",
        "Suspicious": "Подозрительное", "Neutral": "Нейтральное", "Favorable": "Благосклонное",
        "Welcoming": "Радушное", "Friendly": "Дружественное", "Cooperative": "Союзническое",
    },
    "api/impl/campaign/intel/PersonBountyIntel": {
        "Faction: ": "Фракция: ", "remaining": "до окончания", "days": "дн.", "day": "дн.",
        "%s reward, %s ": "Награда %s, срок %s ", " remaining": " до окончания",
        "Personal Bounty": "Охота за головой", "Personal Bounty - ": "Разыскивается: ",
        "Bounty Completed - ": "Заказ выполнен: ", "Bounty Ended - ": "Заказ закрыт: ",
        " posted a bounty for bringing ": " объявляет награду за поимку цели: ",
        "a notorious pirate": "опасный пират", "located in": "находится в районе",
        "hiding out near": "скрывается неподалёку от", "hiding out in": "скрывается в районе",
        "She is": "Она", "He is": "Он", " rumored to be ": ", по слухам, ",
        ", to justice.": ".",
    },
    "api/impl/campaign/intel/AnalyzeEntityMissionIntel": {
        "Faction: ": "Фракция: ", "Analyze ": "Обследовать: ", "to complete": "до окончания",
    },
    "api/impl/campaign/intel/SurveyPlanetMissionIntel": {
        "Faction: ": "Фракция: ", "Survey ": "Изучить: ", "to complete": "до окончания",
    },
    "api/impl/campaign/intel/SystemBountyIntel": {
        "Faction: ": "Фракция: ", "remaining": "до окончания", "System Bounty": "Награды в системе",
        "System Bounty - ": "Награды в системе: ", "Bounty Ended - ": "Заказ закрыт: ",
    },
    "api/impl/campaign/intel/BaseIntelPlugin": {
        "days": "дн.", "day": "дн.", "Delete log entry": "Удалить запись",
        "Log entry added ": "Запись добавлена ", " ago.": " назад.",
    },
    "api/impl/campaign/intel/ProcurementMissionIntel": {"Faction: ": "Фракция: ", "to complete": "до окончания"},
    "api/impl/campaign/intel/bar/events/DeliveryMissionIntel": {"Faction: ": "Фракция: ", "to complete": "до окончания"},
    "api/impl/combat/CRPluginImpl": {
        "crew skill bonus": "Подготовка экипажа", "Basic maintenance": "Базовое обслуживание", "crew understrength": "Нехватка экипажа",
        "Crew understrength": "Нехватка экипажа", "Combat Readiness ": "Боеготовность ", "Shields offline": "Щиты отключены",
        "Fighter bays offline": "Ангары отключены", " offline": " отключено", "malfunction risk: ": "Риск отказа: ",
        "missiles not fully loaded": "Неполный запас ракет", "degraded performance": "Характеристики снижены",
        "improved performance": "Характеристики повышены", "standard performance": "Штатный режим",
        "peak active performance": "Пиковая боевая форма", "remaining time: ": "Осталось: ", " sec": " с",
        "combat stresses": "Боевая нагрузка", "degrading readiness": "Боеготовность падает",
        "The %s is not ready for combat and can not be deployed in battle.": "%s не готов к бою. Развёртывание недоступно.",
        "The %s suffers from degraded performance and runs the risk of permanent and damaging malfunctions if deployed.":
            "%s действует хуже обычного. В бою возможны необратимые отказы и поломки с повреждением корабля.",
        "The %s suffers from degraded performance and runs the risk of weapon and engine malfunctions during combat.":
            "%s действует хуже обычного. В бою возможны отказы оружия и двигателей.",
        "The %s suffers from degraded performance during combat.": "В бою характеристики %s снижены.",
        "The %s has standard combat performance.": "%s работает в штатном боевом режиме.",
        "The %s benefits from improved combat performance.": "%s вступает в бой с повышенными характеристиками.",
        " fighter chassis are ready to replace combat losses.": " запасных истребителей готово на замену потерянным.",
        "Replacement chassis": "Резервные машины", "None": "Нет",
        " Fighter losses can not be replaced due to the lack of a ship with proper facilities (i.e. a flight deck).":
            " Потери истребителей невосполнимы. Во флоте нет корабля с полётной палубой.",
        "Critical": "Критический", "Serious": "Серьёзный", "Low": "Низкий", "Very poor": "Очень низкая", "Poor": "Низкая",
        "Standard": "Обычная", "Excellent": "Отличная", "Speed & maneuverability": "Скорость и манёвренность",
        "Damage taken": "Получаемый урон", "Damage dealt": "Наносимый урон", "Fighter refit time": "Подготовка истребителей",
        "Autofire accuracy": "Точность автоогня", "Malfunction risk": "Риск отказа", "Missile magazines": "Боезапас ракет",
    },
}
