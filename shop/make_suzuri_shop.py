"""SUZURIのショップのアイコン(1000×1000)とヘッダー(1500×500)を、ステッカーと同じ絵で作る。
python3 shop/make_suzuri_shop.py  → shop/suzuri_shop/
先に make_suzuri_all.py で shop/suzuri/〇〇_suzuri.png を作っておく。"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).parent
SRC = HERE / "suzuri"
OUT = HERE / "suzuri_shop"
BG = (244, 239, 230)  # minneのアイコン・カバーと同じ生成り色
INK = (105, 90, 80)
FONT = HERE / "fonts" / "Yomogi-Regular.ttf"


def art(key, h):
    im = Image.open(SRC / f"{key}_suzuri.png").convert("RGBA")
    a = np.asarray(im)[:, :, 3]
    ys, xs = np.nonzero(a > 8)
    im = im.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
    w = round(im.width * h / im.height)
    return im.convert("RGBa").resize((w, h), Image.LANCZOS).convert("RGBA")


def paste_row(c, items, y_bottom):
    for im, cx in items:
        c.alpha_composite(im, (round(cx - im.width / 2), y_bottom - im.height))


def icon():
    c = Image.new("RGBA", (1000, 1000), BG + (255,))
    # 小さく表示されても顔がわかるように、上半身を大きく入れて、下は切る
    a, b = art("toypoodle", 1000), art("chatora", 1100)
    paste_row(c, [(a, 300), (b, 715)], 1000 + 330)
    c.convert("RGB").save(OUT / "suzuri_icon.jpg", quality=92)
    # 丸く切ったときの見え方
    m = Image.new("L", (1000, 1000), 0)
    ImageDraw.Draw(m).ellipse((0, 0, 999, 999), fill=255)
    p = Image.new("RGB", (1000 + 40 + 120, 1000), "white")
    p.paste(c.convert("RGB"), (0, 0), m)
    s = c.convert("RGB").resize((120, 120), Image.LANCZOS)
    p.paste(s, (1040, 440), m.resize((120, 120)))
    p.save(OUT / "suzuri_icon_preview.png")


def header(text=True):
    W, H = 1500, 500
    c = Image.new("RGBA", (W, H), BG + (255,))
    def group(specs, x0, x1, gap=18):
        ims = [art(k, h) for k, h in specs]
        tot = sum(i.width for i in ims) + gap * (len(ims) - 1)
        k = min(1, (x1 - x0) / tot)
        ims = [i.resize((round(i.width * k), round(i.height * k)), Image.LANCZOS) for i in ims]
        tot = sum(i.width for i in ims) + gap * (len(ims) - 1)
        x = x0 + ((x1 - x0) - tot) / 2
        out = []
        for i in ims:
            out.append((i, x + i.width / 2)); x += i.width + gap
        return out
    left = group([("toypoodle", 330), ("chatora", 310), ("dachshundlong", 330)], 30, 490)
    right = group([("mameshiba", 330), ("mike", 270), ("pomeranian", 300)], 1010, 1470)
    paste_row(c, left + right, 440)
    if text:
        d = ImageDraw.Draw(c)
        f1 = ImageFont.truetype(str(FONT), 54)
        f2 = ImageFont.truetype(str(FONT), 92)
        for dx, dy in [(0, 0), (1, 0), (0, 1)]:  # 細い線を少しだけ太く
            d.text((W / 2 + dx, 205 + dy), "世界一かわいいのは", font=f1, fill=INK, anchor="ms")
            d.text((W / 2 + dx, 325 + dy), "うちの子", font=f2, fill=INK, anchor="ms")
    c.convert("RGB").save(OUT / ("suzuri_header.jpg" if text else "suzuri_header_notext.jpg"), quality=92)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    icon()
    header(True)
    header(False)
    print("done:", *sorted(p.name for p in OUT.iterdir()))
