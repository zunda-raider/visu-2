screen confirm(message, yes_action, no_action):
    modal True
    zorder 200
    style_prefix "confirm"

    add Solid("#020002CC") # 画面全体を暗くする

    frame:
        xalign 0.5
        yalign 0.5
        padding (40, 40, 40, 40)
        background Solid("#1a0000FA") # ダイアログ背景

        vbox:
            xalign 0.5
            yalign 0.5
            spacing 40

            label _(message):
                style "confirm_prompt"
                xalign 0.5

            hbox:
                xalign 0.5
                spacing 100

                textbutton _("Yes") action yes_action text_style "confirm_button_text" at btn_hover
                textbutton _("No") action no_action text_style "confirm_button_text" at btn_hover

style confirm_prompt_text is default:
    color "#ffd700"
    size 30
    xalign 0.5

style confirm_button_text is button_text:
    color "#aaaaaa"
    size 35
    hover_color "#ff3366"
