"""クリスマスのポストカード(縦 100×148mm、350dpi)を2種類作る。
  full  : 絵を大きく(ふちから5mm以上あける)+ 下に「Merry Christmas」
  letter: 絵の主役のところだけを丸くふんわり切り取り、左下のすみに小さく置く(手紙用)
使い方: python3 make_xmas_postcard.py <元絵> <名前> <切り取る範囲 x0,y0,x1,y1(元絵の座標)>
出力: postcard/postcard_<名前>_full.pdf / _letter.pdf と check/postcard_<名前>_full.png / _letter.png
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).parent
DPI = 350
MM = DPI / 25.4
PW, PH = round(100 * MM), round(148 * MM)
FONT = ROOT / "fonts" / "GreatVibes-Regular.ttf"  # 筆記体(OFL)
RED = (150, 60, 50)  # 落ち着いたえんじ色


def soft_oval(size, feather):
    w, h = size
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).ellipse((feather, feather, w - feather, h - feather), fill=255)
    return m.filter(ImageFilter.GaussianBlur(feather / 2))


def save(page, name, kind):
    out = ROOT / "postcard"
    out.mkdir(exist_ok=True)
    page.save(out / f"postcard_{name}_{kind}.pdf", resolution=DPI, quality=92)
    page.resize((page.width // 3, page.height // 3), Image.LANCZOS).save(out / f"postcard_{name}_{kind}.jpg", quality=88)
    page.resize((round(page.width * 200 / DPI), round(page.height * 200 / DPI)), Image.LANCZOS).save(
        ROOT / "check" / f"postcard_{name}_{kind}.png")
    print(f"done: postcard_{name}_{kind}.pdf")


def main(src, name, box):
    art = Image.open(src).convert("RGB")
    a = np.asarray(art).astype(int)
    a = np.where(a.min(axis=2, keepdims=True) > 238, 255, a).astype(np.uint8)  # 紙のうすい色を白に
    art = Image.fromarray(a)
    ys, xs = np.nonzero(a.min(axis=2) < 230)
    full_art = art.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))  # まわりの白を切る

    # full
    page = Image.new("RGB", (PW, PH), "white")
    w = round(84 * MM)
    h = round(full_art.height * w / full_art.width)
    if h > 118 * MM:
        h = round(118 * MM)
        w = round(full_art.width * h / full_art.height)
    if full_art.width < w * 0.9:
        print(f"注意: 元絵が小さい(幅 {full_art.width}px、{DPI}dpiでは {w}px ほしい)。少しやわらかい仕上がりになる")
    big = full_art.resize((w, h), Image.LANCZOS)
    block = h + round(17 * MM)  # 絵と文字
    y = (PH - block) // 2
    page.paste(big, ((PW - w) // 2, y))
    d = ImageDraw.Draw(page)
    d.text((PW / 2, y + h + 2.5 * MM), "Merry Christmas", font=ImageFont.truetype(str(FONT), round(12 * MM)),
           fill=RED, anchor="ma")
    save(page, name, "full")

    # letter
    crop = art.crop(box)
    cw = round(46 * MM)
    ch = round(crop.height * cw / crop.width)
    crop = crop.resize((cw, ch), Image.LANCZOS)
    mask = soft_oval(crop.size, round(min(cw, ch) * 0.12))
    page = Image.new("RGB", (PW, PH), "white")
    x, y = round(6 * MM), PH - ch - round(10 * MM)
    page.paste(crop, (x, y), mask)
    save(page, name, "letter")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], tuple(int(v) for v in sys.argv[3].split(",")))
