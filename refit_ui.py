"""Visible text of the RC9 ship refit screen and its related dialogs."""

SIZES = {
    "Hull size": "Класс корабля",
    "  Frigate": "  Фрегат",
    "  Destroyer": "  Эсминец",
    "  Cruiser": "  Крейсер",
    "  Capital ship": "  Линейный корабль",
}

FLUX_GENERATION = "Firing weapons and using shields generates flux."
FLUX_GENERATION_RU = "Стрельба и активные щиты создают поток."
HARD_FLUX = 'Absorbing damage with shields generates "hard" flux, which can not be dissipated while shields are turned on.'
HARD_FLUX_RU = "Попадания в щиты создают жёсткий поток. Он не рассеивается, пока щиты подняты."
NO_SHIELDS = {"This ship has no shields.": "У этого корабля нет щитов."}

CLASSES = {
    "coreui/refit/C": {
        "Vents": "Рассеиватели",
        "Capacitors": "Конденсаторы",
        "hull": "корпус",
        "armor": "броня",
        "top speed": "макс. скорость",
        "flight decks": "ангары",
        "flux capacity": "ёмкость потока",
        "flux dissipation": "рассеивание",
        "weapon flux/sec": "поток орудий/с",
        "shield flux/sec": "поток щита/с",
        "shield arc": "дуга щита",
        "shield flux/dam": "поток щита/урон",
        "cloak activation": "вход в фазу",
        "cloak flux/sec": "поток фазы/с",
    },
    "coreui/refit/C$2": {
        FLUX_GENERATION: FLUX_GENERATION_RU,
        "A ship with a high flux capacity is able to absorb more damage with shields and pour out more weapons fire during a window of opportunity, increasing its short-term effectiveness.":
            "Большая ёмкость потока позволяет щитам выдержать больше попаданий и дольше вести огонь, когда появляется удобный момент для атаки.",
        "It may also be more vulnerable while waiting for the built-up flux to dissipate, especially since higher flux capacity often comes at the expense of the dissipation rate.":
            "Пока накопленный поток рассеивается, корабль уязвим. Увеличение ёмкости часто обходится ценой скорости рассеивания.",
    },
    "coreui/refit/C$3": {
        FLUX_GENERATION: FLUX_GENERATION_RU,
        "A ship with higher flux dissipation gets rid of the built-up flux more quickly, increasing its combat effectiveness over the long term.":
            "Быстрое рассеивание потока позволяет кораблю дольше оставаться в бою и сокращает паузы между атаками.",
        HARD_FLUX: HARD_FLUX_RU,
        "Flux is dissipated at double the normal rate while actively venting.":
            "При принудительном сбросе поток рассеивается вдвое быстрее.",
    },
    "coreui/refit/C$4": {
        **SIZES,
        "Each vent costs %s ordnance point and increases dissipation by %s flux per second.":
            "Цена рассеивателя в очках оснащения: %s. Прирост рассеивания в сек.: %s.",
        "Maximum vents": "Предел рассеивателей",
    },
    "coreui/refit/C$5": {
        **SIZES,
        "Each capacitor costs %s ordnance point and increases flux capacity by %s.":
            "Цена конденсатора в очках оснащения: %s. Прирост ёмкости потока: %s.",
        "Maximum capacitors": "Предел конденсаторов",
    },
    "coreui/refit/C$6": {
        "The maximum speed of this ship under normal combat conditions.":
            "Максимальная скорость этого корабля в обычных боевых условиях.",
        "When a ship's flux is at zero and it's not generating any flux, it receives a bonus of %s to top speed, as well as a boost to turn rate and acceleration.":
            "Если поток равен нулю и не накапливается, максимальная скорость возрастает на %s. Корабль также быстрее разгоняется и поворачивает.",
    },
    "coreui/refit/C$7": {
        "Damage that gets through armor and shields gets applied to the hull. Taking hull damage can cause weapons and engines to become temporarily disabled, and is likely to result in casualties among the crew.":
            "Если щиты и броня не остановили попадание, урон получает корпус. При этом оружие и двигатели могут временно выйти из строя, а экипаж может понести потери.",
        "Once hull reaches zero, the ship becomes disabled, though it may be recoverable (by the winner) after the battle ends.":
            "При нулевой прочности корпуса корабль выходит из строя. Победитель может попытаться восстановить его после боя.",
    },
    "coreui/refit/C$8": {
        "Armor reduces the damage taken by a percentage that depends on the relative strength of the armor compared to the amount of damage, and blocks damage from getting through to the hull.":
            "Броня защищает корпус. Снижение урона зависит от соотношения прочности брони и силы попадания.",
        "Each hit reduces the amount of armor that remains in the affected area, making each successive hit more and more powerful.":
            "С каждым попаданием броня в этой точке ослабевает, поэтому следующие попадания наносят больше урона.",
        "Damage applied in a single hit is much more effective at stripping away armor than the same damage distributed over multiple hits.":
            "Один сильный удар пробивает броню лучше, чем несколько попаданий с тем же суммарным уроном.",
        'The "hit strength" of beam weapons - which do not score separate hits, but deal damage continuously - is based on their damage/second.':
            "Лучевое оружие наносит непрерывный урон. Сила его попадания рассчитывается по урону в секунду.",
        "The effective armor value can not go below %s of its original value, even if it's stripped away entirely, and damage reduction from armor can not exceed %s.":
            "Эффективная прочность брони не падает ниже %s от исходной даже при полном разрушении. Снижение урона от брони ограничено %s.",
    },
    "coreui/refit/C$9": {
        "Firing most weapons (except, generally, missiles) generates flux.":
            "Стрельба из большинства орудий создаёт поток. Ракеты обычно составляют исключение.",
        "This is the total flux per second that continuously firing all the weapons on the ship will generate.":
            "Суммарный поток в секунду при ведении огня из всех орудий корабля.",
        "Some weapons can fire more and build up more flux over the short term. This value reflects the sustained flux generation that accounts for the rate at which weapons recharge.":
            "Короткая очередь может создать больше потока. Показатель усреднён с учётом перезарядки орудий.",
    },
    "coreui/refit/C$10": {
        **NO_SHIELDS,
        "The maximum arc the shields can cover.": "Максимальный сектор, который могут прикрыть щиты.",
        "When raised, shields gradually fan out to cover their full arc. Shields with a larger maximum arc take longer to open up fully.":
            "После включения щиты постепенно разворачиваются. Чем шире их сектор, тем дольше он раскрывается полностью.",
    },
    "coreui/refit/C$11": {
        **NO_SHIELDS,
        "A phase cloak generates hard flux while active.": "Фазовая маскировка создаёт жёсткий поток, пока включена.",
        "Shields generate some soft flux when they're raised even when they're not taking damage.":
            "Включённые щиты создают мягкий поток даже без попаданий.",
        "The amount of flux is usually less than the ship's dissipation, so this will not cause flux to build up on its own.":
            "Обычно корабль успевает рассеивать поток от щитов, поэтому сам по себе он не накапливается.",
        "However, it will prevent the zero-flux engine boost from activating, and will increase the time it takes for already-built-up flux to dissipate.":
            "Поднятые щиты мешают ускорению при нулевом потоке и замедляют рассеивание накопленного потока.",
        "Keeping shields down unless they're absolutely necessary is key to improving both mobility and damage output.":
            "Поднимайте щиты по необходимости. С опущенными щитами проще маневрировать и вести огонь.",
    },
    "coreui/refit/C$12": {
        "Turning on a phase cloak generates some hard flux.": "Включение фазовой маскировки создаёт жёсткий поток.",
    },
    "coreui/refit/C$13": {
        **NO_SHIELDS,
        HARD_FLUX: HARD_FLUX_RU,
        "Shields have different efficiency ratings, generating a different amount of flux per point of damage absorbed.":
            "Щиты различаются по эффективности. Они создают разное количество потока на единицу поглощённого урона.",
        'A low "shield flux per damage" value indicates a more efficient shield capable of absorbing more damage.':
            "Чем меньше потока создают щиты на единицу урона, тем больше урона они способны поглотить.",
        "When a ship exceeds its flux capacity due to taking shield damage, it will overload and become unable to use weapons or defenses until it recovers.":
            "Если попадания переполнят ёмкость потока, корабль перегрузится и временно потеряет возможность стрелять и защищаться.",
    },
    "coreui/refit/ModWidget": {
        "Hull features & mods": "Свойства и моды",
        "Add": "Добавить",
        "Build in": "Встроить",
    },
    "coreui/refit/ModWidget$1": {
        "Use ": "Используйте ",
        " points to build hullmods into the ship, reducing ": " очки, чтобы встроить модификации корпуса. ",
        "their ordnance point cost to zero and making them unremovable.":
            "Встроенные модификации не расходуют очки оснащения. Снять их в обычном режиме нельзя.",
        " points": " очки",
        "Hullmods that cost less ordnance points tend to have bonus effects when built in, while very expensive ones may have penalties.":
            "Недорогие модификации корпуса часто получают бонус при встраивании. Очень дорогие могут давать штраф.",
        "bonus effects": "бонус",
        "penalties": "штраф",
        "Can also use ": "Также можно потратить ",
        " points to enhance certain hull-standard built-in mods, ": " очки на улучшение некоторых штатных модификаций, ",
        "unlocking their bonus effect. These enhancements do not count against the maximum number of hullmods you can build into ships.":
            "чтобы открыть их бонус. Такие улучшения не засчитываются в лимит встроенных модификаций.",
        "This ship already has the maximum of %s built-in hullmods, and does not have any built-in hullmods that can be enhanced.":
            "У корабля уже предельное число встроенных модификаций (%s). Штатных модификаций для улучшения нет.",
    },
    "coreui/refit/interface": {
        "Strip": "Снять всё",
        "Save": "Сохранить",
        "Weapon groups...": "Группы орудий",
        "Undo": "Отменить",
        "Autofit...": "Автоподбор",
        "Restore...": "Восстановить...",
        "Repair d-mods...": "Устранить дефекты",
        "Run simulation": "Симуляция боя",
        "Change s-mods...": "Заменить S-моды",
        "Core variant": "Штатное оснащение",
        "Next w/ free OP": "Далее со своб. ОО",
        "Player max skills": "Макс. навыки игрока",
        "Enemy max skills": "Макс. навыки врага",
        "\n\nNote that the hull will not be affected beyond d-mod removal and will not be converted to the base hull for this ship type.":
            "\n\nРемонт удалит дефекты. Разновидность корпуса при этом сохранится.",
        "Restoration is more expensive than buying a new hull, and is usually reserved only for the rarest ships.\n\nRestoring this ship will remove all d-mods from it at the cost of ":
            "Восстановление обходится дороже покупки нового корпуса и обычно оправдано только для редких кораблей.\n\nВосстановление снимет все дефекты корпуса. Стоимость: ",
        ". You have ": ". Доступно: ",
        " available.": ".",
        "Restore": "Восстановить",
        "Cancel": "Отмена",
        ". You only have ": ". В наличии только ",
    },
    "coreui/refit/interface$1": {
        "Must be docked at own market with heavy industry to change a ship's s-mods. Costs a lot of credits.":
            "Для замены S-модов пристыкуйтесь к своему рынку с тяжёлой промышленностью. Услуга стоит дорого.",
    },
    "coreui/refit/interface$2": {
        "Must be legally docked at a market to repair d-mods.":
            "Устранить дефекты можно после легальной стыковки на рынке.",
        "Must be legally docked at a market to perform ship restoration.":
            "Восстановить корабль можно после легальной стыковки на рынке.",
    },
    "coreui/refit/interface$3": {
        "This hull uses engineering techniques beyond the current state of the art in the Sector and can not be restored.":
            "Корпус создан по технологиям, недоступным в современном Секторе. Восстановить его нельзя.",
    },
    "coreui/refit/interface$4": {
        "Must be docked at own market with functional heavy industry to change a ship's s-mods. Costs a lot of credits.":
            "Для замены S-модов пристыкуйтесь к своему рынку с действующей тяжёлой промышленностью. Услуга стоит дорого.",
    },
    "coreui/refit/interface$5": {
        "This hull uses engineering techniques beyond the current state of the art in the Sector and can not have its s-mods changed.":
            "Корпус создан по технологиям, недоступным в современном Секторе. Заменить его S-моды нельзя.",
    },
    "coreui/refit/interface$6": {
        "Generates a random name for this ship.": "Подбирает кораблю случайное название.",
        "If the ship's name does not use the current faction prefix, it will update the name to use the current prefix instead.":
            "Если у названия другой префикс, кнопка сначала заменит его на префикс вашей фракции.",
    },
    "coreui/refit/supersuper": {
        "Combat readiness": "Боеготовность",
        "CR from in-space refit": "Боеготовность после работ в космосе",
        "supplies to recover": "припасов на восстановление",
        "Select personality for this ship": "Выбрать характер командира",
        "Timid": "Робкий",
        "Cautious": "Осторожный",
        "Steady": "Уравновешенный",
        "Aggressive": "Агрессивный",
        "Reckless": "Безрассудный",
    },
    "coreui/refit/D": {"Credits: ": "Кредиты: "},
    "coreui/refit/O0oO": {
        "Fighter bays": "Ангары истребителей",
        "Left-click to install a fighter wing LPC from your cargo in this empty bay.":
            "Щёлкните ЛКМ, чтобы установить в пустой ангар чип звена из трюма.",
    },
    "coreui/refit/OOoO": {
        "There are unsaved changes that will be lost if you navigate away.\n\nAre you sure?":
            "При выходе несохранённые изменения будут потеряны.\n\nВыйти?",
        "Yes": "Да",
        "No": "Нет",
    },
    "coreui/refit/o0OO": {"Shift-click to place another": "Shift + щелчок: установить ещё одно"},
    "coreui/refit/o0Oo": {
        " (Built in)": " (встроено)",
        "Built in": "Встроено",
        " OP)": " ОО)",
        " (Empty)": " (пусто)",
        "Empty": "Пусто",
    },
    "coreui/refit/for": {"n / a": "н/д", "Built-in": "Встроено", "Dock": "Док"},
    "coreui/refit/auto/E": {
        "Warning: not enough suitable weapons, new loadout likely ineffective\nAutofit uses weapons from your cargo, can buy from port when docked\nAcquire more weapons to create a better loadout":
            "Подходящих орудий мало. Оснащение может оказаться слабым.\nАвтоподбор использует оружие из трюма и может купить его после стыковки.\nДля лучшего результата найдите больше орудий.",
        "Warning: not enough suitable fighters, new loadout likely ineffective\nAutofit uses fighters from your cargo, can buy from port when docked\nAcquire more fighter lpcs to create a better loadout":
            "Подходящих истребителей мало. Оснащение может оказаться слабым.\nАвтоподбор использует звенья из трюма и может купить их после стыковки.\nДля лучшего результата найдите больше чипов звеньев.",
        "Cancel": "Отмена",
        "Confirm": "Принять",
        "Autofit Preview": "Предпросмотр автоподбора",
        "Current Variant": "Текущее оснащение",
        "Cost of ordnance:": "Стоимость оснащения:",
        "Available funds:": "Доступно средств:",
        "CR reduction:": "Потеря боеготовности:",
        "Select autofit goal variant": "Выберите образец оснащения",
        "Autofit confirmed, purchased ": "Автоподбор завершён. Куплено оснащение на ",
        " worth of ordnance": " кредитов.",
        "Autofit confirmed": "Автоподбор завершён.",
    },
    "coreui/refit/auto/I": {
        "Common Designs": "Типовые образцы",
        "Recent Custom Designs": "Недавние варианты",
        "Current Variant": "Текущее оснащение",
        "None": "Нет",
        "Cancel": "Отмена",
    },
    "coreui/refit/ManageVariantsDialog": {
        "Current:": "Текущее:",
        "Available ": "Доступные варианты: ",
        " variants": "",
        "Export Current ": "Экспорт текущего: ",
        "Cancel": "Отмена",
        "Enter new variant name": "Введите новое название варианта",
        "This will permanently delete the variant you've just selected.\n\nAre you sure?":
            "Выбранный вариант будет удалён.\n\nУдалить?",
        "Yes": "Да",
        "No": "Нет",
    },
    "coreui/refit/ManageVariantsDialog$Oo": {
        " (stock)": " (штатный)",
        " (custom)": " (свой)",
        "Rename": "Переименовать",
        "Load": "Загрузить",
        "Delete": "Удалить",
    },
    "ui/impl/Oo0O$1": {
        "Combat Readiness": "Боеготовность",
        "Use this control to set the CR value that's used in 'Run Simulation' for this ship.":
            "Задаёт боеготовность этого корабля в симуляции боя.",
        "Run Simulation": "Симуляция боя",
    },
}

