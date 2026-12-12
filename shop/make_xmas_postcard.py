"""クリスマスのポストカード(100×148mm、350dpi)を2種類作る。元絵が横長なら横向き(_yoko)にする。
  full  : 絵を大きく(ふちから5mm以上あける)+ 下に「Merry Christmas」
  letter: 絵の主役のところだけを丸くふんわり切り取り、左下のすみに小さく置く(手紙用)
使い方: python3 make_xmas_postcard.py <元絵> <名前> <切り取る範囲 x0,y0,x1,y1(元絵の座標)> [right] [wide]
  right: 手紙用の絵を右下に置く / wide: 丸ではなく四角をふんわりぼかして切り取る(ツリーまで入れたいとき)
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
    if page.width > page.height:
        kind += "_yoko"
    out = ROOT / "postcard"
    out.mkdir(exist_ok=True)
    page.save(out / f"postcard_{name}_{kind}.pdf", resolution=DPI, quality=92)
    page.resize((page.width // 3, page.height // 3), Image.LANCZOS).save(out / f"postcard_{name}_{kind}.jpg", quality=88)
    page.resize((round(page.width * 200 / DPI), round(page.height * 200 / DPI)), Image.LANCZOS).save(
        ROOT / "check" / f"postcard_{name}_{kind}.png")
    print(f"done: postcard_{name}_{kind}.pdf")


def soft_rect(size, feather):
    w, h = size
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).rectangle((feather, feather, w - feather, h - feather), fill=255)
    return m.filter(ImageFilter.GaussianBlur(feather / 1.5))


def main(src, name, box, right=False, wide=False, short=False):
    art = Image.open(src).convert("RGB")
    a = np.asarray(art).astype(int)
    m = a.min(axis=2, keepdims=True)
    t = np.clip((m - 222) / 16, 0, 1)  # 紙のうすい色・ざらつきを、なめらかに白へ
    a = np.clip(a + (255 - a) * t, 0, 255).astype(np.uint8)
    art = Image.fromarray(a)
    dark = a.min(axis=2) < 220  # 紙のうすい模様は数に入れない
    rows = np.nonzero(dark.sum(axis=1) > dark.shape[1] * 0.01)[0]
    cols = np.nonzero(dark.sum(axis=0) > dark.shape[0] * 0.01)[0]
    full_art = art.crop((cols.min(), rows.min(), cols.max() + 1, rows.max() + 1))  # まわりの白を切る
    # 四角いふちが見えないよう、まわりをふんわり白にとかす
    fw, fh = full_art.size
    f = round(min(fw, fh) * 0.04)
    edge = Image.new("L", (fw, fh), 0)
    ImageDraw.Draw(edge).rectangle((f, f, fw - f, fh - f), fill=255)
    edge = edge.filter(ImageFilter.GaussianBlur(f / 1.5))
    full_art = Image.composite(full_art, Image.new("RGB", (fw, fh), "white"), edge)

    yoko = full_art.width > full_art.height
    pw, ph = (PH, PW) if yoko else (PW, PH)
    # 横は、縦と同じくらい豪華に見えるように絵を大きく(上下の余白を少なめに、文字は絵のすぐ下)
    max_w, max_h, fs, gap, off = (136, 79, 10, 12, 0) if yoko else (84, 118, 12, 17, 2)
    if short and not yoko:  # 縦に長い絵は、カードスタンドに文字が隠れないように絵を少し小さくする
        max_h = 104

    # full
    page = Image.new("RGB", (pw, ph), "white")
    w = round(max_w * MM)
    h = round(full_art.height * w / full_art.width)
    if h > max_h * MM:
        h = round(max_h * MM)
        w = round(full_art.width * h / full_art.height)
    if full_art.width < w * 0.9:
        print(f"注意: 元絵が小さい(幅 {full_art.width}px、{DPI}dpiでは {w}px ほしい)。少しやわらかい仕上がりになる")
    big = full_art.resize((w, h), Image.LANCZOS)
    block = h + round(gap * MM)  # 絵と文字
    y = (ph - block) // 2
    page.paste(big, ((pw - w) // 2, y))
    d = ImageDraw.Draw(page)
    d.text((pw / 2, y + h + off * MM), "Merry Christmas", font=ImageFont.truetype(str(FONT), round(fs * MM)),
           fill=RED, anchor="ma")
    save(page, name, "full")

    # letter
    crop = art.crop(box)
    cw = round(((68 if wide else 62) if yoko else 46) * MM)
    ch = round(crop.height * cw / crop.width)
    crop = crop.resize((cw, ch), Image.LANCZOS)
    mask = (soft_rect if wide else soft_oval)(crop.size, round(min(cw, ch) * (0.06 if wide else 0.12)))
    page = Image.new("RGB", (pw, ph), "white")
    x, y = round(6 * MM), ph - ch - round((7 if yoko else 10) * MM)
    if right:
        x = pw - cw - round(6 * MM)
    page.paste(crop, (x, y), mask)
    save(page, name, "letter")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], tuple(int(v) for v in sys.argv[3].split(",")),
         "right" in sys.argv[4:], "wide" in sys.argv[4:], "short" in sys.argv[4:])
