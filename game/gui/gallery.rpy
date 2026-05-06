init python:
    # ギャラリー管理クラス
    def get_completion_rate():
        total_scenes = 12
        unlocked_scenes = 1 
        return int((unlocked_scenes / total_scenes) * 100)

default gallery_mode = "replay" # "replay" or "cg"

screen gallery():
    tag menu
    
    on "show" action Play("music", "assets/audio/gallery0.mp3", fadein=1.0)
    # 別のメニューからここに来た場合も再生
    on "replace" action Play("music", "assets/audio/gallery0.mp3", fadein=1.0)
    # 画面を閉じるときにBGMを止める（またはタイトル曲に戻す）
    
    # スクリーン変数
    default g_mode = persistent.gallery_tab
    default g_page_replay = 0
    default g_page_cg = 0

    # 1. 背景と基本操作（イメージマップ）
    # プロジェクト解像度 1920x1080 に固定します
    imagemap:
        ground Transform(
            ("gui/cg_rep" + str(g_page_cg) + ".png" if g_mode == "cg" else "gui/scene_rep" + str(g_page_replay) + ".png"),
            xsize=1920, ysize=1080
        )

        # 1024x576基準の座標を 1920x1080 (1.875倍) へ正確にマッピング
        
        # A. Return ボタン (左上の六角形/アイコン領域)
        hotspot (85, 70, 270, 128) action Return()
        
        # B. Scene Replay タブ領域
        hotspot (600, 120, 317, 90) action [SetScreenVariable("g_mode", "replay"), SetVariable("persistent.gallery_tab", "replay")]
        
        # C. CG Replay タブ領域
        hotspot (920, 120, 317, 90) action [SetScreenVariable("g_mode", "cg"), SetVariable("persistent.gallery_tab", "cg")]
        
        # Left Arrow (Previous Page)
        if (g_mode == "replay" and g_page_replay > 0) or (g_mode == "cg" and g_page_cg > 0):
            hotspot (344, 975, 175, 71) action (SetScreenVariable("g_page_replay", g_page_replay - 1) if g_mode == "replay" else SetScreenVariable("g_page_cg", g_page_cg - 1))
            
        # Right Arrow (Next Page)
        if (g_mode == "replay" and g_page_replay < 4) or (g_mode == "cg" and g_page_cg < 4):
            hotspot (1397, 978, 166, 67) action (SetScreenVariable("g_page_replay", g_page_replay + 1) if g_mode == "replay" else SetScreenVariable("g_page_cg", g_page_cg + 1))

    # --- 重要：以前のグリッド表示を削除し、指定座標への直接配置を実装 ---

    # 2. リプレイサムネイルとボタンの配置
    if g_mode == "replay":
        # 定義：(ルームID, ラベル, サムネイル画像, x1, y1, x2, y2)
        # ※1360x768基準の座標を 1920x1080 にスケーリング済み
        $ replay_items = [
            ("room2", "room2_start", "assets/common/room2/sce0.png", 292, 297, 572, 557),
            ("room3", "room3_start", "assets/common/room3/sec0.png", 641, 297, 920, 557),
            ("room4", "room4_start", "assets/common/room4/sec0.png", 990, 297, 1269, 557),
            ("room5", "room5_start", "assets/common/room5/sec0.png", 1339, 297, 1618, 557),
            ("room6", "room6_start", "assets/common/room6/sec0.png", 292, 651, 572, 906),
            ("room7a", "room7a_start", "assets/common/room7a/sec0.png", 641, 651, 920, 906),
            ("room7b", "room7b_start", "assets/common/room7b/sec0.png", 990, 651, 1269, 906),
            ("room7c", "room7c_start", "assets/common/room7c/sec0.png", 1339, 651, 1618, 906),
            ("room8a", "room8a_start", "assets/common/room8a/sec1.jpg", 292, 297, 572, 557),
            ("room8b", "room8b_start", "assets/common/room8b/sec1.png", 641, 297, 920, 557),
            ("room8c", "room8c_start", "assets/common/room8c/sec0.png", 990, 297, 1269, 557),
            ("room9a", "room9a_start", "assets/common/room9a/sec0.png", 1339, 297, 1618, 557),
            ("room9b", "room9b_start", "assets/common/room9b/sec1.png", 292, 651, 572, 906),
            ("room9c", "room9c_start", "assets/common/room9c/sec2.png", 641, 651, 920, 906),
            ("room10", "room10_start", "assets/common/room10/sec10.png", 990, 651, 1269, 906),
            ("room11a", "room11a_start", "assets/common/room11a/sec2.png", 1339, 651, 1618, 906),
            ("room11b", "room11b_start", "assets/common/room11b/sec2.png", 292, 297, 572, 557),
            ("room11c", "room11c_start", "assets/common/room11c/sec2.png", 641, 297, 920, 557),
            ("roomQ_0", "roomQ_0_start", "assets/common/roomQ-0/sec0.png", 990, 297, 1269, 557),
            ("roomQ_2", "roomQ_2_start", "assets/common/roomQ-2/sec0.png", 1339, 297, 1618, 557),
            ("roomQ_4", "roomQ_4_start", "assets/common/roomQ-4/sec0.png", 292, 651, 572, 906),
            ("roomQ_6", "roomQ_6_start", "assets/common/roomQ-6/sec2.png", 641, 651, 920, 906),
            ("roomQ_8", "roomQ_8_start", "assets/common/roomQ-8/sec2.png", 990, 651, 1269, 906),
            ("roomR_0", "roomR_0_start", "assets/common/roomR-0/sec2.png", 1339, 651, 1618, 906),
            ("roomR_4", "roomR_4_start", "assets/common/roomR-4/sec0.jpg", 292, 297, 572, 557),
            ("roomR_6", "roomR_6_start", "assets/common/roomR-6/sec2.png", 641, 297, 920, 557),
            ("roomR_7", "roomR_7_start", "assets/common/roomR-7/sec0.jpg", 990, 297, 1269, 557),
            ("roomR_8", "roomR_8_start", "assets/common/roomR-8/sec0.png", 1339, 297, 1618, 557),
            ("roomR_10", "roomR_10_start", "assets/common/ROOMR-10/sec0.png", 292, 651, 572, 906),
            ("roomS_0", "roomS_0_start", "assets/common/roomS-0/sec2.jpg", 641, 651, 920, 906),
            ("roomS_1", "roomS_1_start", "assets/common/roomS-1/sec0.png", 990, 651, 1269, 906),
            ("roomS_3", "roomS_3_start", "assets/common/roomS-3/sec0.png", 1339, 651, 1618, 906),
            ("roomS_4", "roomS_4_start", "assets/common/roomS-4/0.png", 292, 297, 572, 557),
            ("roomS_5", "roomS_5_start", "assets/common/roomS-5/sec2.png", 641, 297, 920, 557),
            ("roomS_10", "roomS_10_start", "assets/common/roomS-10/sec2.png", 990, 297, 1269, 557),
        ]

        # ページングで要素を切り出し (1ページ8要素想定)
        $ start_idx = g_page_replay * 8
        $ page_items = replay_items[start_idx : start_idx + 8]
        # Y座標調整用オフセット (少し下にずらす)
        $ y_offset = 50

        for rid, lbl, img, x1, y1, x2, y2 in page_items:
            $ unlocked = getattr(persistent, rid + "_unlocked", False) or renpy.seen_label(lbl)
            if unlocked:
                # サムネイル表示
                add Transform(img, size=(x2 - x1, y2 - y1), fit="contain"):
                    pos (x1, y1 + y_offset)
                
                # リプレイボタン（透明）
                button:
                    action [SetVariable("persistent.gallery_tab", "replay"), Replay(lbl)]
                    pos (x1, y1 + y_offset)
                    xsize (x2 - x1)
                    ysize (y2 - y1)
                    background None
                    # ホバー時にわずかに光らせる（任意ですが、操作性のために追加）
                    hover_background Solid("#ffffff22")

    elif g_mode == "cg":
        # ルームごとの画像リスト定義
        $ cg_items = [
            ("room2", "room2_start", ["room2_sec0", "room2_sec1", "room2_sec2", "room2_sec3", "room2_sec4"]),
            ("room3", "room3_start", ["room3_sec0", "room3_sec1", "room3_sec3", "room3_sec6", "room3_sec8"]),
            ("room4", "room4_start", ["room4_0", "room4_1", "room4_2", "room4_3", "room4_4a", "room4_4b", "room4_4c", "room4_4d"]),
            ("room5", "room5_start", ["room5_0", "room5_0_5", "room5_1", "room5_2", "room5_3"]),
            ("room6", "room6_start", ["room6_0", "room6_1", "room6_2", "room6_3", "room6_4", "room6_6"]),
            ("room7a", "room7a_start", ["room7a_0", "room7a_1", "room7a_3", "room7a_4", "room7a_7", "room7a_8", "room7a_9", "room7a_10", "room7a_11", "room7a_12"]),
            ("room7b", "room7b_start", ["room7b_0", "room7b_3", "room7b_4", "room7b_5", "room7b_6"]),
            ("room7c", "room7c_start", ["room7c_0", "room7c_1", "room7c_2", "room7c_3", "room7c_5", "room7c_6", "room7c_7"]),
            ("room8a", "room8a_start", ["room8a_1", "room8a_2", "room8a_4", "room8a_5", "room8a_6", "room8a_7"]),
            ("room8b", "room8b_start", ["room8b_1", "room8b_2", "room8b_3", "room8b_4", "room8b_5", "room8b_6", "room8b_8", "room8b_10"]),
            ("room8c", "room8c_start", ["room8c_0", "room8c_2", "room8c_3", "room8c_5_5", "room8c_5", "room8c_6", "room8c_7", "room8c_8"]),
            ("room9a", "room9a_start", ["room9a_neg1", "room9a_0", "room9a_1", "room9a_2", "room9a_5"]),
            ("room9b", "room9b_start", ["room9b_1", "room9b_2", "room9b_3", "room9b_4", "room9b_5", "room9b_6", "room9b_10", "room9b_12", "room9b_13", "room9b_16"]),
            ("room9c", "room9c_start", ["room9c_2", "room9c_4", "room9c_6", "room9c_8", "room9c_10", "room9c_12", "room9c_14", "room9c_16"]),
            ("room10", "room10_start", ["room10_10", "room10_11", "room10_12", "room10_13", "room10_14", "room10_16", "room10_18", "room10_20", "room10_22"]),
            ("room11a", "room11a_start", ["room11a_2", "room11a_3", "room11a_4", "room11a_8", "room11a_10", "room11a_12", "room11a_14", "room11a_16", "room11a_18", "room11a_20", "room11a_22", "room11a_24", "room11a_26"]),
            ("room11b", "room11b_start", ["room11b_2", "room11b_4", "room11b_6", "room11b_8", "room11b_10", "room11b_12", "room11b_14", "room11b_16", "room11b_18"]),
            ("room11c", "room11c_start", ["room11c_2", "room11c_4", "room11c_6", "room11c_8", "room11c_10", "room11c_12", "room11c_14"]),
            ("roomQ_0", "roomQ_0_start", ["roomQ_0_1", "roomQ_0_2"]),
            ("roomQ_2", "roomQ_2_start", ["roomQ_2_0", "roomQ_2_1", "roomQ_2_4", "roomQ_2_6", "roomQ_2_8", "roomQ_2_10"]),
            ("roomQ_4", "roomQ_4_start", ["roomQ_4_0", "roomQ_4_1", "roomQ_4_2", "roomQ_4_3", "roomQ_4_4"]),
            ("roomQ_6", "roomQ_6_start", ["roomQ_6_2", "roomQ_6_4", "roomQ_6_6", "roomQ_6_8", "roomQ_6_9", "roomQ_6_10", "roomQ_6_12", "roomQ_6_14"]),
            ("roomQ_8", "roomQ_8_start", ["roomQ_8_2", "roomQ_8_4", "roomQ_8_8", "roomQ_8_10", "roomQ_8_11", "roomQ_8_12", "roomQ_8_14", "roomQ_8_20"]),
            ("roomR_0", "roomR_0_start", ["roomR_0_1", "roomR_0_2"]),
            ("roomR_4", "roomR_4_start", ["roomR_4_neg1", "roomR_4_0", "roomR_4_1", "roomR_4_2", "roomR_4_3", "roomR_4_4"]),
            ("roomR_6", "roomR_6_start", ["roomR_6_2", "roomR_6_20", "roomR_6_50", "roomR_6_52", "roomR_6_53", "roomR_6_54", "roomR_6_59", "roomR_6_60", "roomR_6_80", "roomR_6_82", "roomR_6_84", "roomR_6_88", "roomR_6_92", "roomR_6_94", "roomR_6_96", "roomR_6_100"]),
            ("roomR_7", "roomR_7_start", ["roomR_7_0", "roomR_7_1", "roomR_7_8", "roomR_7_10", "roomR_7_12", "roomR_7_14", "roomR_7_16", "roomR_7_18"]),
            ("roomR_8", "roomR_8_start", ["roomR_8_0", "roomR_8_1", "roomR_8_2", "roomR_8_3", "roomR_8_4", "roomR_8_5"]),
            ("roomR_10", "roomR_10_start", ["roomR_10_0", "roomR_10_10", "roomR_10_12", "roomR_10_14", "roomR_10_16", "roomR_10_20", "roomR_10_22", "roomR_10_24"]),
            ("roomS_0", "roomS_0_start", ["roomS_0_1", "roomS_0_2"]),
            ("roomS_1", "roomS_1_start", ["roomS_1_0", "roomS_1_1", "roomS_1_2", "roomS_1_4", "roomS_1_6", "roomS_1_8", "roomS_1_11", "roomS_1_12"]),
            ("roomS_3", "roomS_3_start", ["roomS_3_0", "roomS_3_1", "roomS_3_5", "roomS_3_6", "roomS_3_8", "roomS_3_12"]),
            ("roomS_4", "roomS_4_start", ["roomS_4_0", "roomS_4_1", "roomS_4_3", "roomS_4_4", "roomS_4_5", "roomS_4_6", "roomS_4_7"]),
            ("roomS_5", "roomS_5_start", ["roomS_5_2", "roomS_5_4", "roomS_5_6", "roomS_5_8", "roomS_5_10", "roomS_5_12", "roomS_5_14", "roomS_5_16"]),
            ("roomS_10", "roomS_10_start", ["roomS_10_2", "roomS_10_3", "roomS_10_4", "roomS_10_6", "roomS_10_10", "roomS_10_12", "roomS_10_14", "roomS_10_16", "roomS_10_17", "roomS_10_20", "roomS_10_22", "roomS_10_24"]),
        ]

        # ページングで要素を切り出し (1ページ8要素想定)
        $ start_idx = g_page_cg * 8
        $ page_items = cg_items[start_idx : start_idx + 8]

        # セーブ画面と同様の grid 4 3 を使用
        grid 4 3:
            pos (292, 297)
            xspacing 69
            yspacing 94

            for rid, lbl, cg_list in page_items:
                $ unlocked = getattr(persistent, rid + "_unlocked", False) or renpy.seen_label(lbl)
                if unlocked:
                    button:
                        xsize 280 ysize 260
                        background None
                        # そのルームの1枚目のCGを表示
                        add Transform(cg_list[0], size=(280, 260), fit="contain", align=(0.5, 0.5))
                        
                        action [SetVariable("persistent.gallery_tab", "cg"), Call("gallery_cg_view", cg_list)]
                        # ホバーエフェクト
                        hover_background Solid("#ffffff22")
                else:
                    # ロック中は何も表示しない（余計な枠を排除）
                    null

            # グリッドの不足分を null で埋める
            for i in range(12 - len(page_items)):
                null

# --- CG鑑賞用ロジック ---
label gallery_cg_view(cg_list):
    # 鑑賞開始：UIをすべて隠す
    $ renpy.transition(dissolve)
    hide screen status_overlay
    hide screen quick_menu
    scene black
    window hide
    
    python:
        # リスト内の画像を順番に表示
        for image_name in cg_list:
            renpy.show(image_name, at_list=[truecenter])
            renpy.with_statement(dissolve)
            # クリック待ち
            renpy.pause()
            renpy.hide(image_name)
    
    # 終了してギャラリーへ戻る
    $ renpy.transition(dissolve)
    return
