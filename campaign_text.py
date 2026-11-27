"""Russian interface and onboarding for the base campaign."""

CAMPAIGN_CLASSES = {
    "campaign/ui/private": {"Game paused": "Пауза"},
    "ui/newui/returnsuper": {"Character": "Персонаж", "Character +": "Персонаж +"},
    "campaign/H": {"Character": "Персонаж", "Fleet": "Флот", "Refit": "Оснащение", "Cargo": "Груз",
                   "Officers": "Офицеры", "Outposts": "Аванпосты", "Map": "Карта"},
    "campaign/CampaignClock": {
        "January": "Январь", "February": "Февраль", "March": "Март", "April": "Апрель", "May": "Май",
        "June": "Июнь", "July": "Июль", "August": "Август", "September": "Сентябрь", "October": "Октябрь",
        "November": "Ноябрь", "December": "Декабрь", "Jan": "Янв", "Feb": "Фев", "Mar": "Мар", "Apr": "Апр",
        "Jun": "Июн", "Jul": "Июл", "Aug": "Авг", "Sep": "Сен", "Oct": "Окт", "Nov": "Ноя", "Dec": "Дек",
        ", c": ", ц.",
    },
    "coreui/Stringnew$12": {" / day": " / сут."},
    "coreui/ooOO": {" / day": " / сут."},
    "coreui/ooO0": {
        "Level ": "Уровень ", " (maximum)": " (макс.)", "Skill points": "Очки навыков", " points": " очки",
        "Reset": "Сбросить", "Reassign skills...": "Перераспределить навыки...", "Cancel": "Отмена",
        "Officers": "Офицеры", "Admins": "Администраторы", "Start game": "Начать игру", "Confirm": "Подтвердить",
        "Domain sector registry ID: ": "Код сектора в реестре Домена: ",
        "The random seed used to generate this Sector. Using this seed will result in this Sector being generated in a new game.\n\nTo do so, copy & paste this seed in the new game dialog.":
            "По этому коду создан сектор. Чтобы получить такой же сектор в новой игре, скопируйте код и вставьте его при создании персонажа.",
        "Some skills are permanent and can not be reassigned.\n\n": "Некоторые навыки приобретаются навсегда. Перераспределить их нельзя.\n\n",
        "Reassigning your skills uses a ": "Перераспределение стоит 1 ",
        " point and will not grant bonus experience.\n\n": " очко. За это дополнительный опыт не начисляется.\n\n",
        "Elite skills that are unassigned can be re-made elite later without requiring another ":
            "Если отказаться от элитного навыка, позднее его можно вновь сделать элитным. Дополнительно тратить ",
        " point.\n\n": " очко не потребуется.\n\n",
        "Hullmods granted by reassigned skills will remain, but active abilities will be removed. Some skills may have other effects when reassigned.":
            "Модификации корпуса, полученные от прежних навыков, сохранятся. Активные способности исчезнут. У отдельных навыков возможны и другие последствия перераспределения.",
        "Reassign": "Перераспределить", " point": " очко",
        "Some of the skills you are about to learn are permanent and can not be reassigned once confirmed.\n\n":
            "Среди выбранных навыков есть постоянные. После подтверждения перераспределить их будет нельзя.\n\n",
        "Reassigned ": "Перераспределено: ", "Learned elite ": "Освоен элитный навык: ",
        "Select instead of ": "Выбрать взамен: ", "Spend a skill point to learn": "Изучить за очко навыка",
        "skill point": "очко навыка", "Was learned at an elite level in the past and can be re-made elite at no cost":
            "Этот навык уже был элитным. Элитный уровень можно восстановить бесплатно.",
        "Spend a ": "Потратить ", " point to make elite": " очко на элитный уровень",
        "Requires a ": "Требуется ", "Requires at least ": "Требуется как минимум ", " lower tier ": " предшествующей ступени ",
        "Requires a skill point to learn": "Для изучения нужно очко навыка",
    },
    "ui/newui/S": {
        "Character": "Персонаж",
        "Fleet": "Флот",
        "Refit": "Оснащение",
        "Crew/Cargo": "Груз и экипаж",
        "Map": "Карта",
        "Intel": "События",
        "Command": "Управление",
        "Game paused": "Игра на паузе",
        "Game resumed": "Игра возобновлена",
    },
    "ui/newui/Oo0O": {"You decide to...": "Ваши действия"},
    "ui/newui/interface": {"Held in reserve": "В резерве"},
    "campaign/save/D": {
        "Return to Game": "Вернуться в игру",
        "Save": "Сохранить",
        "Save As": "Сохранить как",
        "Load Game": "Загрузить игру",
        "Codex": "Кодекс",
        "Settings": "Настройки",
        "Save & Exit": "Сохранить и выйти",
        "Exit": "Выйти",
        "This will save your game, overwriting the current slot.": "Игра будет сохранена в текущую ячейку.",
        "This will save your game and exit to the main menu.": "Сохранить игру и вернуться в главное меню?",
        "This will exit to the main menu WITHOUT saving your current game.": "Выйти в главное меню без сохранения?",
        "Ok": "ОК",
        "Cancel": "Отмена",
    },
    "campaign/save/K": {
        "Warning: the save in this slot will be overwritten!": "Сохранение в этой ячейке будет перезаписано!",
        'Save will be permanently deleted! Type "DELETE" to confirm.': "Сохранение будет удалено. Введите DELETE для подтверждения.",
        "Save to new slot": "Сохранить в новую ячейку",
        "Overwrite save slot": "Перезаписать ячейку",
        "Save current game": "Сохранить текущую игру",
        "Delete saved game": "Удалить сохранение",
        "Description: ": "Описание: ",
        "Optional description, will use fleet location if left blank": "Если поле пустое, в описании будет указано местоположение флота",
        'Make new save slot "current" for quicksaving': "Сделать новую ячейку текущей",
        "Confirm": "Подтвердить",
        "Save": "Сохранить",
        "Overwrite": "Перезаписать",
        "Delete": "Удалить",
        "Cancel": "Отмена",
        'If checked, the saved-to slot becomes "current", affecting quicksaving, quickloading, and saving from the campaign menu.':
            "Быстрое сохранение, быстрая загрузка и сохранение из меню кампании будут работать с выбранной ячейкой.",
        "\n\nThis save slot is already current.": "\n\nЭта ячейка уже выбрана как текущая.",
    },
}

