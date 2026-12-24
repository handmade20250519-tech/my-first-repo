"""オーダー商品(印刷してお届け)の商品画像 2〜4枚目。2000x2000。
2: お届けするもの / 3: ご注文の流れ / 4: 写真の選び方"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps
from make_listing_extra import BG, INK, RED, S

ROOT = Path(__file__).parent
D = ROOT / "order_samples/caleb"
KLEE = str(ROOT / "fonts/KleeOne-SemiBold.ttf")
GREEN = (70, 120, 80)


def f(n):
    return ImageFont.truetype(KLEE, n)


def ctext(d, y, s, font, fill=INK, cx=S // 2):
    d.text((cx - d.textlength(s, font=font) / 2, y), s, font=font, fill=fill)


def card(path, w, angle):
    im = Image.open(path).convert("RGB")
    im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im = ImageOps.expand(im, 1, fill=(225, 220, 212)).convert("RGBA")
    pad = 60
    base = Image.new("RGBA", (im.width + pad * 2, im.height + pad * 2), (0, 0, 0, 0))
    sh = Image.new("RGBA", base.size, (0, 0, 0, 0))
    sh.paste((60, 45, 30, 80), (pad + 8, pad + 12, pad + im.width + 8, pad + im.height + 12))
    base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    base.alpha_composite(im, (pad, pad))
    return base.rotate(angle, resample=Image.BICUBIC, expand=True)


def put(c, im, cx, cy):
    c.alpha_composite(im, (cx - im.width // 2, cy - im.height // 2))


def contents():
    c = Image.new("RGBA", (S, S), BG + (255,))
    d = ImageDraw.Draw(c)
    ctext(d, 110, "お届けするもの", f(120))
    ctext(d, 280, "写真用紙に、ていねいに印刷してお届けします", f(56))
    full, letter = D / "render/pc_full.png", D / "render/pc_letter.png"
    for dx, ang in ((-190, 9), (190, -9), (0, 0)):
        put(c, card(full, 540, ang), 640 + dx, 1000)
    for dx, ang in ((-70, 5), (70, -4)):
        put(c, card(letter, 440, ang), 1500 + dx, 1000)
    d = ImageDraw.Draw(c)
    ctext(d, 1470, "絵いっぱい 3枚", f(64), cx=640)
    ctext(d, 1470, "手紙用 2枚", f(64), cx=1500)
    ctext(d, 1560, "名前入り", f(46), cx=640)
    ctext(d, 1560, "余白にメッセージを書けます", f(46), cx=1500)
    ctext(d, 1660, "はがきの大きさ(100×148mm)・写真用紙", f(52))
    ctext(d, 1750, "お名前は英字かひらがなで入れられます", f(52))
    ctext(d, 1840, "データだけ(画像でお届け)もお選びいただけます", f(52), fill=RED)
    return c


def flow():
    c = Image.new("RGBA", (S, S), BG + (255,))
    d = ImageDraw.Draw(c)
    ctext(d, 110, "ご注文の流れ", f(120))
    ctext(d, 280, "下絵を見てから、ご購入いただけます", f(64), fill=RED)
    steps = [
        ("「質問」から写真を送る", "写真2〜3枚と、その子の「あるある」を教えてください"),
        ("下絵が届く", "3〜5日ほどで、見本の文字が入った下絵をお送りします"),
        ("1回まで描き直し", "毛色や耳の形など、直したいところを教えてください"),
        ("気に入ったら、ご購入", "お気に召さなければ、お代はいりません"),
        ("お届け", "印刷は購入から3日ほどで発送、データはメッセージでお送りします"),
    ]
    y = 470
    for i, (h, sub) in enumerate(steps, 1):
        d.ellipse((170, y, 310, y + 140), fill=RED)
        ctext(d, y + 18, str(i), f(90), fill=(255, 255, 255), cx=240)
        d.text((370, y + 4), h, font=f(72), fill=INK)
        d.text((372, y + 96), sub, font=f(50), fill=INK)
        assert 372 + d.textlength(sub, font=f(50)) < S - 80, sub
        if i < len(steps):
            d.line((240, y + 150, 240, y + 270), fill=(200, 170, 160), width=8)
        y += 280
    return c


def photos():
    c = Image.new("RGBA", (S, S), BG + (255,))
    d = ImageDraw.Draw(c)
    ctext(d, 110, "写真の選び方", f(120))
    W, H = 560, 560
    items = [("photo_front_long.jpg", "顔がはっきり", True, 690), ("photo_side_long.jpg", "毛色と体がわかる", True, 520),
             ("photo_trimmed_blurry.jpg", "ぶれている・暗い", False, None)]
    for k, (name, cap, ok, cx_crop) in enumerate(items):
        im = Image.open(D / name).convert("RGB")
        if cx_crop:
            w, h = im.size
            x0 = max(0, min(w - h, cx_crop - h // 2))
            im = im.crop((x0, 0, x0 + h, h))
        im = ImageOps.fit(im, (W, H), Image.LANCZOS)
        x = 110 + k * (W + 75)
        y = 380
        c.paste(im, (x, y))
        col = GREEN if ok else RED
        d.rectangle((x, y, x + W, y + H), outline=col, width=10)
        mark = "○" if ok else "×"
        d.ellipse((x + 20, y + 20, x + 140, y + 140), fill=col)
        ctext(d, y + 22, mark, f(96), fill=(255, 255, 255), cx=x + 80)
        ctext(d, y + H + 30, cap, f(56), fill=col, cx=x + W // 2)
    tips = [
        "・明るい場所で、ピントの合った写真",
        "・顔の写真と、全身の写真があると似せやすくなります",
        "・フィルターや加工のない写真(毛色が変わって見えるため)",
        "・ご自身で撮った写真で、人の顔が写っていないもの",
        "・ポーズは写真と同じでなくても大丈夫。言葉で教えてください",
    ]
    y = 1120
    for t in tips:
        d.text((150, y), t, font=f(56), fill=INK)
        y += 120
    return c


if __name__ == "__main__":
    for n, fn in ((2, contents), (3, flow), (4, photos)):
        out = ROOT / f"listing_order_{n}.jpg"
        fn().convert("RGB").save(out, quality=92)
        print(out)
