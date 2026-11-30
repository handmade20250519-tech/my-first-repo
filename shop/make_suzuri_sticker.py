"""SUZURIのステッカー用: 絵と文字をひとつのなめらかな白いふちでつつんだPNGを作る。
絵と文字の間が細くくびれないように、大きく広げてから少し戻す(クロージング)。
使い方: python3 make_suzuri_sticker.py 名前 … 入力 shop/suzuri/<名前>_text.png → 出力 <名前>_sticker.png"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

HERE = Path(__file__).parent
GROW = 180   # いったん広げる量(px)。絵と文字のすき間をうめる
BORDER = 45  # 最後に残す白いふちの太さ(px)
SMOOTH = 90  # ふちをなめらかにする強さ(大きいほどゆるやかな曲線)


def main(name):
    im = Image.open(HERE / "suzuri" / f"{name}_text.png")
    al = np.asarray(im)[..., 3]
    m = ndimage.binary_fill_holes(ndimage.binary_closing(al > 10, iterations=6))
    lab, k = ndimage.label(m)
    sizes = ndimage.sum(m, lab, range(1, k + 1))
    m = np.isin(lab, 1 + np.nonzero(sizes > 300)[0])
    grown = ndimage.distance_transform_edt(~m) <= GROW
    grown = ndimage.binary_fill_holes(grown)
    shape = ndimage.distance_transform_edt(grown) > (GROW - BORDER)
    # ふちをゆるやかな曲線にする: 形をぼかして、絵と文字が必ず白の内側に入る高さで切る
    f = ndimage.gaussian_filter(shape.astype(np.float32), SMOOTH)
    keep = ndimage.distance_transform_edt(~m) <= BORDER * 0.6  # 絵と文字のまわりに最低限残す白
    t = min(0.5, float(f[keep].min()) - 0.01)
    shape = f >= t
    mask = Image.fromarray((shape * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2))
    white = Image.new("RGBA", im.size, (255, 255, 255, 255)); white.alpha_composite(im)
    out = white.convert("RGB"); out.putalpha(mask)
    x0, y0, x1, y1 = mask.point(lambda v: 255 if v > 8 else 0).getbbox()
    out = out.crop((max(x0 - 20, 0), max(y0 - 20, 0), min(x1 + 20, im.width), min(y1 + 20, im.height)))
    out.save(HERE / "suzuri" / f"{name}_sticker.png")
    print("done:", name, out.size)


if __name__ == "__main__":
    main(sys.argv[1])
