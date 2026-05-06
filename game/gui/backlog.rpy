screen history():
    tag menu
    predict False

    add "gui/main_menu_background.png" 

    # オーバーレイ
    add Solid("#080c14e6")

    text _("BACKLOG") xpos 50 ypos 30 size 65 color "#f0d070" bold True outlines [(3, "#1a0f2e", 0, 0)]

    vbox:
        xalign 0.95 ypos 45
        textbutton "RETURN":
            action Return()
            text_size 35 text_color "#a0a0a0" text_hover_color "#ffffff" text_bold True

    viewport:
        xalign 0.5 ypos 140
        xsize 1700 ysize 880
        mousewheel True
        draggable True
        pagekeys True
        side_yfill True
        vbox:
            spacing 45
            for h in _history_list:
                window:
                    # History entry frames
                    background Frame(Solid("#1e2a4488"), 30, 30)
                    padding (40, 30, 40, 30)
                    xfill True
                    
                    if h.who:
                        text h.who size 36 color "#f0c040" bold True ypos -10 outlines [(1, "#0f1a33", 0, 0)]
                    
                    text h.what size 36 color "#ffffff" line_spacing 14
