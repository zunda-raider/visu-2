# -------------------------------------------------------------------------
# 変数の初期定義（script.rpyなどの冒頭に記述）
# -------------------------------------------------------------------------
default persistent.text_speed_mode = "normal"
default persistent.auto_wait_mode = False
default persistent.music_level = 100
default persistent.voice_level = 100
default persistent.sound_level = 100

screen preferences():
    tag menu
    modal True

    # 1. 画像マップ定義
    imagemap:
        idle "gui/option0.png"
        hover "gui/option0.png"

        # --- テキスト送り速度 ---
        hotspot (630, 926, 199, 64) action [SetField(_preferences, "afm_time", 0), SetVariable("persistent.text_speed_mode", "fast")]
        hotspot (862, 923, 191, 66) action [SetField(_preferences, "afm_time", 15), SetVariable("persistent.text_speed_mode", "normal")]
        hotspot (1084, 915, 199, 56) action [SetField(_preferences, "afm_time", 30), SetVariable("persistent.text_speed_mode", "late")]
        
        # --- Autoボタン ---
        hotspot (1622, 883, 259, 108) action ToggleVariable("persistent.auto_wait_mode")

        # --- Music音量操作 ---
        hotspot (351, 402, 70, 65) action If(persistent.music_level < 100, 
            [SetVariable("persistent.music_level", persistent.music_level + 20), 
             SetField(_preferences, "volumes", {"music": (persistent.music_level + 20) / 100.0})])
        hotspot (348, 682, 73, 76) action If(persistent.music_level > 0, 
            [SetVariable("persistent.music_level", persistent.music_level - 20), 
             SetField(_preferences, "volumes", {"music": (persistent.music_level - 20) / 100.0})])

        # --- Voice音量操作 ---
        hotspot (921, 394, 71, 74) action If(persistent.voice_level < 100, 
            [SetVariable("persistent.voice_level", persistent.voice_level + 20), 
             SetField(_preferences, "volumes", {"voice": (persistent.voice_level + 20) / 100.0})])
        hotspot (920, 680, 74, 72) action If(persistent.voice_level > 0, 
            [SetVariable("persistent.voice_level", persistent.voice_level - 20), 
             SetField(_preferences, "volumes", {"voice": (persistent.voice_level - 20) / 100.0})])

        # --- Sound音量操作 ---
        hotspot (1495, 395, 76, 72) action If(persistent.sound_level < 100, 
            [SetVariable("persistent.sound_level", persistent.sound_level + 20), 
             SetField(_preferences, "volumes", {"sfx": (persistent.sound_level + 20) / 100.0})])
        hotspot (1496, 679, 75, 76) action If(persistent.sound_level > 0, 
            [SetVariable("persistent.sound_level", persistent.sound_level - 20), 
             SetField(_preferences, "volumes", {"sfx": (persistent.sound_level - 20) / 100.0})])

    # 2. RETURNボタン
    imagebutton:
        idle Solid("#00000001") 
        hover Solid("#ffffff11") 
        pos (97, 90) 
        xsize 230 
        ysize 90
        action Return()

    # 3. 選択状態の画像表示
    add "gui/[persistent.music_level].png" pos (197, 326)
    add "gui/[persistent.voice_level].png" pos (773, 324)
    add "gui/[persistent.sound_level].png" pos (1344, 323)

    # --- テキスト送り速度の画像表示 ---
    if persistent.text_speed_mode == "fast":
        add "gui/fast.png" pos (630, 926)
        add "gui/normal.png" pos (850, 910) # 859,919 から左上に微調整
    elif persistent.text_speed_mode == "late":
        add "gui/late.png" pos (1084, 915)
        add "gui/normal.png" pos (850, 910) # 859,919 から左上に微調整

    if persistent.auto_wait_mode:
        add "gui/auto_on.png" pos (1622, 883)