"""季節のお部屋の壁の白い紙に、カレンダーのページをはめこむ(出品画像 2000×2000)。
使い方: python3 make_calendar_room.py
出力: listing_calendar2027_dogs_roomMM.jpg / listing_calendar2027_cats_roomMM.jpg"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import make_listing_extra as ex
from make_calendar import OUT as CAL

ROOT = Path(__file__).parent
S = 2000
# 部屋の絵, 月, 白い紙の位置(左,上,右,下・元画像の座標)
ROOMS = [
    ("../templates/rooms/room_01_winter.jpg", 1, (610, 170, 893, 571)),
    ("../templates/rooms/room_04_spring.jpg", 4, (597, 153, 900, 580)),
    ("../templates/rooms/room_08_summer.jpg", 8, (599, 153, 898, 574), 30),
    ("../templates/rooms/room_10_autumn.jpg", 10, (460, 155, 844, 696)),
]
KINDS = [("dogs", "cal2027_{:02d}.png"), ("cats", "cal2027c_{:02d}.png")]
# AI素材版(若い人のお部屋)
MROOMS = [
    ("../templates/rooms/room_m01_winter.jpg", 1, (441, 155, 814, 691)),
    ("../templates/rooms/room_m04_spring.jpg", 4, (442, 153, 815, 694), None, (580, 153, 677, 171)),
    ("../templates/rooms/room_m08_summer.jpg", 8, (441, 153, 815, 695), None, (603, 153, 662, 172)),
    ("../templates/rooms/room_m10_autumn.jpg", 10, (441, 152, 814, 695)),
]


def build(room, month, box, kind, name, left=None, tape=None):
    src = Image.open(room).convert("RGB")
    # 紙が真ん中にくるように正方形で切る
    side = min(src.width, src.height)
    cx = (box[0] + box[2]) / 2
    x0 = int(min(max(cx - side / 2, 0), src.width - side))
    y0 = (src.height - side) // 2
    if left is not None:  # 切りはじめの位置を決めたいとき(風鈴を入れるなど)
        x0 = left
    sq = src.crop((x0, y0, x0 + side, y0 + side))
    k = S / side
    bg = sq.resize((S, S), Image.LANCZOS)
    l, t, r, b = [round(v * k) for v in (box[0] - x0, box[1] - y0, box[2] - x0, box[3] - y0)]
    w, h = r - l, b - t

    src_page = Image.open(CAL / name.format(month)).convert("RGB")
    ph = round(w * src_page.height / src_page.width)
    if h > ph * 1.01:  # 紙がA4より縦長のとき: ページの形は変えず、下を白い紙のまま残す
        page = Image.new("RGB", (w, h), "white")
        page.paste(src_page.resize((w, ph), Image.LANCZOS), (0, 0))
    else:
        page = src_page.resize((w, h), Image.LANCZOS)
    paper = bg.crop((l, t, r, b))
    pa = np.asarray(paper).astype(float)
    # 紙の明るさのむら(光と影)をページにうつす
    lum = pa.mean(2)
    keep = ((pa[:, :, 2] - pa[:, :, 0]) > -20) & (lum > np.median(lum) * 0.75)   # 紙の部分(クリップなどは False)
    ref = np.percentile(lum[keep], 95)
    shade = Image.fromarray(np.clip(lum / ref * 255, 0, 255).astype("uint8")).filter(ImageFilter.GaussianBlur(6))
    sh = np.asarray(shade).astype(float)[:, :, None] / 255
    pg = np.asarray(page).astype(float) * np.clip(sh, 0, 1.0)
    # 紙のあたたかい色みも少しのせる
    tint = pa[keep].mean(0) / max(pa[keep].mean(0))
    pg = pg * (0.85 + 0.15 * tint)
    if np.asarray(bg).mean() < 120:  # 夜の部屋: 白すぎて浮かないよう、少し暗く・あたたかい色に
        pg = pg * np.array([0.93, 0.89, 0.82])
    out = Image.fromarray(np.clip(pg, 0, 255).astype("uint8"))
    # クリップなど紙の上にあるものは、元の絵をそのまま残す
    # 紙の上の方にあるクリップだけを残す(縁のにじみは拾わない)
    clip = ~keep
    clip[: 3] = False
    clip[round(h * 0.15):] = False
    clip[:, : round(w * 0.1)] = False
    clip[:, round(w * 0.9):] = False
    m = Image.fromarray(((~clip) * 255).astype("uint8")).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.5))
    orig = bg.copy()
    bg.paste(out, (l, t), m)
    if tape:  # すけるテープ: 元のテープの部分を半分すかしてのせる
        tb = [round(v * k) for v in (tape[0] - x0, tape[1] - y0, tape[2] - x0, tape[3] - y0)]
        bg.paste(Image.blend(bg.crop(tb), orig.crop(tb), 0.7), tb[:2])

    c = bg.convert("RGBA")
    d = ImageDraw.Draw(c)
    note = "※お部屋の写真はイメージです"
    fz = ex.f(40)
    tw = d.textlength(note, font=fz)
    d.rounded_rectangle((S - tw - 90, S - 110, S - 30, S - 40), radius=35, fill=(255, 255, 255, 215))
    d.text((S - 60, S - 75), note, font=fz, fill=ex.INK, anchor="rm")
    o = ROOT / f"listing_calendar2027_{kind}_room{month:02d}.jpg"
    c.convert("RGB").save(o, quality=90)
    print("done:", o.name)


if __name__ == "__main__":
    for room, month, box, *xs in ROOMS:
        for kind, name in KINDS:
            build(room, month, box, kind, name, *xs)
    for room, month, box, *xs in MROOMS:
        build(room, month, box, "material", "cal2027m_{:02d}.png", *xs)
