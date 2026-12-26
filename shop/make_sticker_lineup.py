"""minneでSUZURIのステッカーを紹介する画像(2000x2000)。
犬/猫それぞれ、表紙1枚(人気の子を大きめに)+一覧(1枚に24種類まで)。
使い方: python3 make_sticker_lineup.py → listing_sticker_{dogs,cats}_N.jpg"""
import math
import re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from make_listing_extra import BG, INK, RED, S

HERE = Path(__file__).parent
KLEE = str(HERE / "fonts/KleeOne-SemiBold.ttf")
src = open(HERE / "make_suzuri_all.py").read()
i = src.index("BREEDS = {")
BREEDS = eval(src[i + 9:src.index("}", i) + 1])
CATS = ["mike", "kuroneko", "hachiware", "chatora", "kijitora", "sabatora", "kijishiro", "chashiro", "sabi", "whitecat",
        "scottish", "munchkin", "russianblue", "british", "americanshorthair", "norwegian", "mainecoon", "ragdoll",
        "siamese", "bengal", "abyssinian", "sphynx", "singapura"]
SKIP = {"minipinsolo"}
DOGS = [n for n in BREEDS if n not in CATS and n not in SKIP and not n.endswith("photo")]
COVER = {"dogs": ["toypoodle", "shiba", "wire", "pomeranian", "chihuahua", "frenchbulldog"],
         "cats": ["mike", "kuroneko", "hachiware", "chatora", "scottish", "munchkin"]}
LABEL = {"dogs": "犬", "cats": "猫"}


def f(n):
    return ImageFont.truetype(KLEE, n)


def ctext(d, y, s, size, fill=INK):
    while d.textlength(s, font=f(size)) > S - 120:
        size -= 2
    d.text(((S - d.textlength(s, font=f(size))) / 2, y), s, font=f(size), fill=fill)


def sticker(name, box):
    im = Image.open(HERE / "suzuri" / f"{name}_sticker.png").convert("RGBA")
    bb = im.getbbox()
    im = im.crop(bb)
    im.thumbnail((box, box), Image.LANCZOS)
    return im


def shadowed(c, im, cx, cy):
    a = im.split()[3]
    sh = Image.new("RGBA", im.size, (60, 45, 30, 0))
    sh.putalpha(a.point(lambda v: v * 0.25))
    from PIL import ImageFilter
    sh = sh.filter(ImageFilter.GaussianBlur(8))
    c.alpha_composite(sh, (cx - im.width // 2 + 6, cy - im.height // 2 + 10))
    c.alpha_composite(im, (cx - im.width // 2, cy - im.height // 2))


def header(d, kind, sub):
    ctext(d, 90, "世界一かわいいのは うちの子", 96)
    ctext(d, 230, f"ステッカー {LABEL[kind]}  {sub}", 64, RED)


def cover(kind, total):
    c = Image.new("RGBA", (S, S), BG + (255,))
    d = ImageDraw.Draw(c)
    header(d, kind, f"{total}種類")
    names = COVER[kind]
    for k, n in enumerate(names):
        col, row = k % 3, k // 3
        shadowed(c, sticker(n, 540), 380 + col * 620, 690 + row * 640)
    d = ImageDraw.Draw(c)
    d.rounded_rectangle((140, 1745, S - 140, 1865), 30, fill=RED)
    ctext(d, 1768, "SUZURIで販売中・このページでは購入できません", 60, BG)
    ctext(d, 1900, "1枚622円・墨絵風の絵はAIを使って仕上げています", 44)
    return c


def grid(kind, names, page, pages):
    c = Image.new("RGBA", (S, S), BG + (255,))
    d = ImageDraw.Draw(c)
    header(d, kind, f"いろいろな子({page}/{pages})" if pages > 1 else "全種類")
    cols = 6
    rows = math.ceil(len(names) / cols)
    cell_w, top = (S - 120) / cols, 360
    cell_h = (S - top - 80) / max(rows, 4)
    for k, n in enumerate(names):
        col, row = k % cols, k // cols
        shadowed(c, sticker(n, int(min(cell_w, cell_h) * 0.92)), int(60 + cell_w * (col + 0.5)), int(top + cell_h * (row + 0.5)))
    return c


def main():
    for kind, names in (("dogs", DOGS), ("cats", CATS)):
        cover(kind, len(names)).convert("RGB").save(HERE / f"listing_sticker_{kind}_1.jpg", quality=90)
        pages = math.ceil(len(names) / 24)
        per = math.ceil(len(names) / pages)
        chunks = [names[i:i + per] for i in range(0, len(names), per)]
        for p, ch in enumerate(chunks, 1):
            grid(kind, ch, p, len(chunks)).convert("RGB").save(HERE / f"listing_sticker_{kind}_{p + 1}.jpg", quality=90)
        print(kind, len(names), "images:", 1 + len(chunks))


if __name__ == "__main__":
    main()
