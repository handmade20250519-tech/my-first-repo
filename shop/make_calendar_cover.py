"""うちの子あるある 2027年カレンダー(犬)の表紙を作る。12か月の絵を並べる。
使い方: python3 make_calendar_cover.py
出力: calendar/cal2027_00_cover.png と .pdf"""
from PIL import Image, ImageDraw

from make_calendar import (CORM, CREDIT, INK, KLEE, LINE, LNUM, OUT, PAPER, SUB, W, H, YEAR, font)

T = "../templates/"
ARTS = [
    "calendar/bedlington_01.jpg", "calendar/shiba_02.jpg", "calendar/chin_03.jpg",
    "calendar/spitz_04.jpg", "calendar/chihuahua_05.jpg", "calendar/toypoodle_06.jpg",
    "calendar/labrador_07.jpg", "calendar/frenchbulldog_08.jpg", "calendar/wire_09.jpg",
    "calendar/pomeranian_10.jpg", "calendar/corgi_11.jpg", "xmas/golden_xmas.jpg",
]


def tile(path, w, h):
    a = Image.open(T + path).convert("RGB")
    # 絵のまわりの白いぼかしを切り落としてから、4:3 にそろえる
    cx, cy = a.width * 0.09, a.height * 0.09
    a = a.crop((cx, cy, a.width - cx, a.height - cy))
    s = max(w / a.width, h / a.height)
    a = a.resize((round(a.width * s), round(a.height * s)), Image.LANCZOS)
    l, t = (a.width - w) // 2, (a.height - h) // 2
    return a.crop((l, t, l + w, t + h))


def cover():
    im = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(im)

    d.text((W // 2, 470), str(YEAR), font=font(CORM, 380, 600), fill=INK, anchor="ms", features=LNUM)
    cal = font(CORM, 96, 500)
    word = "CALENDAR"
    sp = 34
    tw = sum(d.textlength(c, font=cal) for c in word) + sp * (len(word) - 1)
    x = (W - tw) / 2
    for c in word:
        d.text((x, 610), c, font=cal, fill=SUB, anchor="ls")
        x += d.textlength(c, font=cal) + sp
    d.text((W // 2, 810), "うちの子あるある カレンダー", font=font(KLEE, 112), fill=INK, anchor="ms")
    d.text((W // 2, 920), "わんこ編  ・  12か月 12犬種", font=font(KLEE, 60), fill=SUB, anchor="ms")

    # 12か月の絵(3列×4段)
    gap = 44
    tw_ = (W - 140 * 2 - gap * 2) // 3
    th = tw_ * 3 // 4
    top = 1050
    nf = font(CORM, 64, 600)
    for i, p in enumerate(ARTS):
        r, c = divmod(i, 3)
        x = 140 + c * (tw_ + gap)
        y = top + r * (th + gap)
        t = tile(p, tw_, th)
        m = Image.new("L", t.size, 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, tw_ - 1, th - 1), radius=28, fill=255)
        im.paste(t, (x, y), m)
        d.rounded_rectangle((x, y, x + tw_ - 1, y + th - 1), radius=28, outline=LINE, width=3)
        # 月の番号
        d.ellipse((x + 22, y + 22, x + 122, y + 122), fill=PAPER)
        d.text((x + 72, y + 94), str(i + 1), font=nf, fill=INK, anchor="ms", features=LNUM)

    d.text((W - 140, H - 110), CREDIT, font=font(KLEE, 32), fill=SUB, anchor="rs")

    OUT.mkdir(exist_ok=True)
    out = OUT / f"cal{YEAR}_00_cover.png"
    im.save(out)
    im.save(out.with_suffix(".pdf"), resolution=300)
    print("done:", out.name, "bottom of grid:", top + 4 * th + 3 * gap)


if __name__ == "__main__":
    cover()
