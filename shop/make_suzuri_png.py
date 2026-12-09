"""SUZURI用に、白い紙の部分を透明にしたPNGを作る。墨や水彩のうすいにじみは半透明で残す。
使い方: python3 make_suzuri_png.py 元絵 名前 [--label "名前の英字"]
名前の英字を渡すと、絵の下のAIが描いた名前を消す。出力は shop/suzuri/<名前>_suzuri.png(長い辺を約4000px)"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
import make_postcard as mp

HERE = Path(__file__).parent


def main_cut(src, name):
    """背景を消してある写真(〇〇_cut.png, RGBA)。白い毛が白く飛ばないように、色はそのまま使う(実写版シリーズ)"""
    im = Image.open(src).convert("RGBA")
    im = im.crop(im.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox())
    s = 4000 / max(im.size)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    p = HERE / "suzuri" / f"{name}_suzuri.png"
    p.parent.mkdir(exist_ok=True)
    im.save(p)
    print(f"done: {p.name} {im.width}x{im.height}")


def main(src, name, label=None):
    if Path(src).name.endswith("_cut.png"):
        return main_cut(src, name)
    im = mp.whiten(Image.open(src).convert("RGB"))
    if label:
        im = mp.strip_name(im)
    im = im.crop(mp.art_box(im))
    s = 4000 / max(im.size)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    c = np.asarray(im).astype(float)
    # 白を透明にする(GIMPの「色を透明度に」と同じ考え方)
    a = ((255 - c) / 255).max(axis=2)
    a = np.clip((a - 0.03) / 0.97, 0, 1)  # 紙のごく小さなむらは消す
    safe = np.maximum(a, 1e-3)[..., None]
    f = np.clip((c - (1 - safe) * 255) / safe, 0, 255)
    out = np.dstack([f, a * 255]).astype(np.uint8)
    p = HERE / "suzuri" / f"{name}_suzuri.png"
    p.parent.mkdir(exist_ok=True)
    Image.fromarray(out, "RGBA").save(p)
    print(f"done: {p.name} {out.shape[1]}x{out.shape[0]}")


if __name__ == "__main__":
    args = sys.argv[1:]
    label = None
    if "--label" in args:
        i = args.index("--label"); label = args[i + 1]; del args[i:i + 2]
    main(*args, label=label)
