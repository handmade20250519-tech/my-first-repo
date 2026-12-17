"""2027年カレンダー(犬)の minne 出品画像(2000×2000)を作る。
使い方: python3 make_calendar_listing.py
出力: listing_calendar2027_dogs_1.jpg 〜 _4.jpg"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

import make_listing_extra as ex
from make_calendar import OUT as CAL

ROOT = Path(__file__).parent
S = ex.S
RED = (160, 50, 40)
MONTHS = [
    ("ベドリントン・テリア", "ひつじ年。どっちが羊?"),
    ("柴犬", "鬼の役は、やりません。"),
    ("狆(ちん)", "わたしも、おひなさま。"),
    ("日本スピッツ", "桜吹雪、あびてます。"),
    ("チワワ", "空に、でっかい魚がいる！"),
    ("トイプードル", "雨の日の散歩は、また今度。"),
    ("ラブラドール・レトリーバー", "ねがいごと、もうすぐかないそう。"),
    ("フレンチ・ブルドッグ", "ひんやりマットから、うごけません。"),
    ("ワイヤーヘアード・ダックスフンド", "おだんご、ひとつだけ……。"),
    ("ポメラニアン", "かぼちゃのまま、固まりました。"),
    ("ウェルシュ・コーギー", "落ち葉のなかから、こんにちは。"),
    ("ゴールデン・レトリーバー", "サンタさん、これにもプレゼントお願いします。"),
]


def page(n, h):
    name = "cal2027_00_cover" if n == 0 else f"cal2027_{n:02d}"
    im = Image.open(CAL / f"{name}.png").convert("RGB")
    return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)


def put(c, im, x, y, blur=14, off=7):
    im = im.convert("RGBA")
    sh = Image.new("RGBA", c.size, (0, 0, 0, 0))
    sh.paste((60, 45, 30, 80), (x + off, y + off * 2), im.getchannel("A"))
    c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))
    c.alpha_composite(im, (x, y))


def base():
    c = Image.new("RGBA", (S, S), ex.BG + (255,))
    return c, ImageDraw.Draw(c)


def badge():
    w, h = 600, 200
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((4, 4, w - 4, h - 4), radius=40, fill=(255, 255, 255, 235), outline=(178, 60, 50), width=8)
    d.text((w / 2, 72), "ダウンロード商品", font=ex.f(64), fill=(178, 60, 50), anchor="mm")
    d.text((w / 2, 145), "紙のカレンダーはお届けしません", font=ex.f(36), fill=ex.INK, anchor="mm")
    return im


def save(c, n):
    out = ROOT / f"listing_calendar2027_dogs_{n}.jpg"
    c.convert("RGB").save(out, quality=90)
    print("done:", out.name)


def img1():
    """1枚目: 表紙と1か月のページを重ねて見せる。右下はハートボタン用に空ける"""
    c, d = base()
    back = page(11, 1260)
    put(c, back, 1010, 330, blur=16, off=8)
    front = page(0, 1400)
    put(c, front, 140, 260, blur=18, off=9)
    c.alpha_composite(badge(), (60, 22))
    d.text((S - 70, 60), "2027", font=ex.f(150), fill=RED, anchor="ra")
    d.text((S - 70, 230), "壁かけカレンダー", font=ex.f(60), fill=ex.INK, anchor="ra")
    d.text((110, S - 225), "うちの子あるある カレンダー 犬12種", font=ex.f(80), fill=ex.INK)
    d.text((110, S - 120), "A4・印刷して飾る用のデータ(13ページ)", font=ex.f(58), fill=RED)
    save(c, 1)


def img2():
    """2枚目: 12か月を一覧で"""
    c, d = base()
    d.text((S / 2, 120), "12か月、12犬種", font=ex.f(100), fill=ex.INK, anchor="mm")
    d.text((S / 2, 235), "季節の行事と「うちの子あるある」を1か月に1枚", font=ex.f(52), fill=ex.INK, anchor="mm")
    cols, h = 6, 420
    w = round(h * 2480 / 3508)
    gx = (S - 120) / cols
    for i in range(12):
        r, col = divmod(i, cols)
        im = page(i + 1, h)
        x = round(60 + col * gx + (gx - w) / 2)
        y = 420 + r * (h + 330)
        put(c, im, x, y, blur=8, off=4)
        cx = x + w / 2
        d.text((cx, y + h + 60), f"{i + 1}月", font=ex.f(52), fill=RED, anchor="mm")
        nm = MONTHS[i][0].replace("(ちん)", "")
        fz = 40
        while ex.f(fz).getlength(nm) > gx - 16:
            fz -= 2
        d.text((cx, y + h + 125), nm, font=ex.f(fz), fill=ex.INK, anchor="mm")
    save(c, 2)


def img3():
    """3枚目: 1か月のページを大きく+ポイント"""
    c, d = base()
    im = page(6, 1700)
    put(c, im, 90, 150, blur=18, off=9)
    x = 90 + im.width + 90
    d.text((x, 150), "使いやすさのポイント", font=ex.f(58), fill=RED)
    pts = [
        ("A4たて", "210×297mm"),
        ("月曜はじまり", "土曜は青・日曜祝日は赤"),
        ("2027年の祝日入り", "振替休日もふくむ"),
        ("季節の行事入り", "節分・七夕・十五夜など"),
        ("予定が書きこめる", "1日ずつ大きな枠"),
        ("表紙つき", "2027年1月〜12月・全13ページ"),
    ]
    y = 300
    for t, s in pts:
        d.ellipse((x, y + 16, x + 30, y + 46), fill=RED)
        d.text((x + 52, y), t, font=ex.f(58), fill=ex.INK)
        d.text((x + 52, y + 82), s, font=ex.f(40), fill=ex.INK)
        y += 230
    save(c, 3)


def img4():
    """4枚目: 月ごとの犬種とひとこと"""
    c, d = base()
    d.text((S / 2, 120), "収録している月と犬種", font=ex.f(96), fill=ex.INK, anchor="mm")
    d.text((S / 2, 230), "絵の下に、その月の「ひとこと」が入ります", font=ex.f(50), fill=ex.INK, anchor="mm")
    y, lh = 340, 136
    for i, (nm, cap) in enumerate(MONTHS):
        d.text((380, y), f"{i + 1}月", font=ex.f(54), fill=RED, anchor="ra")
        d.text((440, y), nm, font=ex.f(54), fill=ex.INK)
        d.text((440, y + 68), f"「{cap}」", font=ex.f(38), fill=(120, 105, 98))
        y += lh
    save(c, 4)


if __name__ == "__main__":
    img1()
    img2()
    img3()
    img4()
