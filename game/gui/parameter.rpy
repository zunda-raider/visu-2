# ステータス画面 (画面右上に常時表示)
screen status_overlay():
    zorder 10
    
    # ルーム名表示 (左上) - ユーザー要望により非表示
    # frame:
    #     background Solid("#12182b80")
    #     padding (20, 10)
    #     xpos 30 ypos 90  # Returnボタンの下
    #     
    #     hbox:
    #         spacing 10
    #         text "❖" color "#cba358" size 24 yalign 0.5
    #         text "[current_room]":
    #             size 24 color "#ffffff" bold True yalign 0.5
    
    # パラメータ表示 (右端)
    vbox:
        xalign 1.0 ypos 20
        xoffset -40
        spacing 15
        
        # Patriotism
        hbox:
            spacing 20 xalign 1.0
            text _("PATRIOTISM") size 24 color "#e2c47c" bold True yalign 0.5
            text "[patriotism]" size 32 color "#ffffff" bold True yalign 0.5 min_width 60 text_align 1.0
        
        # Pleasure
        hbox:
            spacing 20 xalign 1.0
            text _("PLEASURE") size 24 color "#ff6666" bold True yalign 0.5
            text "[pleasure]" size 32 color "#ffffff" bold True yalign 0.5 min_width 60 text_align 1.0