CAMPAIGN_API = {
    "api/impl/campaign/FleetInteractionDialogPluginImpl": {
        "fleet": "флот", "ship": "корабль", "fighter wing": "авиакрыло",
        "Your forces were": "Ваши силы", "Your side was": "Ваши силы и союзники",
        " forces": " (боевые силы)", " and their allies": " и союзники",
    },
    "api/impl/campaign/rulecmd/AddRemoveCommodity": {
        "Gained ": "Получено: ",
        "Lost ": "Потеряно: ",
        "Added ": "Передано: ",
        " to local storage": " в местное хранилище",
        "Gained ability: ": "Доступна способность: ",
        "Acquired ": "В составе флота: ",
        "%s has lost %s combat readiness": "%s: боеготовность снизилась на %s",
    },
    "api/impl/campaign/rulecmd/AddShip": {"Gained ": "Получено: "},
    "api/impl/campaign/rulecmd/salvage/CargoPods$1": {"You decide to...": "Ваши действия"},
    "api/impl/campaign/rulecmd/salvage/MarketCMD$4": {"You decide to...": "Ваши действия"},
    "api/impl/campaign/rulecmd/salvage/SalvageDefenderInteraction$1": {"You decide to...": "Ваши действия"},
    "api/impl/campaign/tutorial/TutorialWelcomeDialogPluginImpl": {
        "Welcome to the Persean Sector! Your fleet is in the middle of nowhere and critically low on supplies.":
            "Добро пожаловать в сектор Персея! Ваш флот посреди пустоты, а припасы почти на исходе.",
        "If you don't acquire more supplies, your fleet will suffer through a slow but ultimately fatal decline.":
            "Если не пополнить запасы, корабли начнут выходить из строя. Без припасов флот рано или поздно погибнет.",
        "Fortunately, there's a debris field nearby. Move up into it and activate your %s ability to search it for useful cargo.":
            "К счастью, поблизости есть поле обломков. Летите вверх и примените способность %s, чтобы найти полезный груз.",
        "Scavenging requires Heavy Machinery, but there is some in your cargo holds.":
            "Для сбора нужна тяжёлая техника. Немного уже есть в трюмах.",
        "Make sure to take all of the supplies and any other valuable cargo, but feel free to leave the cheap and bulky metals behind.":
            "Заберите все припасы и прочий ценный груз. Дешёвые и объёмные металлы можно оставить.",
        "To get your fleet moving, click on empty space in the direction you want to move.":
            "Чтобы флот двинулся, щёлкните по пустому месту в нужном направлении.",
        "click on empty space": "щёлкните по пустому месту",
    },
    "api/impl/campaign/tutorial/TutorialGoSlowDialogPluginImpl": {
        "You're coming up on an asteroid belt!": "Впереди пояс астероидов!",
        "If you go through at full speed, there's a chance your fleet may be knocked off course, and some of your ships might even suffer damage from asteroid impacts.":
            "На полной скорости столкновение с астероидом может сбить флот с курса и повредить некоторые корабли.",
        "A slow-moving fleet avoids this danger. Press and hold %s to move slowly, until you're through the asteroid belt.":
            "На малой скорости флот огибает астероиды. Удерживайте %s, пока не пересечёте пояс.",
        "The danger is low, however - especially since the belt is thin, and you're only going across it - so you could also get away with just going full speed.":
            "Пояс здесь узкий. Если пройти его поперёк, риск невелик даже на полной скорости.",
    },
    "api/impl/campaign/tutorial/TutorialPirateApproachesDialogPluginImpl": {
        "A pirate fleet is approaching! First you'll spot it as a sensor contact, then as an unidentified fleet, and then - when it gets very close - you'll see its true colors.":
            "Приближаются пираты! Сначала сенсоры покажут контакт, затем неопознанный флот. Когда корабли подойдут ближе, вы сможете их опознать.",
        "Don't worry - the pirate ship is a shoddy rust bucket, and if you do lose, you can press %s to quick-load.":
            "У пиратов один ржавый корабль. Если всё же проиграете, нажмите %s, чтобы быстро загрузить сохранение.",
        "Even so, combat can be expensive, especially if there's no bounty on the enemy you fight. Deploying ships into battle reduces their combat readiness, and recovering CR consumes supplies. Battle damage can cost even more supplies to repair.":
            "Бой может дорого обойтись, особенно если за противника не назначена награда. Развёртывание снижает боеготовность кораблей. Её восстановление и ремонт повреждений требуют припасов.",
        "However, fighting is often necessary to survive. Wait for the pirate fleet to approach, then defeat them!":
            "Однако иногда бой необходим для выживания. Дождитесь пиратов и одолейте их!",
    },
    "api/impl/campaign/tutorial/TutorialRespawnDialogPluginImpl": {
        "Your fleet has been defeated!": "Ваш флот разбит!",
        'Normally, if this happens you and your remaining crew will spend some time "behind the scenes" assembling a smaller fleet of recovered ships.':
            "Обычно после поражения вы и уцелевший экипаж со временем собираете небольшой флот из восстановленных кораблей.",
        "During the course of this tutorial, the only available option is to reload the last save.":
            "Во время обучения можно только загрузить последнее сохранение.",
        "Load last save": "Загрузить последнее сохранение",
        "Exit to main menu": "Выйти в главное меню",
    },
    "api/impl/campaign/tutorial/CampaignTutorialScript": {
        "- Press %s to quick-save, if you like": "- Нажмите %s для быстрого сохранения",
        "- Press %s to quick-save and advance the tutorial": "- Нажмите %s, чтобы сохраниться и продолжить обучение",
        "Please follow the instructions near the bottom of the screen and quicksave to advance the tutorial.":
            "Следуйте инструкциям внизу экрана и выполните быстрое сохранение, чтобы продолжить обучение.",
        "- Move up into the debris field": "- Летите вверх, в поле обломков",
        "- Press %s to start scavenging": "- Нажмите %s, чтобы начать сбор обломков",
        "- Wait for the pirates to approach, then engage and defeat them!": "- Дождитесь пиратов, вступите в бой и победите!",
        "- Press %s to open the character tab and consider your options": "- Нажмите %s, чтобы открыть вкладку персонажа и изучить навыки",
        "- Press %s to open the intel tab, and select the mission": "- Нажмите %s, чтобы открыть журнал событий, и выберите задание",
        "- Press %s to open the map on the mission target": "- Нажмите %s, чтобы показать цель задания на карте",
        "- Press %s to engage sustained burn": "- Нажмите %s, чтобы включить постоянное ускорение",
        "- Press and hold %s to move slowly through the asteroid belt": "- Удерживайте %s, чтобы медленно пройти пояс астероидов",
        "- Press %s twice to turn on the transponder": "- Дважды нажмите %s, чтобы включить транспондер",
    },
}

