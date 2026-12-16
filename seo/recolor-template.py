"""住宅カラーシミュレーション: マスク方式で外壁だけ色を変える。

使い方: 下の設定を写真ごとに書き換えて実行する。
出力: シミュレーション画像 + マスク確認画像（赤重ね）の2枚。
"""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

# ---- 設定（写真ごとに書き換える） ----
SRC = '/home/hatch/workspace/color-sim/house-original.jpg'
OUT = '/home/hatch/workspace/color-sim/house-sim-gray.jpg'
MASK_OUT = '/home/hatch/workspace/color-sim/house-mask.jpg'
TARGET_RGB = (88, 99, 110)  # 目標色。塗料の色番号に対応するRGBで指定するのが正確

# 塗る範囲（外壁のある領域）を割合座標の多角形で囲む
WALL_POLYS = [
    [(0.365, 0.190), (0.930, 0.155), (0.935, 0.335), (0.355, 0.340)],
    [(0.185, 0.255), (0.360, 0.245), (0.360, 0.365), (0.185, 0.370)],
    [(0.545, 0.410), (0.880, 0.410), (0.880, 0.480), (0.545, 0.480)],
    [(0.540, 0.475), (0.570, 0.475), (0.570, 0.790), (0.540, 0.790)],
    [(0.855, 0.470), (0.960, 0.470), (0.960, 0.790), (0.855, 0.790)],
]
WHITE_POLYS = [
    [(0.030, 0.470), (0.140, 0.345), (0.560, 0.300), (0.580, 0.420), (0.560, 0.480)],
    [(0.000, 0.520), (0.120, 0.520), (0.120, 0.715), (0.000, 0.715)],
]
# 絶対に塗らない部分（玄関・窓まわりなど）
EXCLUDE_POLYS = [
    [(0.565, 0.475), (0.855, 0.475), (0.855, 0.820), (0.565, 0.820)],
]
# 色条件（壁色・日当たりで調整する）
CREAM_MIN_LUM, CREAM_MAX_SPREAD, CREAM_R_OVER_B = 112, 88, 4
WHITE_MIN_LUM, WHITE_MAX_SPREAD = 135, 60
SHADE_KEEP = 0.55   # 元の明暗を残す強さ
BLUR_RADIUS = 1.2   # マスク境界のぼかし
# ---- 設定ここまで ----

im = Image.open(SRC).convert('RGB')
W, H = im.size
arr = np.asarray(im).astype(np.float32)
R, G, B = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2]
mx, mn = arr.max(axis=2), arr.min(axis=2)
lum = 0.299 * R + 0.587 * G + 0.114 * B


def poly_mask(polys):
    m = Image.new('L', (W, H), 0)
    d = ImageDraw.Draw(m)
    for p in polys:
        d.polygon([(x * W, y * H) for x, y in p], fill=255)
    return np.asarray(m) > 0


excl = poly_mask(EXCLUDE_POLYS)
cream_region = poly_mask(WALL_POLYS) & ~excl
white_region = poly_mask(WHITE_POLYS) & ~excl

cream = cream_region & (lum > CREAM_MIN_LUM) & ((mx - mn) < CREAM_MAX_SPREAD) & (R > B + CREAM_R_OVER_B)
white = white_region & (lum > WHITE_MIN_LUM) & ((mx - mn) < WHITE_MAX_SPREAD)
wall = cream | white

mask_img = Image.fromarray((wall * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(BLUR_RADIUS))
alpha = np.asarray(mask_img).astype(np.float32) / 255.0

T = np.array(TARGET_RGB, dtype=np.float32)
Lt = 0.299 * T[0] + 0.587 * T[1] + 0.114 * T[2]
recolored = (T[None, None, :] + (lum - Lt)[:, :, None] * SHADE_KEEP).clip(0, 255)
out = arr * (1 - alpha[:, :, None]) + recolored * alpha[:, :, None]
Image.fromarray(out.astype(np.uint8)).save(OUT, quality=92)

ov = arr.copy()
ov[:, :, 0] = ov[:, :, 0] * (1 - alpha * 0.65) + 255 * (alpha * 0.65)
Image.fromarray(ov.clip(0, 255).astype(np.uint8)).save(MASK_OUT, quality=92)
print('wall pixels:', int(wall.sum()))
