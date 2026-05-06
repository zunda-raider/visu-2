# 選択肢スクリーン (画面中央に大きく表示)
screen choice(items):
    style_prefix "choice"
    zorder 100

    vbox:
        xalign 0.5
        yalign 0.45 # 少し上に配置 (視線の中心)
        spacing 15

        for i in items:
            # 枠線用の外側フレーム
            frame:
                background Solid("#cba358")
                padding (1, 1, 1, 1)
                
                # 本体
                frame:
                    background Solid("#12182bd0")
                    padding (10, 10, 10, 10)
                    
                    textbutton i.caption:
                        action i.action
                        xfill True
                        style "choice_button"
                        text_size 32
                        text_idle_color "#ffffffcc"
                        text_hover_color "#e2c47c"

style choice_vbox is vbox:
    xalign 0.5
    yalign 0.5
    spacing 20

style choice_button is button:
    xsize 800
    ysize 80
    background Solid("#12182b00") # ホバー前は透明
    hover_background Solid("#cba35830") # ホバー時に薄い金色
    padding (20, 0, 20, 0)
    
style choice_button_text is button_text:
    xalign 0.5
    yalign 0.5
    text_align 0.5
    bold True
    outlines [(1, "#000000", 0, 0)]
    size 32
    hover_color "#ffffff"
    # アニメーション用の設定
    hover_outlines [(1, "#cba358", 0, 0)]
