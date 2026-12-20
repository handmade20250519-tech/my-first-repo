"""2027年カレンダー(猫・水彩画風)を作る: 12か月 → 表紙 → まとめPDF → ZIP。
使い方: python3 make_calendar_cat_all.py"""
import io
import zipfile

from PIL import Image, ImageDraw
from pypdf import PdfReader, PdfWriter

import make_calendar as mc
from make_calendar import (CORM, CREDIT, INK, KLEE, LINE, LNUM, OUT, PAPER, SUB, W, H, YEAR, font)
from make_calendar_cover import tile

T = "../templates/"
TAG = "c"
PAGES = [
    (1, "calendar_cat/mike_01.jpg", "鏡もちより、まるいです。", "三毛猫"),
    (2, "calendar_cat/kuroneko_02.jpg", "豆まきの豆は、ころがすものです。", "黒猫"),
    (3, "calendar_cat/ragdoll_03.jpg", "いちばんいい段、いただきました。", "ラグドール"),
    (4, "calendar_cat/chatora_04.jpg", "花びら、つかまえた(つもり)。", "茶トラ"),
    (5, "calendar_cat/sabatora_05.jpg", "かぶとより、箱がいい。", "サバトラ"),
    (6, "calendar_cat/russianblue_06.jpg", "雨つぶ、ぜんぶ見はってます。", "ロシアンブルー"),
    (7, "calendar_cat/americanshorthair_07.jpg", "ねがいごと、ちょいちょい。", "アメリカンショートヘア"),
    (8, "calendar_cat/whitecat_08.jpg", "扇風機の前、ゆずりません。", "白猫"),
    (9, "calendar_cat/scottish_09.jpg", "お月見は、この座り方で。", "スコティッシュフォールド"),
    (10, "calendar_cat/munchkin_10.jpg", "おかしより、このバケツ。", "マンチカン"),
    (11, "calendar_cat/kijitora_11.jpg", "こたつ、出してくれてありがとう。", "キジトラ"),
    (12, "calendar_cat/hachiware_12.jpg", "いちばんのプレゼントは、わたしです。", "ハチワレ"),
]


def cover():
    im = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(im)
    d.text((W // 2, 470), str(YEAR), font=font(CORM, 380, 600), fill=INK, anchor="ms", features=LNUM)
    cal = font(CORM, 96, 500)
    word, sp = "CALENDAR", 34
    tw = sum(d.textlength(c, font=cal) for c in word) + sp * (len(word) - 1)
    x = (W - tw) / 2
    for c in word:
        d.text((x, 610), c, font=cal, fill=SUB, anchor="ls")
        x += d.textlength(c, font=cal) + sp
    d.text((W // 2, 810), "うちの子あるある カレンダー", font=font(KLEE, 112), fill=INK, anchor="ms")
    d.text((W // 2, 920), "にゃんこ編  ・  12か月 12にゃん", font=font(KLEE, 60), fill=SUB, anchor="ms")
    gap = 44
    tw_ = (W - 140 * 2 - gap * 2) // 3
    th = tw_ * 3 // 4
    top = 1050
    nf = font(CORM, 64, 600)
    for i, (_, p, _, _) in enumerate(PAGES):
        r, c = divmod(i, 3)
        x = 140 + c * (tw_ + gap)
        y = top + r * (th + gap)
        t = tile(p, tw_, th)
        m = Image.new("L", t.size, 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, tw_ - 1, th - 1), radius=28, fill=255)
        im.paste(t, (x, y), m)
        d.rounded_rectangle((x, y, x + tw_ - 1, y + th - 1), radius=28, outline=LINE, width=3)
        d.ellipse((x + 22, y + 22, x + 122, y + 122), fill=PAPER)
        d.text((x + 72, y + 94), str(i + 1), font=nf, fill=INK, anchor="ms", features=LNUM)
    d.text((W - 140, H - 110), CREDIT, font=font(KLEE, 32), fill=SUB, anchor="rs")
    out = OUT / f"cal{YEAR}{TAG}_00_cover.png"
    im.save(out)
    print("cover bottom:", top + 4 * th + 3 * gap, "H:", H)


def book():
    names = [f"cal{YEAR}{TAG}_00_cover"] + [f"cal{YEAR}{TAG}_{m:02d}" for m in range(1, 13)]
    ims = [Image.open(OUT / f"{n}.png").convert("RGB") for n in names]
    buf = io.BytesIO()
    ims[0].save(buf, "PDF", save_all=True, append_images=ims[1:], resolution=300, quality=92)
    r = PdfReader(io.BytesIO(buf.getvalue()))
    w = PdfWriter()
    for i, p in enumerate(r.pages):
        w.add_page(p)
        w.add_outline_item("表紙" if i == 0 else f"{i}月", i)
    pdf = OUT / f"uchinoko_calendar{YEAR}_cats.pdf"
    w.write(pdf)
    zp = pdf.with_suffix(".zip")
    with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(pdf, pdf.name)
    print("done:", zp.name, f"{zp.stat().st_size / 1e6:.1f}MB")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for m, art, cap, breed in PAGES:
        mc.page(m, T + art, cap, breed, tag=TAG)
    cover()
    book()