WEAPON_FILTERS = {
    "In your cargo holds": "В трюмах флота",
    "From ": "Источник: ",
    "Owned": "В наличии",
    "Buy Legal": "В продаже",
    "Buy Illegal": "Чёрный рынок",
    "from your cargo holds": "из ваших трюмов",
}

CLASSES.update({
    "coreui/refit/WeaponPickerDialog": {
        **WEAPON_FILTERS,
        "Ballistic": "Баллистика",
        "Show ballistic weapons.": "Показать баллистические орудия.",
        "Energy": "Энергетика",
        "Show energy weapons.": "Показать энергетические орудия.",
        "Missile": "Ракеты",
        "Show missile weapons.": "Показать ракетное оружие.",
        "Show weapons you own.": "Показать ваше оружие.",
        "Show weapons for sale on legal markets.": "Показать оружие в легальной продаже.",
        "Show weapons for sale on the black market.": "Показать оружие на чёрном рынке.",
        "Currently mounted - hold Ctrl to compare": "Установлено. Удерживайте Ctrl для сравнения.",
        "No weapons matching filter": "Подходящего оружия нет",
        " - currently mounted": " - установлено",
        "currently mounted": "установлено",
    },
    "coreui/refit/FighterPickerDialog": {
        **WEAPON_FILTERS,
        "Interceptors": "Перехватчики",
        "Show interceptors.": "Показать перехватчики.",
        "Fighters": "Истребители",
        "Show all fighter types other than interceptors or bombers.":
            "Показать все типы истребителей, кроме перехватчиков и бомбардировщиков.",
        "Bombers": "Бомбардировщики",
        "Show bombers.": "Показать бомбардировщики.",
        "Show fighters you own.": "Показать ваши звенья.",
        "Show fighters for sale on legal markets.": "Показать звенья в легальной продаже.",
        "Show fighters for sale on the black market.": "Показать звенья на чёрном рынке.",
        "Currently installed - hold Ctrl to compare": "Установлено. Удерживайте Ctrl для сравнения.",
        "No fighters matching filter": "Подходящих звеньев нет",
        " - currently installed": " - установлено",
        "currently installed": "установлено",
    },
    "coreui/refit/wgd2/B": {
        "Weapon group ": "Группа орудий ",
        "Alternating": "По очереди",
        "Linked": "Вместе",
    },
    "coreui/refit/wgd2/C": {"built in weapon": "встроенное орудие"},
    "coreui/refit/wgd2/D": {
        "    Weapon group ": "    Группа орудий ",
        "Autofire starts enabled": "Автоогонь включён в начале",
        "Linked": "Вместе",
        "Alternating": "По очереди",
        " flux / second": " потока/с",
        " - empty": " - пусто",
    },
    "coreui/refit/wgd2/WeaponGroupDialogV2$2": {
        "There are a maximum of %s possible weapon groups.": "Предельное число групп орудий: %s.",
        "If a weapon group is left empty, it can still be selected, allowing all of the ship's weapons to autofire.":
            "Пустую группу тоже можно выбрать. Тогда всё оружие корабля, для которого включён автоогонь, будет стрелять автоматически.",
    },
    "coreui/refit/wgd2/WeaponGroupDialogV2$3": {
        "Click row to cycle between fire modes.": "Щёлкните по строке для смены режима огня.",
        "%s: all weapons will fire as rapidly as possible while the fire button is held down.":
            "%s: пока удерживается кнопка стрельбы, каждое орудие стреляет по готовности.",
        "Linked": "Вместе",
        "%s: each press of the fire button will fire the selected weapon and switch to the next weapon in the group. Selecting the group repeatedly will also switch to the next weapon. If the fire button is held down, weapons will alternate firing at a rate that will approximately fire them as they are ready to fire, if possible.":
            "%s: каждое нажатие стреляет из выбранного орудия и переключает на следующее. Повторный выбор группы тоже переключает орудие. При удержании кнопки орудия стреляют по очереди, по возможности сразу по готовности.",
        "Alternating": "По очереди",
        "The %s fire mode is useful for missiles or other weapons where fine-grained control over the volume of fire - or of which weapons fire - is needed.":
            "Режим «%s» удобен для ракет и других орудий, когда важно дозировать огонь или выбирать, из чего стрелять.",
        "alternating": "По очереди",
        "If a weapon group is on %s, the weapons fire independently and the group's fire mode has no effect.":
            "Если включён %s, орудия стреляют независимо. Режим группы в этом случае не влияет на огонь.",
        "autofire": "автоогонь",
    },
    "coreui/refit/wgd2/WeaponGroupDialogV2$4": {
        "Whether each group has %s turned on when combat starts. Autofire for weapon groups can also be toggled on and off during combat.":
            "Задаёт, включён ли %s для группы в начале боя. Его можно переключать и во время боя.",
        "autofire": "автоогонь",
        "If a weapon group is on autofire, the weapons fire independently and the group's fire mode has no effect. A weapon group will not autofire while it is selected.":
            "При автоогне орудия стреляют независимо от режима группы. У выбранной группы автоогонь не срабатывает.",
        "AI-controlled ships will turn autofire on and off based on the tactical situation and this setting has no impact.":
            "Корабли под управлением ИИ сами переключают автоогонь по ситуации.",
    },
    "coreui/refit/wgd2/WeaponGroupDialogV2": {
        "Weapon": "Орудие",
        "Weapon name and arc.": "Название и сектор обстрела.",
        "Whether this weapon is assigned to this group. Shift-click to assign all weapons of the same type.":
            "Показывает, входит ли орудие в группу. Щелчок с Shift назначает все орудия того же типа.",
        "No weapons installed": "Орудия не установлены",
        "Manage weapon groups": "Группы орудий",
        "Group": "Группа",
        "Fire mode": "Режим огня",
        "Flux": "Поток",
        "Flux per second generated by the sustained firing of this group. Some weapons are capable of higher burst fire - due to ammo, charges, and similar mechanics; this value does not reflect the resultant higher initial flux generation.":
            "Поток в секунду при непрерывном огне группы. Начальная очередь может давать больше потока, если орудия используют заряды или боезапас.",
        "No weapon groups (??)": "Нет групп орудий",
        "Flux dissipation / sec": "Рассеивание/с",
        "Shield flux / sec": "Поток щита/с",
        "Flux capacity": "Ёмкость потока",
        "Cancel": "Отмена",
        "Confirm": "Принять",
        "Auto-assign": "Автораспределение",
    },
    "coreui/refit/wgd2/oOOO": {"Autofire starts enabled ": "Автоогонь включён в начале "},
})
CLASSES.update({
    "coreui/Y": {"level ": "ур. "},
    "coreui/refit/ModPickerDialogV3": {
        "All designs": "Все разработчики",
        "All types": "Все типы",
        "Go back": "Назад",
        "OP": "ОО",
        "Installed": "Установлено",
        "Parts": "Детали",
        "Status": "Статус",
        "Hullmod": "Модификация",
        "Design type": "Разработчик",
        "No matching hullmods": "Подходящих модификаций нет",
        "No hullmods installed that could be built into the hull":
            "Ни одну из установленных модификаций нельзя встроить в корпус.",
        "The name of the hullmod.": "Название модификации корпуса.",
        "The originator of the design (such as a corporation or a faction), or, for more common designs, its general classification.":
            "Разработчик модификации или категория распространённых конструкций.",
        "The number of parts required to remove the d-mod from the current ship.":
            "Сколько деталей потребуется для устранения дефекта текущего корабля.",
        "The number of ordnance points required to install the hullmod on the current ship.":
            "Сколько очков оснащения требуется для установки модификации.",
        'For a regular hullmod, shows a checkmark when installed, an X mark for a hullmod that requires a dock to be uninstalled, and "Built-in" for a hullmod that\'s built into the hull.\n\nFor a hullmod that\'s not already installed, shows "Dock" if it requires a dock to be installed.':
            "Галочка отмечает установленное, крестик требует дока для снятия. Встроенные модификации отмечены отдельно.\n\nПометка «Док» означает, что для установки нужна стыковка.",
        "Current number of built-in hullmods reached": "Достигнуто текущее число встроенных модификаций",
        "Maximum number of built-in hullmods reached": "Достигнут предел встроенных модификаций",
        " can not be built-in": " нельзя встроить",
    },
    "coreui/refit/ModPickerDialogV3$1": {
        "Shows whether a hullmod is installed, any any special requirements pertaining to its installation or removal.":
            "Показывает, установлена ли модификация и что требуется для её установки или снятия.",
        "A d-mod that can be selected for removal.": "Дефект можно выбрать для устранения.",
        "A d-mod that can not be selected for removal due to a lack of parts.": "Деталей для устранения дефекта не хватает.",
        "A d-mod that is selected for removal.": "Дефект выбран для устранения.",
        "A regular installed hullmod.": "Установленная обычная модификация.",
        "A hullmod that has requirements that must be met to be removed; the requirements are met.": "Условия для снятия выполнены.",
        "A hullmod that has requirements that must be met to be removed; the requirements are not met.": "Условия для снятия не выполнены.",
        "A hull-standard built-in mod that costs no ordnance points and can never be removed.":
            "Штатная модификация. Не расходует очки оснащения и не снимается.",
        "A hullmod that's selected to be built into this ship. Can still be removed.": "Выбрано для встраивания. Пока можно снять.",
        "A hullmod that's been built into this ship. It costs no ordnance points and can never be removed.":
            "Уже встроено. Не расходует очки оснащения. Обычным способом не снимается.",
        "A hull-standard built-in mod that costs no ordnance points, can never be removed, and was enhanced to provide its s-mod effect.":
            "Штатная модификация с открытым бонусом S-мода. Не расходует очки оснащения и не снимается.",
        "A hull-standard built-in mod that's selected to be enhanced to provide its s-mod effect.": "У штатной модификации выбран бонус S-мода.",
        'In addition, shows "Dock" for hullmods that are not installed and require being docked for installation.':
            "Пометка «Док» означает, что для установки нужна стыковка.",
    },
    "coreui/refit/ModPickerDialogV3$PermaModInfoWidget": {
        "Built-in hullmods": "Встроенные модификации",
        "D-mods removed": "Устранено дефектов",
        "Bonus experience": "Доп. опыт",
        "Parts used": "Расход деталей",
        "Cost": "Стоимость",
        "Credits available": "Доступно кредитов",
        "Confirm": "Принять",
        "Repair all": "Устранить все",
        "Reset": "Сбросить",
        "Cancel": "Отмена",
        "Once confirmed, these changes can not be undone.": "После подтверждения изменения нельзя отменить.",
    },
    "coreui/refit/ModPickerDialogV3$PermaModInfoWidget$1": {
        "Credits required to make the selected changes.": "Сколько кредитов потребуют выбранные изменения.",
    },
    "coreui/refit/ModPickerDialogV3$PermaModInfoWidget$2": {"Credits available.": "Кредиты в наличии."},
    "coreui/refit/ModPickerDialogV3$PermaModInfoWidget$7": {
        "The number of d-mods selected to be removed.": "Количество дефектов, выбранных для устранения.",
    },
})

