"""2027年カレンダー第2弾「AIが いろんな素材でワンコを作ってみた。」の minne 出品画像(2000×2000)を作る。
使い方: python3 make_calendar_material_listing.py
出力: listing_calendar2027_material_1.jpg 〜 _5.jpg"""
from PIL import Image, ImageDraw

import make_listing_extra as ex
from make_calendar import OUT as CAL
from make_calendar_listing import RED, badge, base, put, ROOT, S
from make_calendar_material_all import PAGES, T
from make_calendar_material_cover import MAT

SUBC = (120, 105, 98)


def page(n, h):
    name = "cal2027m_00_cover" if n == 0 else f"cal2027m_{n:02d}"
    im = Image.open(CAL / f"{name}.png").convert("RGB")
    return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)


def save(c, n):
    out = ROOT / f"listing_calendar2027_material_{n}.jpg"
    c.convert("RGB").save(out, quality=90)
    print("done:", out.name)


def rounded(im, r):
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), radius=r, fill=255)
    im = im.convert("RGBA")
    im.putalpha(m)
    return im


def img1():
    """1枚目: 表紙と1か月のページを重ねる。右下はハートボタン用に空ける"""
    c, d = base()
    put(c, page(8, 1260), 1010, 330, blur=16, off=8)
    put(c, page(0, 1400), 140, 260, blur=18, off=9)
    c.alpha_composite(badge(), (60, 22))
    d.text((S - 70, 60), "2027", font=ex.f(150), fill=RED, anchor="ra")
    d.text((S - 70, 230), "壁かけカレンダー", font=ex.f(60), fill=ex.INK, anchor="ra")
    d.text((110, S - 225), "AIが いろんな素材でワンコを作ってみた。", font=ex.f(74), fill=ex.INK)
    d.text((110, S - 120), "A4・印刷して飾る用のデータ(13ページ)", font=ex.f(58), fill=RED)
    save(c, 1)


def img2():
    """2枚目: 12か月の絵と素材"""
    c, d = base()
    d.text((S / 2, 120), "12か月、12犬種、12の素材", font=ex.f(96), fill=ex.INK, anchor="mm")
    d.text((S / 2, 232), "雪・和菓子・かき氷・かぼちゃ……季節の素材でできたワンコ", font=ex.f(48), fill=ex.INK, anchor="mm")
    cols, gap = 3, 30
    h = (S - 310 - 50 - gap * 3) // 4
    w = h * 4 // 3
    left = (S - (cols * w + gap * (cols - 1))) // 2
    for i, p in enumerate(PAGES):
        r, col = divmod(i, cols)
        x, y = left + col * (w + gap), 310 + r * (h + gap)
        a = Image.open(T + p[1]).convert("RGB")
        s = max(w / a.width, h / a.height)
        a = a.resize((round(a.width * s), round(a.height * s)), Image.LANCZOS)
        l, t = (a.width - w) // 2, (a.height - h) // 2
        put(c, rounded(a.crop((l, t, l + w, t + h)), 24), x, y, blur=8, off=4)
        lab = f"{i + 1}月 {MAT[i]}"
        lw = d.textlength(lab, font=ex.f(40))
        d.rounded_rectangle((x + 16, y + 16, x + 16 + lw + 40, y + 86), radius=35, fill=(255, 255, 255))
        d.text((x + 36, y + 51), lab, font=ex.f(40), fill=ex.INK, anchor="lm")
    save(c, 2)


def img3():
    """3枚目: 素材のアップ(4つ)"""
    c, d = base()
    d.text((S / 2, 120), "近くで見ると、素材そのもの", font=ex.f(92), fill=ex.INK, anchor="mm")
    d.text((S / 2, 228), "写真のようにリアルな、AIならではの絵です", font=ex.f(48), fill=ex.INK, anchor="mm")
    picks = [(7, (560, 280, 1440, 940)), (10, (620, 360, 1420, 960)),
             (5, (560, 300, 1460, 975)), (11, (480, 300, 1180, 825))]
    w, h = 900, 680
    for k, (i, box) in enumerate(picks):
        a = Image.open(T + PAGES[i][1]).convert("RGB").crop(box).resize((w, h), Image.LANCZOS)
        x, y = 70 + (k % 2) * (w + 60), 330 + (k // 2) * (h + 150)
        put(c, rounded(a, 28), x, y, blur=10, off=5)
        lab = f"{i + 1}月  {PAGES[i][3].replace(' ・ ', ' × ')}"
        fz = 42
        while ex.f(fz).getlength(lab) > w - 10:
            fz -= 2
        d.text((x + w / 2, y + h + 62), lab, font=ex.f(fz), fill=ex.INK, anchor="mm")
    save(c, 3)


def img4():
    """4枚目: 1か月のページを大きく+ポイント"""
    c, d = base()
    im = page(10, 1700)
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
    save(c, 4)


def img5():
    """5枚目: 月ごとの犬種・素材とひとこと"""
    c, d = base()
    d.text((S / 2, 120), "収録している月と犬種", font=ex.f(96), fill=ex.INK, anchor="mm")
    d.text((S / 2, 230), "絵の下に、その月の「ひとこと」が入ります", font=ex.f(50), fill=ex.INK, anchor="mm")
    y, lh = 340, 136
    for i, p in enumerate(PAGES):
        nm, mat = p[3].split(" ・ ")
        d.text((330, y), f"{i + 1}月", font=ex.f(54), fill=RED, anchor="ra")
        d.text((390, y), nm, font=ex.f(54), fill=ex.INK)
        d.text((390 + d.textlength(nm, font=ex.f(54)) + 30, y + 12), f"× {mat}", font=ex.f(42), fill=RED)
        d.text((390, y + 68), f"「{p[2]}」", font=ex.f(38), fill=SUBC)
        y += lh
    save(c, 5)


if __name__ == "__main__":
    img1()
    img2()
    img3()
    img4()
    img5()
