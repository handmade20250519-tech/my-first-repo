"""SUZURI用: 絵の下に「世界一かわいいのは/<犬種名>」の文字を入れたPNGを作る。
<名前>_text.png      … 背景は透明。白・生成りのアイテム、白いケース用
<名前>_text_clear.png … 絵と文字の形に白をしいたもの。クリアケース・濃い色のアイテム用
どちらもスマホケースの縦長(2000×4100)。使い方: python3 make_suzuri_text.py <名前> <犬種名(日本語)>"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage

HERE = Path(__file__).parent
FONT = HERE / "fonts" / "KleeOne-SemiBold.ttf"  # OFL。商品に使ってよい
INK = (64, 60, 58, 255)
W, H = 2000, 4100
LINE1 = "世界一かわいいのは"


def main(name, breed):
    art = Image.open(HERE / "suzuri" / f"{name}_suzuri.png")
    w = int(W * 0.72); h = round(art.height * w / art.width)
    if h > H * 0.40:
        h = int(H * 0.40); w = round(art.width * h / art.height)
    art = art.convert("RGBa").resize((w, h), Image.LANCZOS).convert("RGBA")
    f1 = ImageFont.truetype(str(FONT), 120)
    f2 = ImageFont.truetype(str(FONT), min(210, int(W * 0.80 / max(len(breed), 1))))
    gap1, gap2 = 90, 40
    h1 = f1.getbbox(LINE1)[3]; h2 = f2.getbbox(breed)[3]
    block = h + gap1 + h1 + gap2 + h2
    y0 = int(H * 0.60 - block / 2)  # カメラをよけて、真ん中より少し下
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    c.alpha_composite(art, ((W - w) // 2, y0))
    d = ImageDraw.Draw(c)
    ty = y0 + h + gap1
    d.text((W / 2, ty), LINE1, font=f1, fill=INK, anchor="ma")
    d.text((W / 2, ty + h1 + gap2), breed, font=f2, fill=INK, anchor="ma")
    c.save(HERE / "suzuri" / f"{name}_text.png")
    # 白をしいた形: 絵と文字のまわりを広げて、穴を埋める
    al = np.asarray(c)[..., 3] / 255
    m = ndimage.binary_closing(al > 0.04, iterations=12)
    m = ndimage.binary_fill_holes(m)
    m = ndimage.binary_opening(m, iterations=3)
    lab, k = ndimage.label(m)
    sizes = ndimage.sum(m, lab, range(1, k + 1))
    m = np.isin(lab, 1 + np.nonzero(sizes > 400)[0])
    m = ndimage.binary_dilation(m, iterations=14)
    m = ndimage.binary_closing(m, iterations=10)
    mask = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3))
    white = Image.new("RGBA", c.size, (255, 255, 255, 255)); white.alpha_composite(c)
    out = white.convert("RGB"); out.putalpha(mask)
    out.save(HERE / "suzuri" / f"{name}_text_clear.png")
    print("done:", name)


if __name__ == "__main__":
    main(*sys.argv[1:])