API_CLASSES = {
    "api/plugins/impl/CoreAutofitPlugin": {
        "Use ordnance from cargo": "Брать оснащение из трюмов",
        "Use weapons and fighter LPCs from your fleet's cargo holds.": "Использовать орудия и чипы звеньев из трюмов флота.",
        "Use ordnance from storage": "Брать оснащение со склада",
        "Use weapons and fighter LPCs from your local storage facilities.": "Использовать орудия и чипы звеньев с местного склада.",
        "Buy ordnance from market": "Покупать оснащение на рынке",
        "Buy weapons and fighter LPCs from market, if docked at one.\n\nOrdnance from your cargo will be preferred if that option is checked and if the alternatives are of equal quality.":
            "Покупать орудия и чипы звеньев при стыковке с рынком.\n\nПри равных характеристиках автоподбор предпочитает оснащение из трюмов, если его использование разрешено.",
        "Allow black market purchases": "Покупать на чёрном рынке",
        "Buy weapons and fighter LPCs from the black market.\n\nNon-black-market options will be preferred if the alternatives are of equal quality.":
            "Покупать орудия и чипы звеньев на чёрном рынке.\n\nПри равных характеристиках предпочтение отдаётся легальному оснащению.",
        "Upgrade weapons using extra OP": "Улучшать орудия за свободные ОО",
        "Use weapons better than the ones specified in the goal variant, if there are ordnance points left to mount them.\n\nWill add flux vents and capacitors up to the number specified in the goal variant first, then upgrade weapons, and then add more vents and some common hullmods.\n\nLeaving some unspent ordnance points in a goal variant can help take advantage of this option.":
            "Если остаются очки оснащения, поставить орудия лучше, чем в образце.\n\nСначала автоподбор добавит рассеиватели и конденсаторы до уровня образца, затем улучшит оружие. Оставшиеся очки пойдут на дополнительные рассеиватели и обычные модификации.\n\nЧтобы использовать эту настройку, оставьте в образце свободные очки оснащения.",
        "Strip before autofitting": "Снять оснащение перед автоподбором",
        "Remove everything possible prior to autofitting; generally results in a better fit.\n\nHowever, refitting outside of port reduces a ship's combat readiness, and this option tends to lead to more changes and more readiness lost.":
            "Снимает всё оборудование, которое можно снять, перед автоподбором. Обычно даёт лучший результат.\n\nОснащение в космосе снижает боеготовность. Дополнительные изменения обычно увеличивают потери боеготовности.",
        'Always add "Reinforced Bulkheads"': "Всегда ставить усиленные переборки",
        'Prioritizes installing the "Reinforced Bulkheads" hullmod, which increases hull integrity and makes a ship virtually certain to be recoverable if lost in battle.\n\n"Reinforced Bulkheads" may still be added if this option isn\'t checked, provided there are enough ordnance points.':
            "В первую очередь устанавливает усиленные переборки. Они укрепляют корпус и резко повышают шанс восстановить потерянный в бою корабль.\n\nПри достаточном числе очков переборки могут установиться и без этой настройки.",
        'Always add "Blast Doors"': "Всегда ставить взрывостойкие двери",
        'Prioritizes installing the "Blast Doors" hullmod, which increases hull integrity and greatly reduces crew losses suffered due to hull damage.\n\n"Blast Doors" may still be added if this option isn\'t checked, provided there are enough ordnance points.':
            "В первую очередь устанавливает взрывостойкие двери. Они укрепляют корпус и значительно уменьшают потери экипажа при повреждениях.\n\nПри достаточном числе очков двери могут установиться и без этой настройки.",
        "Randomize weapons and hullmods": "Случайные орудия и модификации",
        "Makes the loadout only loosely based on the goal variant.": "Готовый вариант будет лишь приблизительно соответствовать образцу.",
        "Spend free OP": "Потратить свободные ОО",
        "Spend any unused ordnance points on flux vents, capacitors, and essential hullmods.\n\nWill not make any changes to weapon loadout, will not affect ship modules (if any), and will not spend any credits.":
            "Тратит свободные очки на рассеиватели, конденсаторы и основные модификации.\n\nОружие и модули корабля остаются прежними. Кредиты не расходуются.",
    },
}
