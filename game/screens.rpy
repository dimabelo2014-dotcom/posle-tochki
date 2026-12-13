# Пользовательский интерфейс «После точки».
# Палитра: ночной сливовый, пыльная роза, тёплый белый.

default quick_menu = True

define config.overlay_screens += [ "quick_menu" ]

define gui.dialogue_font = "DejaVuSans.ttf"
define gui.interface_text_font = "DejaVuSans.ttf"

init -2:
    style default:
        color "#F8F0F6"
        outlines [(1, "#241A2A80", 0, 0)]

    style menu_title:
        size 82
        color "#F6C4DC"
        bold True
        text_align 0.5
        xalign 0.5

    style menu_subtitle:
        size 27
        color "#D8C2D8"
        text_align 0.5
        xalign 0.5

    style menu_button:
        background Solid("#49364F")
        hover_background Solid("#77506D")
        insensitive_background Solid("#302637")
        xfill True
        xpadding 30
        ypadding 18

    style menu_button_text:
        size 30
        color "#FFF5FA"
        hover_color "#FFFFFF"
        text_align 0.5
        xalign 0.5

    style choice_button:
        background Solid("#49364FEE")
        hover_background Solid("#875A7DEE")
        xfill True
        xpadding 32
        ypadding 22

    style choice_button_text:
        size 30
        color "#FFF5FA"
        hover_color "#FFFFFF"
        text_align 0.5
        xalign 0.5

    style small_menu_button:
        background Solid("#3B2D45DD")
        hover_background Solid("#79556FEE")
        xpadding 22
        ypadding 12

    style small_menu_button_text:
        size 22
        color "#FCEEF5"
        hover_color "#FFFFFF"

    style slot_button:
        background Solid("#44354DEE")
        hover_background Solid("#74536FEE")
        xsize 440
        ysize 150
        xpadding 20
        ypadding 18

    style slot_button_text:
        size 25
        color "#FFF3F8"
        text_align 0.5
        xalign 0.5
        yalign 0.5

    style menu_label:
        size 44
        color "#F6C4DC"
        bold True
        xalign 0.5

# Главное меню.
screen main_menu():
    tag menu

    add Solid("#211A2B")

    # Декоративные панели вместо отсутствующего финального фона.
    frame:
        xalign 0.04
        yalign 0.08
        xsize 8
        ysize 900
        background Solid("#C88CAB")

    frame:
        xalign 0.96
        yalign 0.92
        xsize 8
        ysize 900
        background Solid("#8D729F")

    text "✿":
        xalign 0.12
        yalign 0.18
        size 70
        color "#D99ABA"

    text "❀":
        xalign 0.88
        yalign 0.24
        size 64
        color "#B99ACB"

    frame:
        xalign 0.5
        yalign 0.5
        xsize 860
        ypadding 58
        xpadding 74
        background Solid("#302438EE")

        vbox:
            spacing 24
            xfill True

            text "ПОСЛЕ ТОЧКИ" style "menu_title"
            text "История о втором шансе" style "menu_subtitle"

            null height 25

            textbutton "Новая история" action Start() style "menu_button"
            textbutton "Продолжить" action Continue() style "menu_button"
            textbutton "Загрузить" action ShowMenu("load") style "menu_button"
            textbutton "Настройки" action ShowMenu("preferences") style "menu_button"
            textbutton "Выход" action Quit(confirm=True) style "menu_button"

            null height 12
            text "Иногда точка — это только начало." style "menu_subtitle"

# Окно диалога.
screen say(who, what):
    window:
        id "window"
        xalign 0.5
        yalign 1.0
        xsize 1810
        ysize 270
        background Solid("#211A2BEF")

        vbox:
            xfill True
            yfill True
            xpadding 54
            ypadding 30
            spacing 16

            if who:
                text who:
                    id "who"
                    size 34
                    color "#F1B5D1"
                    bold True

            text what:
                id "what"
                size 29
                color "#FFF7FB"
                line_spacing 7

