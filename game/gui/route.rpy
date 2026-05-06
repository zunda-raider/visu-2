# ゲーム内パラメータの初期化
default patriotism = 10
default pleasure = 0

# 進行状況の管理
default current_room = "Common Corridor"
default current_route = "Common"
default room_next_label = None  # ルームスキップ用ターゲット

# --- ルームのリプレイ解放フラグ ---
# 初回起動時にのみ初期化されます
default persistent.room2_unlocked = False
default persistent.room3_unlocked = False
default persistent.room4_unlocked = False
default persistent.room5_unlocked = False
default persistent.room6_unlocked = False
default persistent.room7a_unlocked = False
default persistent.room7b_unlocked = False
default persistent.room7c_unlocked = False
default persistent.gallery_tab = "replay"

# 各ルームの名称マッピング (UI表示用)
define room_names = {
    "room_01": _("Room 01: Entrance"),
    "room_02": _("Room 02: Storage"),
    "Common Corridor": _("Common Corridor")
}
