"""Campaign notifications whose amounts and entity names are supplied by the game."""

CLASSES = {
    "campaign/CampaignState": {
        "Lost %s credits": "Потеряно: %s",
        "Gained %s credits": "Получено: %s",
        "Speeding up time": "Ускорение времени",
        "Breaking orbit": "Выход с орбиты",
        "Holding station in ": "Удержание позиции: ",
        "Orbiting ": "На орбите: ",
        "Laying in an intercept course for ": "Курс на перехват: ",
        "Laying in a course for ": "Курс на ",
        "Quickload disabled in iron mode": "В режиме Iron Mode быстрая загрузка недоступна",
        "Error loading saved game:\n": "Ошибка при загрузке сохранения:\n",
    },
    "campaign/CharacterStats": {
        "Gained ": "Получено: ",
        " bonus experience": " доп. опыта",
        " experience (": " опыта (",
        " bonus XP used)": " доп. опыта использовано)",
        " experience": " опыта",
        "You have advanced to level ": "Новый уровень: ",
        " (maximum)": " (максимум)",
    },
}

API_CLASSES = {
    "api/impl/campaign/intel/misc/SimUpdateIntel": {
        "Simulator Update": "Обновление симулятора",
        # These noun fragments occur only in two formatted notification lines.
        "%s new ": "Новых фракций: %s",
        "faction": "",
        "factions": "",
        "%s new hull ": "Новых вариантов кораблей: %s",
        "variant": "",
        "variants": "",
        "Factions": "Фракции",
        "New simulator factions available. New factions are made available by encountering their fleets, or deserters from the faction, in battle.":
            "В симуляторе открылись новые фракции. Чтобы открыть фракцию, встретьтесь в бою с её флотом или дезертирами из её рядов.",
        "Ship variants": "Варианты кораблей",
        "New simulator opponents available. New ships are made available by encountering and destroying them in battle.":
            "В симуляторе появились новые противники. Чтобы открыть корабль, встретьтесь с ним и уничтожьте его в бою.",
    },
    "api/impl/campaign/events/RepTrackerEvent": {
        "Gained experience from profitable trades": "Опыт за выгодную торговлю",
        "Change caused by trade with faction": "Отношения изменились из-за торговли с фракцией",
        "Change caused by black-market trade": "Отношения изменились из-за торговли на чёрном рынке",
        "Change caused by trade with enemies": "Отношения изменились из-за торговли с противником",
    },
    "api/impl/campaign/rulecmd/RemoveShip": {"Lost ": "Потерян корабль: "},
    "api/impl/campaign/rulecmd/CargoScanApplyResult": {
        "Lost ": "Конфисковано: ",
        "Vindictive cargo inspection": "Предвзятый досмотр груза",
    },
}
