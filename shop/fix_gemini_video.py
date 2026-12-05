"""Geminiで作った横長の動画(1280×720など)から、縦長(1080×1920)のあけおめ動画の下じきを作る。
背景を真っ白にして、絵の部分を切り出し、名前(Klee One)を入れ直す。文字入れは make_greeting_video.py で。

使い方: python3 fix_gemini_video.py <名前> <始まりのコマ> <終わりのコマ> X0,X1,Y0,Y1 "<Munchkin などの名前>"
          [--nh 950] [--nw 1000] [--fade 6] [--pingpong] [--skip 36-44,164-174]
  入力 video_base/<名前>_gemini_raw.mp4 → 出力 video_base/<名前>_gemini_fixed.mp4
  始まり〜終わり(終わりは含まない)のコマをループにする。
  --fade N: 終わりのN コマを、始まりの前のNコマと混ぜて、つなぎ目をなめらかにする
  --pingpong: 行って戻る(つなぎ目がどうしても合わないとき)
  --nh: 縦長の絵の高さ(px)。横長の絵は --nw で幅を決める
  --skip: 使わないコマ(耳が立つなど絵がくずれたコマ)
  --flat: 背景が紙の色で、すみが暗いなどむらがあるとき。背景を3次の面で近似して割ってから白くする(黒猫で使った)
"""
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

import make_postcard as mp
import make_video_base as vb

ROOT = Path(__file__).parent
W, H = 1080, 1920


def frames(src):
    t = tempfile.mkdtemp()
    subprocess.run(["ffmpeg", "-v", "error", "-i", str(src), f"{t}/f%04d.png"], check=True)
    return sorted(Path(t).glob("f*.png"))


def flat_bg(a):
    """絵(暗いところ)を除いた背景を、3次の面で近似する。カメラは固定なので1コマから求めて使い回す"""
    from scipy import ndimage
    a = a.astype(np.float32)
    H, W, _ = a.shape
    ink = ndimage.binary_dilation(a.min(2) < 190, iterations=15)
    def terms(x, y):
        x, y = x / W, y / H
        return np.stack([np.ones_like(x), x, y, x * x, y * y, x * y, x ** 3, y ** 3], -1)
    ys, xs = np.mgrid[0:H:6, 0:W:6]
    m = ~ink[::6, ::6]
    X = terms(xs.astype(np.float32), ys.astype(np.float32))[m]
    yy, xx = np.mgrid[0:H, 0:W]
    XF = terms(xx.astype(np.float32), yy.astype(np.float32))
    bg = np.zeros_like(a)
    for c in range(3):
        v = a[::6, ::6, c][m]
        keep = np.ones(len(v), bool)
        for _ in range(3):  # 影(背景より暗いところ)は外して求めなおす
            coef, *_ = np.linalg.lstsq(X[keep], v[keep], rcond=None)
            keep = v - X @ coef > -6
        bg[..., c] = XF @ coef
    return bg


def white(a, bg=None):
    """紙の色を白にそろえ、うすい色(背景・紙のむら)を白に飛ばす"""
    a = a.astype(np.float32)
    if bg is not None:
        a = np.clip(a / bg * 255, 0, 255)
        t = np.clip((a.min(axis=2) - 226) / 16, 0, 1)[..., None]
        return (a * (1 - t) + 255 * t).astype(np.uint8)
    edge = np.concatenate([a[:8].reshape(-1, 3), a[-8:].reshape(-1, 3), a[:, :8].reshape(-1, 3), a[:, -8:].reshape(-1, 3)])
    bg = np.median(edge, axis=0)
    a = np.clip(a * (255 / bg), 0, 255)
    t = np.clip((a.min(axis=2) - 228) / 14, 0, 1)[..., None]
    return (a * (1 - t) + 255 * t).astype(np.uint8)


def main():
    args = sys.argv[1:]
    opt = {"--nh": 950, "--nw": None, "--fade": 0, "--skip": ""}
    pingpong = "--pingpong" in args
    if pingpong:
        args.remove("--pingpong")
    flat = "--flat" in args
    if flat:
        args.remove("--flat")
    for k in list(opt):
        if k in args:
            i = args.index(k)
            opt[k] = args[i + 1]
            del args[i:i + 2]
    if len(args) != 5:
        raise SystemExit(__doc__)
    key, s, e, box, label = args
    s, e, fade = int(s), int(e), int(opt["--fade"])
    x0, x1, y0, y1 = map(int, box.split(","))
    skip = set()
    for r in filter(None, opt["--skip"].split(",")):
        a, b = map(int, r.split("-"))
        skip |= set(range(a, b + 1))

    fs = frames(ROOT / "video_base" / f"{key}_gemini_raw.mp4")
    seq = [i for i in range(s, e) if i not in skip]
    if pingpong:
        seq = seq + seq[-2:0:-1]

    def load(i):
        return np.asarray(Image.open(fs[i]).convert("RGB"))[y0:y1, x0:x1]

    imgs = [load(i).astype(np.float32) for i in seq]
    if fade and not pingpong:
        for j in range(fade):  # 終わりのコマを、始まりの前のコマへ少しずつ近づける
            w = (j + 1) / (fade + 1)
            imgs[len(imgs) - fade + j] = imgs[len(imgs) - fade + j] * (1 - w) + load(s - fade + j) * w

    cw, ch = x1 - x0, y1 - y0
    if opt["--nw"]:
        nw = int(opt["--nw"]); nh = round(ch * nw / cw)
    else:
        nh = int(opt["--nh"]); nw = round(cw * nh / ch)
    bg = flat_bg(load(seq[0])) if flat else None
    font = ImageFont.truetype(str(mp.FONT), vb.LABEL_PX)
    top = int(H * 0.16) + (int(H * 0.70) - nh - vb.GAP - 70) // 2
    out = Path(tempfile.mkdtemp())
    for n, a in enumerate(imgs):
        art = Image.fromarray(white(a, bg)).resize((nw, nh), Image.LANCZOS)
        c = Image.new("RGB", (W, H), "white")
        c.paste(art, ((W - nw) // 2, top))
        ImageDraw.Draw(c).text((W / 2, top + nh + vb.GAP), label, font=font, fill=mp.INK, anchor="ma")
        c.save(out / f"o{n:04d}.png")
    dst = ROOT / "video_base" / f"{key}_gemini_fixed.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "24", "-i", f"{out}/o%04d.png",
                    "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", str(dst)], check=True)
    print(f"done: {dst.name}({len(imgs)}コマ、{len(imgs) / 24:.1f}秒、絵 {nw}×{nh}px)")


if __name__ == "__main__":
    main()
