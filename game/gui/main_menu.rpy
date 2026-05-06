init python:
    if 'focus_up' not in config.keymap['focus_right']:
        config.keymap['focus_right'].append('focus_up')
    if 'focus_down' not in config.keymap['focus_left']:
        config.keymap['focus_left'].append('focus_down')

default menu_focus = 0

screen main_menu():
    tag menu

    # 背景画像
    add "gui/title[menu_focus].png":
        xsize 1920
        ysize 1080
        at menu_bg_transition

    # ==================== タイトル＆バージョン（これで確実） ====================
    fixed:
        xsize 1920
        ysize 1080


    text "ver " + config.version:
        xpos 40
        ypos 30
        size 28
        color "#ffffff"
        outlines [(3, "#000000", 0, 0)]
        bold True
    # ===========================================================================

    # ボタン部分（変更なし）
    button:
        id "btn_1"
        xpos 223 ypos 956 xsize 262 ysize 75
        background None
        action Start()
        hovered SetVariable("menu_focus", 1)
        unhovered SetVariable("menu_focus", 0)
        default_focus True

    button:
        id "btn_2"
        xpos 519 ypos 956 xsize 262 ysize 75
        background None
        action ShowMenu("load")
        hovered SetVariable("menu_focus", 2)
        unhovered SetVariable("menu_focus", 0)

    button:
        id "btn_3"
        xpos 815 ypos 956 xsize 262 ysize 75
        background None
        action ShowMenu("preferences")
        hovered SetVariable("menu_focus", 3)
        unhovered SetVariable("menu_focus", 0)

    button:
        id "btn_4"
        xpos 1111 ypos 956 xsize 262 ysize 75
        background None
        action ShowMenu("gallery")
        hovered SetVariable("menu_focus", 4)
        unhovered SetVariable("menu_focus", 0)

    button:
        id "btn_5"
        xpos 1407 ypos 956 xsize 262 ysize 75
        background None
        action Quit(confirm=not main_menu)
        hovered SetVariable("menu_focus", 5)
        unhovered SetVariable("menu_focus", 0)


transform menu_bg_transition:
    on replace:
        alpha 0.0
        linear 0.25 alpha 1.0


