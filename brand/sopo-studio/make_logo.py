"""sopo-studio のロゴ(G案: söpö の点をハートに)を書き出す。
フォント: Fredoka / Zen Maru Gothic(どちらも SIL Open Font License。ロゴに使ってよい)
使い方: python3 make_logo.py → out/ に書き出す"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).parent
OUT = HERE / "out"
INK = (84, 62, 56, 255)
PINK = (236, 140, 152, 255)
CREAM = (252, 246, 240, 255)
TAG_PINK = (226, 120, 136, 255)
TAG_INK = (140, 112, 104, 255)
TAGLINE = [("きゃ〜かわいい！", TAG_PINK), ("を追求する店", TAG_INK)]


def fredoka(size, w):
    f = ImageFont.truetype(str(HERE / "fonts/Fredoka-Variable.ttf"), size)
    f.set_variation_by_axes([w, 100])
    return f


def maru(size):
    return ImageFont.truetype(str(HERE / "fonts/ZenMaruGothic-Medium.ttf"), size)


def heart(d, cx, cy, s, col):
    d.ellipse((cx - s, cy - s * .75, cx, cy + s * .25), fill=col)
    d.ellipse((cx, cy - s * .75, cx + s, cy + s * .25), fill=col)
    d.polygon([(cx - s * .97, cy - s * .1), (cx + s * .97, cy - s * .1), (cx, cy + s * 1.05)], fill=col)


def sopo(d, x, y, size, col=INK, hcol=PINK):
    """söpö を (x, y) から描いて、右端の x を返す"""
    f = fredoka(size, 600)
    gap = size * .06
    for c in "sopo":
        w = d.textlength(c, font=f)
        d.text((x, y), c, font=f, fill=col)
        if c == "o":
            for k in (-1, 1):
                heart(d, x + w / 2 + k * w * .2, y + size * .31, size * .1, hcol)
        x += w + gap
    return x - gap


def sopo_width(d, size):
    f = fredoka(size, 600)
    return sum(d.textlength(c, font=f) for c in "sopo") + size * .06 * 3


def spaced(d, x, y, s, f, col, sp):
    for c in s:
        d.text((x, y), c, font=f, fill=col)
        x += d.textlength(c, font=f) + sp


def spaced_w(d, s, f, sp):
    return sum(d.textlength(c, font=f) for c in s) + sp * (len(s) - 1)


def tagline(d, cx, y, size):
    f = maru(size)
    tot = sum(d.textlength(t, font=f) for t, _ in TAGLINE)
    x = cx - tot / 2
    for t, c in TAGLINE:
        d.text((x, y), t, font=f, fill=c)
        x += d.textlength(t, font=f)


def trim(im, pad):
    bb = im.getchannel("A").getbbox()
    im = im.crop(bb)
    out = Image.new("RGBA", (im.width + pad * 2, im.height + pad * 2), (0, 0, 0, 0))
    out.alpha_composite(im, (pad, pad))
    return out


def on_bg(im, bg=CREAM):
    b = Image.new("RGBA", im.size, bg)
    b.alpha_composite(im)
    return b.convert("RGB")


def main():
    OUT.mkdir(exist_ok=True)
    SS = 3
    # 1. たて(基本): söpö / studio / キャッチコピー
    W, H = 1600 * SS, 1100 * SS
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    size = 420 * SS
    sopo(d, (W - sopo_width(d, size)) / 2, 80 * SS, size)
    fs = fredoka(118 * SS, 500)
    sp = 46 * SS
    spaced(d, (W - spaced_w(d, "studio", fs, sp)) / 2, 640 * SS, "studio", fs, INK, sp)
    tagline(d, W / 2, 870 * SS, 84 * SS)
    logo = trim(im, 60 * SS)
    logo = logo.resize((logo.width // SS, logo.height // SS), Image.LANCZOS)
    logo.save(OUT / "sopo_logo_transparent.png")
    on_bg(logo).save(OUT / "sopo_logo.png")
    # ロゴだけ(キャッチコピーなし)
    im2 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d2 = ImageDraw.Draw(im2)
    sopo(d2, (W - sopo_width(d2, size)) / 2, 80 * SS, size)
    spaced(d2, (W - spaced_w(d2, "studio", fs, sp)) / 2, 640 * SS, "studio", fs, INK, sp)
    t = trim(im2, 60 * SS)
    t.resize((t.width // SS, t.height // SS), Image.LANCZOS).save(OUT / "sopo_logo_notag_transparent.png")

    # 2. よこ(お店の上のロゴ用): söpö studio を1行 + 下にキャッチコピー
    W, H = 2600 * SS, 700 * SS
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    size = 300 * SS
    fs = fredoka(150 * SS, 500)
    sp2 = 24 * SS
    total = sopo_width(d, size) + 50 * SS + spaced_w(d, "studio", fs, sp2)
    x = (W - total) / 2
    x = sopo(d, x, 60 * SS, size) + 50 * SS
    spaced(d, x, 60 * SS + size * .42, "studio", fs, INK, sp2)
    tagline(d, W / 2, 470 * SS, 92 * SS)
    t = trim(im, 50 * SS)
    t = t.resize((t.width // SS, t.height // SS), Image.LANCZOS)
    t.save(OUT / "sopo_logo_yoko_transparent.png")
    on_bg(t).save(OUT / "sopo_logo_yoko.png")

    # 3. アイコン(正方形。インスタ・BASEのアイコン用): クリーム地の丸に söpö
    S = 1080 * SS
    im = Image.new("RGBA", (S, S), CREAM)
    d = ImageDraw.Draw(im)
    size = 320 * SS
    top = (S - (size * 1.3 + 90 * SS)) / 2 - 40 * SS
    sopo(d, (S - sopo_width(d, size)) / 2, top, size)
    fs = fredoka(84 * SS, 500)
    sp3 = 30 * SS
    spaced(d, (S - spaced_w(d, "studio", fs, sp3)) / 2, top + size * 1.3, "studio", fs, INK, sp3)
    im.convert("RGB").resize((1080, 1080), Image.LANCZOS).save(OUT / "sopo_icon.png")
    # ピンク地のアイコン(白い文字)
    im = Image.new("RGBA", (S, S), PINK)
    d = ImageDraw.Draw(im)
    sopo(d, (S - sopo_width(d, size)) / 2, top, size, col=CREAM, hcol=CREAM)
    spaced(d, (S - spaced_w(d, "studio", fs, sp3)) / 2, top + size * 1.3, "studio", fs, CREAM, sp3)
    im.convert("RGB").resize((1080, 1080), Image.LANCZOS).save(OUT / "sopo_icon_pink.png")
    for p in sorted(OUT.glob("*.png")):
        print(p.name, Image.open(p).size)


if __name__ == "__main__":
    main()
