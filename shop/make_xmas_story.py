"""イブの朝のストーリーズ画像(1080x1920)。犬版と猫版。下にリンクスタンプを置く空きをつくる。
使い方: python3 make_xmas_story.py  → story_xmas_eve_dogs.jpg / story_xmas_eve_cats.jpg"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).parent
W, H = 1080, 1920
FONT = str(HERE / "fonts/Yomogi-Regular.ttf")
PAPER = (250, 247, 240)
BROWN = (70, 50, 40)
SUBC = (130, 112, 100)
RED = (165, 40, 40)
GREEN = (50, 105, 70)
SETS = {
    "dogs": ("犬51種", "800円", GREEN, ["bernese", "frenchbulldog", "golden", "shiba", "corgi", "toypoodle"]),
    "cats": ("猫23種", "500円", RED, ["kijishiro", "chatora", "hachiware", "kuroneko", "mike", "scottish"]),
}


def f(size):
    return ImageFont.truetype(FONT, size)


def text(d, s, size, y, fill=BROWN):
    w = d.textlength(s, font=f(size))
    d.text(((W - w) / 2, y), s, font=f(size), fill=fill)


def tile(name, w, h):
    a = Image.open(HERE / f"../templates/xmas/{name}_xmas.jpg").convert("RGB")
    a = a.crop((a.width * 0.1, a.height * 0.1, a.width * 0.9, a.height * 0.9))
    s = max(w / a.width, h / a.height)
    a = a.resize((round(a.width * s), round(a.height * s)), Image.LANCZOS)
    l, t = (a.width - w) // 2, (a.height - h) // 2
    return a.crop((l, t, l + w, t + h))


def story(kind):
    lab, price, col, names = SETS[kind]
    c = Image.new("RGBA", (W, H), PAPER + (255,))
    d = ImageDraw.Draw(c)
    text(d, "12月24日", 56, 270, fill=SUBC)
    text(d, "今夜はクリスマスイブ", 92, 350, fill=RED)
    text(d, "今から印刷しても、まだ間に合います", 54, 480)
    # カード6枚(3列×2段)
    gap, tw, th = 24, 320, 320
    x0 = (W - tw * 3 - gap * 2) // 2
    top = 620
    for i, n in enumerate(names):
        r, k = divmod(i, 3)
        x, y = x0 + k * (tw + gap), top + r * (th + gap)
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle((x + 6, y + 10, x + tw + 6, y + th + 10), radius=24, fill=(60, 45, 30, 70))
        c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
        m = Image.new("L", (tw, th), 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, tw - 1, th - 1), radius=24, fill=255)
        c.paste(tile(n, tw, th), (x, y), m)
    y = top + 2 * th + gap + 50
    s = f"クリスマスカード {lab}まとめ {price}"
    fz = 58
    while d.textlength(s, font=f(fz)) > W - 200:
        fz -= 2
    w = d.textlength(s, font=f(fz))
    d.rounded_rectangle(((W - w) / 2 - 40, y, (W + w) / 2 + 40, y + 100), radius=50, fill=col)
    d.text(((W - w) / 2, y + 50), s, font=f(fz), fill="white", anchor="lm")
    text(d, "はがきサイズ・ダウンロードしてすぐ印刷", 42, y + 125, fill=SUBC)
    # この下(約 y1500〜1680)はリンクスタンプを置く場所としてあける
    text(d, "▼ 下のリンクから商品ページへ", 46, y + 230, fill=BROWN)
    out = HERE / f"story_xmas_eve_{kind}.jpg"
    c.convert("RGB").save(out, quality=92)
    print("done:", out.name, "price bottom:", y + 170)


if __name__ == "__main__":
    for k in SETS:
        story(k)