for dialog in ("TutorialWelcome", "TutorialGoSlow", "TutorialPirateApproaches"):
    translations = CAMPAIGN_API[f"api/impl/campaign/tutorial/{dialog}DialogPluginImpl"]
    translations.update({"Your fleet": "Ваш флот", "Continue": "Продолжить"})
    if dialog != "TutorialGoSlow":
        translations["Finish"] = "Завершить"



CAMPAIGN_CLASSES.update({
    "title/B": {"Preloading...": "Подготовка..."},
    "campaign/save/CampaignGameManager": {"Game saved": "Игра сохранена", "Game loaded": "Игра загружена"},
})
CAMPAIGN_CLASSES["ui/newui/S"]["Crew/Cargo"] = "Груз"

CAMPAIGN_API.update({
    "api/impl/campaign/tutorial/TutorialLayInCourseDialogPluginImpl": {
        "Shortly after dispatching the pirates, you receive a tight-beam communication from the system's main inhabited world, ":
            "Вскоре после боя с пиратами приходит направленный сигнал с главного обитаемого мира системы: ",
        "The message is brief and asks you to travel there and contact ": "В коротком сообщении вас просят прибыть туда и связаться с ",
        " as soon as possible.": " как можно скорее.",
        "Let's lay in a course for ": "Проложим курс к цели: ",
        ". You don't need to do this to travel, ": ". Можно лететь и без прокладки курса, ",
        "but it helps keep track of where you're going and how long it'll take to get there.":
            "но с ним проще следить за направлением и временем прибытия.",
        "After dismissing this dialog, press %s to open the intel screen to view the details of the message you've just received.":
            "Закройте это окно и нажмите %s, чтобы открыть журнал событий и прочитать полученное сообщение.",
        "Select the message and click on the %s button to open the map centered directly on Ancyra. Then, left-click-and-hold on the planet, and select %s from the menu that pops up. Alternatively, you can just right-click on Ancyra.":
            "Выберите сообщение и нажмите %s, чтобы показать Анкиру (Ancyra) на карте. Удерживайте ЛКМ на планете и выберите %s в меню. Можно также просто нажать по планете ПКМ.",
        "You could also press %s to open the map and locate Ancyra manually.":
            "Можно нажать %s, открыть карту и найти Анкиру (Ancyra) самостоятельно.",
        "Once you get to Ancyra, open the comm directory to contact ":
            "По прибытии на Анкиру откройте список контактов, чтобы связаться с ",
    },
    "api/impl/campaign/tutorial/TutorialLevelUpDialogPluginImpl": {
        "You've gained a level!": "Вы получили новый уровень!",
        "You gain %s skill point with each level-up, and an additional point at the start of the campaign.":
            "За каждый новый уровень вы получаете %s очко навыка. Ещё одно очко выдаётся при начале кампании.",
        "You also gain ": "Кроме того, опыт приносит ",
        " points as you gain experience; these can be used to ": ", за которые можно ",
        'take exceptional actions - to "make your own story", in a way. The tutorial will introduce ':
            "совершать исключительные действия и менять ход своей истории. Обучение покажет, ",
        "using these a bit later.": "как ими пользоваться.",
        "Skill points are used to learn skills. Skills are arranged in four aptitudes - Combat, Leadership, Technology, and Industry. Each aptitude has a number of tiers, you advance to the higher tiers by picking skills from the lower ones.":
            "За очки навыков вы изучаете навыки. У них четыре направления: боевое дело, командование, технологии и промышленность. Чтобы открыть следующий ярус в одном из направлений, изучайте навыки предыдущих ярусов.",
        'Skills that affect your piloted ship - all Combat skills, and a few skills in other aptitudes - can be made "elite" at the cost of a ':
            "Навыки, влияющие на ваш корабль, можно повысить до элитных за одно очко типа ",
        "The maximum level you can reach is %s.": "Максимальный уровень: %s.",
        "Press %s to open the character tab and consider your options. You don't have to actually spend the points now if you don't want to.":
            "Нажмите %s, чтобы открыть вкладку персонажа и изучить доступные навыки. Тратить очки сейчас необязательно.",
    },
    "api/impl/campaign/tutorial/TutorialSustainedBurnDialogPluginImpl": {
        " is pretty far away, and it'll take a while to get there at this rate.":
            " ещё далеко. С такой скоростью дорога займёт немало времени.",
        "The %s ability is useful for long-distance travel. Activating it will briefly stop the fleet and reduce its acceleration to a minimum, but the maximum burn level will be much higher. A sustained burn can be interrupted by other fleets activating an interdiction pulse.":
            "Способность %s помогает в дальних перелётах. При включении флот ненадолго остановится, а его ускорение снизится до минимума. Зато максимальная скорость значительно вырастет. Другой флот может сбить ускорение импульсным подавителем.",
        "Activate %s to get to ": "Включите %s, чтобы добраться до цели (",
        " more quickly.": ") быстрее.",
        "You can also press and hold %s to speed up time.": "Удерживайте %s, чтобы ускорить ход времени.",
    },
    "api/impl/campaign/tutorial/TutorialTransponderDialogPluginImpl": {
        "Your fleet is getting closer to ": "Ваш флот приближается к планете ",
        ", which is controlled by the Hegemony - ": ", подконтрольной Гегемонии, ",
        "a major militaristic faction in the Sector.": "одной из крупнейших военных держав сектора.",
        "While in Hegemony space, a fleet is required by law to identify itself by keeping its transponder turned on. This is a view shared by most, though not all, major factions.":
            "В пространстве Гегемонии все флоты по закону обязаны держать транспондер включённым. Такого же требования придерживается большинство крупных фракций.",
        "Turning on the transponder makes your fleet highly visible, and everyone seeing it will know who you are - unlike that pirate fleet you fought earlier, which had to be very close to positively identify.":
            "Включённый транспондер делает флот заметным, и его сразу опознают. Чтобы опознать пиратов без транспондера, вам пришлось подойти к ним вплотную.",
        "Keeping your transponder on is a crippling disadvantage in hostile space, but as we're getting closer to port and we'd like to dock there, it's a good idea to turn it on.":
            "В пространстве врага открытый сигнал опасен. Сейчас нам нужно зайти в нейтральный порт, поэтому транспондер лучше включить.",
        "Activate the %s before getting closer to ": "Включите %s на подлёте к цели (",
        ", both to ": "), чтобы ",
        "avoid unwanted attention from patrols and to receive docking clearance.":
            "не привлекать внимания патрулей и получить разрешение на стыковку.",
        "Since turning it on and off has major consequences, it requires a double-tap to turn on or off - once to prime, and once more to confirm.":
            "Включение и отключение транспондера имеет серьёзные последствия. Поэтому нужно нажать дважды: сначала для выбора действия, затем для подтверждения.",
        "double-tap": "нажать дважды",
    },
})

for dialog in ("TutorialLayInCourse", "TutorialLevelUp", "TutorialSustainedBurn", "TutorialTransponder"):
    CAMPAIGN_API[f"api/impl/campaign/tutorial/{dialog}DialogPluginImpl"].update({
        "Your fleet": "Ваш флот",
        "Continue": "Продолжить",
        "Finish": "Завершить",
    })



CAMPAIGN_CLASSES.update({
    "util/do": {"Saving...": "Сохранение..."},
    "util/void": {"Loading...": "Загрузка..."},
    "campaign/save/B": {"Loading...": "Загрузка..."},
    "ui/newui/o0oO": {"Lock": "Блок", "prev": "назад", "next": "далее"},
})
