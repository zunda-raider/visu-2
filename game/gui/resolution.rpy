# プロジェクトの基本解像度を1920x1080に固定
# これにより、プレイヤーのウィンドウサイズに関わらず、UIの座標が一定に保たれます。

init -1 python:
    # 画面解像度の定義
    config.screen_width = 1920
    config.screen_height = 1080

    # スケールモードの設定 (アスペクト比を維持して拡大縮小)
    # これにより、16:9以外のモニターでも表示が崩れにくくなります。
    config.adjust_view_size = None
