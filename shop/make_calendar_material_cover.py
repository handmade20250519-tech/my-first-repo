"""2027年カレンダー第2弾「AIが いろんな素材でワンコを作ってみた。」の表紙を作る。
使い方: python3 make_calendar_material_cover.py
出力: calendar/cal2027m_00_cover.png と .pdf"""
from PIL import Image, ImageDraw

from make_calendar import CORM, INK, KLEE, LINE, LNUM, OUT, PAPER, SUB, W, H, YEAR, font
from make_calendar_material_all import CREDIT, PAGES, T

MAT = ["雪", "練り切り", "絹糸", "桜", "ちりめん", "あじさい", "水", "かき氷", "すすき", "かぼちゃ", "紅葉", "灯り"]


def tile(path, w, h):
    a = Image.open(path).convert("RGB")
    s = max(w / a.width, h / a.height)
    a = a.resize((round(a.width * s), round(a.height * s)), Image.LANCZOS)
    l, t = (a.width - w) // 2, (a.height - h) // 2
    return a.crop((l, t, l + w, t + h))


def cover():
    im = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(im)
    d.text((W // 2, 450), str(YEAR), font=font(CORM, 360, 600), fill=INK, anchor="ms", features=LNUM)
    cal = font(CORM, 90, 500)
    word, sp = "CALENDAR", 34
    tw = sum(d.textlength(c, font=cal) for c in word) + sp * (len(word) - 1)
    x = (W - tw) / 2
    for c in word:
        d.text((x, 580), c, font=cal, fill=SUB, anchor="ls")
        x += d.textlength(c, font=cal) + sp
    d.text((W // 2, 770), "AIが いろんな素材で", font=font(KLEE, 112), fill=INK, anchor="ms")
    d.text((W // 2, 900), "ワンコを作ってみた。", font=font(KLEE, 112), fill=INK, anchor="ms")
    d.text((W // 2, 1000), "うちの子あるある  ・  12か月 12犬種", font=font(KLEE, 56), fill=SUB, anchor="ms")

    gap = 44
    tw_ = (W - 140 * 2 - gap * 2) // 3
    th = tw_ * 3 // 4
    top = 1090
    nf = font(CORM, 64, 600)
    lf = font(KLEE, 44)
    for i, p in enumerate(PAGES):
        r, c = divmod(i, 3)
        x = 140 + c * (tw_ + gap)
        y = top + r * (th + gap)
        t = tile(T + p[1], tw_, th)
        m = Image.new("L", t.size, 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, tw_ - 1, th - 1), radius=28, fill=255)
        im.paste(t, (x, y), m)
        d.rounded_rectangle((x, y, x + tw_ - 1, y + th - 1), radius=28, outline=LINE, width=3)
        d.ellipse((x + 22, y + 22, x + 122, y + 122), fill=PAPER)
        d.text((x + 72, y + 94), str(i + 1), font=nf, fill=INK, anchor="ms", features=LNUM)
        # 素材の名前(右下)
        lw = d.textlength(MAT[i], font=lf)
        bx1, by1 = x + tw_ - 20, y + th - 20
        d.rounded_rectangle((bx1 - lw - 44, by1 - 72, bx1, by1), radius=36, fill=PAPER)
        d.text((bx1 - 22, by1 - 36), MAT[i], font=lf, fill=INK, anchor="rm")

    d.text((W - 140, H - 110), CREDIT, font=font(KLEE, 32), fill=SUB, anchor="rs")
    out = OUT / f"cal{YEAR}m_00_cover.png"
    im.save(out)
    im.save(out.with_suffix(".pdf"), resolution=300)
    print("done:", out.name, "bottom of grid:", top + 4 * th + 3 * gap)


if __name__ == "__main__":
    cover()
