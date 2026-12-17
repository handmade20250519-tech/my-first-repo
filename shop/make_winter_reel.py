"""冬のリール(1080x1920, 約20秒, 音なし): 寒いの大歓迎派(セント・バーナード・秋田犬) vs ぬくぬく派(ダックス)
はじめの見出し → 場面写真3枚(ゆっくり寄る・外は雪が降る) → セットの案内。
使い方: python3 make_winter_reel.py  → video_base/winter_reel.mp4"""
import math
import random
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).parent
W, H, FPS = 1080, 1920, 30
FONT = str(HERE / "fonts/Yomogi-Regular.ttf")
BEIGE = (239, 232, 224)
BROWN = (70, 50, 40)
RED = (160, 45, 40)
SNOWBLUE = (70, 110, 150)
FADE = 0.5


def text(d, s, size, y, fill="white", stroke=4):
    f = ImageFont.truetype(FONT, size)
    w = d.textlength(s, font=f)
    d.text(((W - w) / 2, y), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=BROWN if stroke else None)


def pill(d, s, y, col):
    f = ImageFont.truetype(FONT, 54)
    w = d.textlength(s, font=f)
    d.rounded_rectangle(((W - w) / 2 - 36, y, (W + w) / 2 + 36, y + 84), radius=42, fill=col)
    d.text(((W - w) / 2, y + 12), s, font=f, fill="white")


random.seed(4)
FL = [dict(x=random.uniform(0, W), y=random.uniform(0, H), r=random.uniform(2, 6), v=random.uniform(40, 110),
           ph=random.uniform(0, 6.3), a=random.uniform(140, 230)) for _ in range(120)]


def snow(fr, t, y0=0, y1=H):
    sn = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(sn)
    for f in FL:
        y = (f["y"] + f["v"] * t) % (H + 40) - 20
        if not y0 <= y <= y1:
            continue
        x = f["x"] + 18 * math.sin(t * 1.3 + f["ph"])
        d.ellipse((x - f["r"], y - f["r"], x + f["r"], y + f["r"]), fill=(255, 255, 255, int(f["a"])))
    fr.alpha_composite(sn.filter(ImageFilter.GaussianBlur(1.2)))


def photo(key, tag, tagcol, lines, name, dur, falling):
    """正方形の場面写真をゆっくり寄せる(下の注意書きが切れないよう、下端は固定)"""
    src = Image.open(HERE / f"scene_{key}_note.jpg").convert("RGB")
    n0 = src.width
    bg = src.resize((H, H)).crop(((H - W) // 2, 0, (H - W) // 2 + W, H)).filter(ImageFilter.BoxBlur(30)).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    pill(d, tag, 110, tagcol)
    for i, s in enumerate(lines):
        text(d, s, 84, 225 + i * 100)
    text(d, name, 72, 1600)
    text(d, "のぽち袋", 60, 1700)

    def frame(t):
        s = n0 / (1 + 0.06 * t / dur)
        x0 = (n0 - s) / 2
        sq = src.resize((W, W), Image.LANCZOS, box=(x0, n0 - s, x0 + s, n0)).convert("RGBA")
        fr = bg.copy()
        fr.paste(sq, (0, 420))
        if falling:
            snow(fr, t, 420, 420 + 700)  # 写真の上のほう(庭)だけに雪
        fr.alpha_composite(lay)
        return fr
    return frame, dur


def title():
    fr = Image.new("RGBA", (W, H), BEIGE + (255,))
    d = ImageDraw.Draw(fr)
    text(d, "冬の うちの子あるある", 70, 620, fill=BROWN, stroke=0)
    text(d, "寒いの大歓迎派", 100, 790, fill=SNOWBLUE, stroke=0)
    text(d, "と", 70, 925, fill=BROWN, stroke=0)
    text(d, "ぬくぬく派", 100, 1030, fill=RED, stroke=0)
    text(d, "うちの子は、どっち?", 70, 1230, fill=BROWN, stroke=0)
    return lambda t: (lambda f: (snow(f, t), f)[1])(fr.copy()), 2.8


def ending():
    fr = Image.new("RGBA", (W, H), BEIGE + (255,))
    d = ImageDraw.Draw(fr)
    text(d, "犬・猫 74種類の", 76, 300, fill=BROWN, stroke=0)
    text(d, "ぽち袋・ポストカード", 76, 400, fill=BROWN, stroke=0)
    text(d, "あけおめ動画", 76, 500, fill=BROWN, stroke=0)
    for i, k in enumerate(["stbernard", "akita", "dachshund"]):
        im = Image.open(HERE / f"listing_{k}_1.jpg").convert("RGB").resize((320, 320), Image.LANCZOS)
        fr.paste(im, (30 + i * 345, 700))
    text(d, "minne「うちの子あるある」", 72, 1180, fill=BROWN, stroke=0)
    text(d, "で販売中", 72, 1280, fill=BROWN, stroke=0)
    text(d, "プロフィールのリンクから", 58, 1430, fill=RED, stroke=0)
    return lambda t: fr, 3.6


parts = [
    title(),
    photo("stbernard_1", "寒いの大歓迎派", SNOWBLUE, ["雪のベッド、", "さいこう…"], "セント・バーナード", 5.0, True),
    photo("akita_2", "寒いの大歓迎派", SNOWBLUE, ["冬、", "待ってました。"], "秋田犬", 5.0, True),
    photo("dachshund_1", "ぬくぬく派", RED, ["さむいので、今日は", "ここから出ません。"], "ミニチュアダックス", 5.0, False),
    ending(),
]
starts, s = [], 0.0
for i, (_, dur) in enumerate(parts):
    starts.append(s)
    s += dur - (FADE if i < len(parts) - 1 else 0)
T = s

OUT = HERE / "video_base/winter_reel.mp4"
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                      "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-movflags", "+faststart", str(OUT)],
                     stdin=subprocess.PIPE)
for n in range(int(T * FPS)):
    t = n / FPS
    i = max(k for k, st in enumerate(starts) if st <= t)
    fr = parts[i][0](t - starts[i]).convert("RGB")
    if i > 0 and t - starts[i] < FADE:
        prev = parts[i - 1][0](t - starts[i - 1]).convert("RGB")
        fr = Image.blend(prev, fr, (t - starts[i]) / FADE)
    p.stdin.write(fr.tobytes())
p.stdin.close()
p.wait()
print("done:", OUT.name, round(T, 1), "s")
