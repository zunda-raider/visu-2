# ウィンドウ位置（上・下）のデフォルト設定
default persistent.window_position = "bottom"

screen say(who, what):
    style_prefix "say"

    window:
        id "window_outer"
        background Solid("#cba358")
        padding (3, 3, 3, 3)
        xsize 1728
        ysize 288
        xalign 0.5 
        # persistent.window_position によって上下を切り替え
        yalign (0.0 if persistent.window_position == "top" else 1.0)
        at say_window_appear

        window:
            id "window_inner"
            background Solid("#12182bf0")
            padding (72, 45, 72, 27)
            xfill True yfill True
            
            # 装飾アイコンの削除

            if who is not None:
                window:
                    background Solid("#b58d3c")
                    padding (2, 2, 2, 2)
                    # ウィンドウが上の時は名前を下に、下の時は名前に上に配置する場合の調整
                    xpos -20 ypos (-85 if persistent.window_position == "bottom" else 253)
                    
                    window:
                        background Solid("#0c1221")
                        padding (25, 6, 25, 6)
                        
                        text who id "who" size 40 color "#e2c47c" bold True


            text what id "what" xpos 0 ypos 20 
        
    if not renpy.variant("small"):
        use quick_menu

    # 左上の「RETURN」ボタン (デザイン刷新)
    frame:
        background Solid("#cba358")
        padding (1, 1, 1, 1)
        xpos 30 ypos 30
        at top_btn_fade

        frame:
            padding (15, 8)
            background Solid("#12182bd0")
            
            hbox:
                spacing 10
                text "◀" color "#cba358" size 20 yalign 0.5
                textbutton "RETURN":
                    action MainMenu(confirm=True)
                    text_style "top_title_button_text"
                    yalign 0.5


# 左上ボタンのスタイル
style top_title_button_text is quick_button_text:
    size 24
    color "#666666"
    hover_color "#ffffff"

transform top_btn_fade:
    on idle:
        alpha 0.4
    on hover:
        alpha 1.0

# クイックメニュー
screen quick_menu():
    zorder 100
    if quick_menu:
        hbox:
            style_prefix "quick"
            xalign 0.98 yalign (0.99 if persistent.window_position == "bottom" else 0.01)
            spacing 20

            textbutton _("LOG") action ShowMenu('history')
            textbutton _("SKIP") action Skip(fast=True) alternate Skip(fast=True, confirm=True)
            textbutton _("ROOM SKIP") action Jump(room_next_label) sensitive (room_next_label is not None)
            textbutton _("AUTO") action Preference("auto-forward", "toggle")
            textbutton _("SAVE") action ShowMenu('save')
            textbutton _("LOAD") action ShowMenu('load')
            textbutton _("HIDE") action HideInterface()
