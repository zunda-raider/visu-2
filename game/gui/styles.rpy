

# ======== カラーパレット (FGO / High-End Mobile RPG) ========
# Gold Outer: #cba358
# Bright Gold Text: #e2c47c
# Rich Navy BG: #12182b
# Dark Blue Fill: #0c1221
# Pure White Text: #ffffff

# ======== ATL（アニメーション） ========
transform fgo_hover:
    on idle:
        easein 0.2 alpha 0.85
    on hover:
        easein 0.1 alpha 1.0

transform say_window_appear:
    alpha 0.0 yoffset 15
    easein 0.6 alpha 1.0 yoffset 0

transform btn_hover:
    on idle:
        easein 0.2 alpha 0.6
    on hover:
        easein 0.1 alpha 1.0

# ======== グローバルスタイル ========
style default:
    size 34 # 全体的に文字を大きくクリアに設定
    color "#ffffff"
    font "SourceHanSansLite.ttf" 
    drop_shadow [(2, 2)]
    drop_shadow_color "#000000D0"
    line_spacing 14

style button:
    background None

style button_text:
    size 34
    color "#ffffff"
    bold True
    xalign 0.5
    text_align 0.5

style say_dialogue:
    color "#ffffff"
    size 36 # FGOのような大きくて読みやすいテキスト
    line_spacing 18
    bold True

# ======== 高級感のあるゲームUIカラー ========
define gold = "#f0c040"
define dark_bg = "#1e2a44cc"   # 少し透明な暗い青紫
define hover_gold = "#ffe070"

style premium_button:
    xsize 480
    ysize 82
    background Frame(Solid("#1e2a4488"), 30, 30)   # 丸みを持たせた半透明背景
    hover_background Frame(Solid("#2a3a5e"), 30, 30)
    padding (40, 20)
    xalign 1.0   # 右寄せ

style premium_button_text:
    font "assets/fonts/NotoSansJP-Bold.ttf"
    size 40
    color "#f0c040"
    hover_color "#ffffff"
    xalign 0.5
    yalign 0.5
    outlines [(2, "#0f1a33", 0, 0)]

style start_button is premium_button:
    background Frame(Solid("#b8860b"), 30, 30)   # Startだけ金色ベース
    hover_background Frame(Solid("#d4af37"), 30, 30)

# タイトルスタイル
style premium_title:
    font "assets/fonts/NotoSansJP-Black.ttf"
    size 105
    color "#f0d070"
    outlines [(6, "#0f1a33", 0, 0)]
    xalign 0.5

