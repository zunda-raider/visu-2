# ----------------------------------------------------------------      
# セーブ・ロード画面 決定版（位置大幅下げ ＆ 構造修正）
# ----------------------------------------------------------------      

# --- 1. Ren'Pyが呼び出す入り口（これがないとエラーになります） ---
screen load():
    tag menu
    use file_slots()

screen save():
    tag menu
    use file_slots()

# --- 2. 画面のレイアウト定義 ---
screen file_slots():
    # 現在のページ数を取得して背景を切り替える (最大3ページ想定)
    $ page_num = 0
    python:
        try:
            val = int(FileCurrentPage())
            if val > 0:
                page_num = val - 1
            if page_num > 2:
                page_num = 2
        except:
            page_num = 0

    # 背景画像
    add Transform("gui/load" + str(page_num) + ".png", xsize=1920, ysize=1080)

    # RETURNボタン
    imagebutton:
        idle Solid("#00000001") 
        hover Solid("#ffffff11") 
        xpos 151 ypos 70 xsize 240 ysize 112
        action Return()
        
    # 前のページ (Left Arrow)
    if page_num > 0:
        imagebutton:
            xpos 626 ypos 950 xsize 141 ysize 73
            idle Solid("#00000001")
            hover Solid("#ffffff22")
            action FilePagePrevious()
            
    # 次のページ (Right Arrow)
    if page_num < 2:
        imagebutton:
            xpos 1167 ypos 949 xsize 134 ysize 80
            idle Solid("#00000001")
            hover Solid("#ffffff22")
            action FilePageNext()

    # セーブスロット・グリッド
    grid 3 3:
        xpos 460 ypos 215    
        xspacing 68        
        yspacing 64        

        for i in range(1, 10):
            button:
                action FileAction(i)
                xsize 323 ysize 182
                background None 

                if FileTime(i):
                    vbox:
                        xalign 0.5
                        # 枠の中での配置：ypos 0.5(中央)から yoffsetでガッツリ下げる
                        yalign 0.5
                        yoffset 27  # ここで位置を調整。もっと下げたければ 60, 80 と増やして
                        
                        spacing 2 
                        
                        # 画像サイズ（340x175）
                        add FileScreenshot(i):
                            xalign 0.5 
                            size (340, 175)
                        
                        # 日時
                        text FileTime(i, format=_("%Y/%m/%d %H:%M")):
                            font "SourceHanSansLite.ttf"
                            size 16
                            xalign 0.5
                            color "#fff"
                            outlines [ (1, "#000", 0, 0) ]
                else:
                    null