# Окно выбора.
screen choice(items):
    modal True
    zorder 200

    add Solid("#100B18A8")

    frame:
        xalign 0.5
        yalign 0.55
        xsize 1180
        ypadding 44
        xpadding 54
        background Solid("#2E2438F5")

        vbox:
            spacing 18
            xfill True

            text "ТВОЙ ВЫБОР":
                size 30
                color "#E7B5D0"
                bold True
                xalign 0.5

            for i in items:
                if i.caption:
                    if i.action is not None:
                        textbutton i.caption:
                            action i.action
                            style "choice_button"
                    else:
                        text i.caption:
                            size 26
                            color "#D9C6D9"
                            xalign 0.5

# Быстрые кнопки во время игры.
screen quick_menu():
    zorder 100

    if quick_menu:
        hbox:
            xalign 0.98
            yalign 0.025
            spacing 10

            textbutton "История" action ShowMenu("history") style "small_menu_button"
            textbutton "Сохранить" action ShowMenu("save") style "small_menu_button"
            textbutton "Загрузить" action ShowMenu("load") style "small_menu_button"
            textbutton "Настройки" action ShowMenu("preferences") style "small_menu_button"

# Общая подложка для экранов сохранения, загрузки и настроек.
screen menu_backdrop(title):
    add Solid("#211A2B")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 1510
        ysize 900
        padding (55, 45)
        background Solid("#302438F2")

        vbox:
            xfill True
            spacing 28

            text title style "menu_label"

            transclude

            null height 12
            textbutton "Назад" action Return() style "menu_button"

# Сохранения.
screen save():
    tag menu
    use menu_backdrop("СОХРАНЕНИЕ"):
        grid 3 2:
            xalign 0.5
            spacing 22

            for slot in range(6):
                textbutton "Слот [slot + 1]\n[FileTime(slot, format='%d.%m.%Y %H:%M', empty='Пусто')]":
                    action FileSave(slot)
                    style "slot_button"

# Загрузка сохранения.
screen load():
    tag menu
    use menu_backdrop("ЗАГРУЗКА"):
        grid 3 2:
            xalign 0.5
            spacing 22

            for slot in range(6):
                textbutton "Слот [slot + 1]\n[FileTime(slot, format='%d.%m.%Y %H:%M', empty='Пусто')]":
                    action FileLoad(slot)
                    style "slot_button"

# История реплик.
screen history():
    tag menu
    use menu_backdrop("ИСТОРИЯ"):
        viewport:
            ysize 620
            scrollbars "vertical"
            mousewheel True
            draggable True

            vbox:
                spacing 18

                if not _history_list:
                    text "Здесь пока нет прочитанных реплик.":
                        size 26
                        color "#D9C6D9"

                for h in _history_list:
                    vbox:
                        spacing 5

                        if h.who:
                            text h.who:
                                size 23
                                color "#E9AFCB"
                                bold True

                        text h.what:
                            size 24
                            color "#FFF5FA"

# Настройки.
screen preferences():
    tag menu
    use menu_backdrop("НАСТРОЙКИ"):
        vbox:
            spacing 25
            xfill True

            text "Скорость текста" size 26 color "#F2C2D8"
            bar value Preference("text speed") xsize 1050

            text "Скорость авто-перехода" size 26 color "#F2C2D8"
            bar value Preference("auto-forward time") xsize 1050

            text "Громкость музыки" size 26 color "#F2C2D8"
            bar value Preference("music volume") xsize 1050

            text "Громкость звуков" size 26 color "#F2C2D8"
            bar value Preference("sound volume") xsize 1050

            hbox:
                spacing 18
                textbutton "Оконный режим" action Preference("display", "window") style "small_menu_button"
                textbutton "На весь экран" action Preference("display", "fullscreen") style "small_menu_button"

            textbutton "Пропускать прочитанный текст" action Preference("skip", "toggle") style "small_menu_button"
            textbutton "Автопереход после выбора" action Preference("after choices", "toggle") style "small_menu_button"
            textbutton "Показывать быстрые кнопки" action ToggleVariable("quick_menu") style "small_menu_button"

# Информация о проекте.
screen about():
    tag menu
    use menu_backdrop("ОБ ИГРЕ"):
        vbox:
            spacing 16
            text "После точки" size 36 color "#F2C2D8"
            text "Аниме-визуальная новелла о втором шансе, взрослении и смелости начать сначала." size 26
            text "Версия 0.1.0 · Ren’Py" size 22 color "#D9C6D9"
