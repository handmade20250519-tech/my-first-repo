"""クリスマスイブのリール: 手編みのセーターのケレブ(1080x1920, 約24秒, 音なし。音楽はインスタで付ける)。
はじめ(ごあいさつ) → 動画(最後の鼻のところはゆっくり) → 本物のケレブの写真 → ありがとう。
使い方: python3 make_caleb_xmas_reel.py → video_base/caleb_xmas_reel.mp4"""
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).parent
SRC = HERE / "video_base/caleb_xmas/caleb_wake_nose.mp4"
OUT = HERE / "video_base/caleb_xmas_reel.mp4"
W, H, FPS = 1080, 1920, 24
FONT = str(HERE / "fonts/Yomogi-Regular.ttf")
NIGHT = (28, 36, 62)
CREAM = (250, 242, 225)
GOLD = (232, 196, 120)
CROP = (170, 0, 900, 720)  # 1280x720 の中の (x, y, 幅, 高さ)
VW = 1040
VH = round(CROP[3] * VW / CROP[2])
VY = 560
CLIP_LEN = 10.0
END_LEN = 5.0
# (はじめ, おわり, 文字, 大きさ, 色)
CAPS = [
    (0.3, 4.2, "クリスマスイブの夜。", 84, CREAM),
    (4.4, 7.3, "目がさめたら……", 84, CREAM),
    (7.6, 10.0, "メリークリスマス！", 96, GOLD),
]


def f(n):
    return ImageFont.truetype(FONT, n)


def ctext(d, y, s, size, fill, alpha=255):
    while d.textlength(s, font=f(size)) > W - 120:
        size -= 2
    w = d.textlength(s, font=f(size))
    d.text(((W - w) / 2, y), s, font=f(size), fill=fill + (alpha,))


def snow(seed_t):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    import random
    rnd = random.Random(7)
    for _ in range(70):
        x0, y0, sp, r = rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(40, 90), rnd.uniform(2, 5)
        y = (y0 + sp * seed_t) % H
        x = x0 + 12 * __import__("math").sin(seed_t + y0)
        if VY - 10 < y < VY + VH + 10:
            continue
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, 170))
    return lay


def fade(t, a, b, ft=0.35):
    if t < a or t > b:
        return 0
    return int(255 * min(1, (t - a) / ft, (b - t) / ft))


INTRO = 3.8
SLOW_FROM, SLOW = 7.4, 1.7   # この秒から先の動画を 1/1.7 の速さに
PHOTO = 3.8
PHOTO_SRC = HERE / "order_samples/caleb/photo_front_long.jpg"


def stretch(src_t):
    """もとの動画の秒 → ゆっくりにしたあとの秒"""
    return src_t if src_t <= SLOW_FROM else SLOW_FROM + (src_t - SLOW_FROM) * SLOW


def rounded_paste(c, v):
    m = Image.new("L", v.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, v.width - 1, v.height - 1), radius=28, fill=255)
    c.paste(v, ((W - VW) // 2, VY), m)


def main():
    with tempfile.TemporaryDirectory() as tmp:
        x, y, w, h = CROP
        subprocess.run(["ffmpeg", "-v", "error", "-i", str(SRC), "-t", str(CLIP_LEN),
                        "-vf", f"crop={w}:{h}:{x}:{y},scale={VW}:{VH}:flags=lanczos,fps={FPS}", f"{tmp}/%04d.png"], check=True)
        frames = sorted(Path(tmp).glob("*.png"))
        # 動画の時間 → 使うコマ(後半はゆっくり)
        clip_idx = []
        k = 0.0
        while True:
            src_t = k / FPS if k / FPS < SLOW_FROM else SLOW_FROM + (k / FPS - SLOW_FROM) / SLOW
            n = int(round(src_t * FPS))
            if n >= len(frames):
                break
            clip_idx.append(n)
            k += 1
        clip_len = len(clip_idx) / FPS
        first = Image.open(frames[0]).convert("RGBA")
        last = Image.open(frames[-1]).convert("RGBA")
        photo = Image.open(PHOTO_SRC).convert("RGB")
        pw, ph = photo.size
        cw = int(ph * VW / VH)
        x0 = max(0, min(pw - cw, 690 - cw // 2))
        photo = photo.crop((x0, 0, x0 + cw, ph)).resize((VW, VH), Image.LANCZOS).convert("RGBA")
        t_clip, t_photo = INTRO, INTRO + clip_len
        t_end = t_photo + PHOTO
        n_total = int((t_end + END_LEN) * FPS)
        outdir = Path(tmp) / "o"
        outdir.mkdir()
        for i in range(n_total):
            t = i / FPS
            c = Image.new("RGBA", (W, H), NIGHT + (255,))
            c.alpha_composite(snow(t))
            if t < t_clip:  # はじめ: 寝ているところ(止め絵)
                rounded_paste(c, first)
            elif t < t_photo:
                ci = min(int((t - t_clip) * FPS), len(clip_idx) - 1)
                rounded_paste(c, Image.open(frames[clip_idx[ci]]).convert("RGBA"))
            elif t < t_end:  # 本物の写真へ、ふわっと切りかえ
                a = min(1, (t - t_photo) / 0.6)
                rounded_paste(c, Image.blend(last, photo, a))
            else:
                rounded_paste(c, photo)
            d = ImageDraw.Draw(c)
            ctext(d, 220, "うちの子あるある", 46, GOLD)
            al = fade(t, 0.2, t_clip - 0.1)
            if al:
                ctext(d, 310, "我が家のワイヤーダックス", 72, CREAM, al)
                ctext(d, 420, "ケレブが、皆さんにごあいさつ", 72, GOLD, al)
            tc = t - t_clip
            for a, b, s_, size, col in CAPS:
                a2, b2 = stretch(a), (clip_len if b >= CLIP_LEN else stretch(b))
                al = fade(tc, a2, b2 - 0.05)
                if al:
                    ctext(d, 380, s_, size, col, al)
            tp = t - t_photo
            if 0 <= tp < PHOTO:
                al = fade(tp, 0.3, PHOTO - 0.05)
                ctext(d, 310, "本物のケレブも、", 72, CREAM, al)
                ctext(d, 420, "いつも鼻からごあいさつ。", 72, CREAM, al)
            te = t - t_end
            if te >= 0:
                dim = Image.new("RGBA", (W, H), NIGHT + (int(min(1, te / 0.8) * 160),))
                c.alpha_composite(dim)
                d = ImageDraw.Draw(c)
                al = int(255 * min(1, max(0, te - 0.3) / 0.6))
                ctext(d, 720, "今年も、となりに", 92, CREAM, al)
                ctext(d, 860, "いてくれて", 92, CREAM, al)
                ctext(d, 1000, "ありがとう。", 92, CREAM, al)
                al2 = int(255 * min(1, max(0, te - 1.4) / 0.6))
                ctext(d, 1200, "Merry Christmas", 64, GOLD, al2)
            c.convert("RGB").save(outdir / f"{i:04d}.png")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", f"{outdir}/%04d.png",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-movflags", "+faststart", str(OUT)], check=True)
    print(OUT)


if __name__ == "__main__":
    main()
