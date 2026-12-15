"""フレブルのクリスマス版リール(1080x1920, 約18秒, 音なし)
へそ天で寝ている場面写真 → 寝ているあいだにサンタさんが来たクリスマスカード → セットの案内。
使い方: python3 make_frenchbulldog_xmas_reel.py  → video_base/frenchbulldog_xmas_reel.mp4"""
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
FADE = 0.5


def text(d, s, size, y, fill="white", stroke=4):
    f = ImageFont.truetype(FONT, size)
    w = d.textlength(s, font=f)
    d.text(((W - w) / 2, y), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=BROWN if stroke else None)


def layer(lines):
    l = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(l)
    for args in lines:
        text(d, *args)
    return l


def photo_scene(path, texts, dur, zoom=0.06):
    """正方形の写真をゆっくり寄せる(下の「AIで作った」の注意書きが切れないよう、下端は固定)"""
    src = Image.open(path).convert("RGB")
    n0 = src.width
    bg = src.resize((H, H)).crop(((H - W) // 2, 0, (H - W) // 2 + W, H)).filter(ImageFilter.BoxBlur(30)).convert("RGBA")

    def frame(t):
        s = n0 / (1 + zoom * t / dur)
        x0 = (n0 - s) / 2
        y0 = n0 - s
        sq = src.resize((W, W), Image.LANCZOS, box=(x0, y0, x0 + s, y0 + s)).convert("RGBA")
        fr = bg.copy()
        fr.paste(sq, (0, 420))
        for t0, t1, lay in texts:
            if t0 <= t < t1:
                fr.alpha_composite(lay)
        return fr
    return frame, dur


# A: へそ天(すやすや。「z」がふわふわ上がる)
random.seed(5)
ZF = ImageFont.truetype(FONT, 64)


def zzz(fr, t):
    d = ImageDraw.Draw(fr)
    for i in range(3):
        u = (t * 0.45 + i / 3) % 1
        x = 300 + 70 * u + 12 * math.sin(t * 2 + i)
        y = 420 + 470 - 260 * u
        a = int(255 * min(1, u * 4) * min(1, (1 - u) * 3))
        d.text((x, y), "z", font=ImageFont.truetype(FONT, int(44 + 40 * u)), fill=(255, 255, 255, a),
               stroke_width=3, stroke_fill=BROWN + (a,))


bottom_a = [("フレンチ・ブルドッグのぽち袋", 72, 1600), ("minne で販売中", 60, 1715)]
a_frame, a_dur = photo_scene(HERE / "scene_frenchbulldog_1_note.jpg", [
    (0, 4.5, layer([("サンタさん、", 92, 190), ("待ってたのに…", 92, 300)] + bottom_a)),
    (4.5, 99, layer([("…すやぁ", 100, 240)] + bottom_a)),
], 8.5)

# B: クリスマスカード(寝ているあいだに来てた)
b_frame, b_dur = photo_scene(HERE / "scene_frenchbulldog_xmas_postcard_note.jpg", [
    (0, 99, layer([("寝てるあいだに", 84, 190), ("サンタさん、来てたよ", 92, 295),
                   ("クリスマスカード付き", 76, 1600), ("飾る用・お手紙用の2種類", 58, 1720)])),
], 5.0, zoom=0.05)

# C: セットの案内
card = Image.new("RGBA", (W, H), BEIGE + (255,))
sample = Image.open(HERE / "listing_frenchbulldog_1_xmas.jpg").convert("RGB").resize((920, 920), Image.LANCZOS)
card.paste(sample, ((W - 920) // 2, 460))
d = ImageDraw.Draw(card)
text(d, "フレンチ・ブルドッグの", 80, 160, fill=BROWN, stroke=0)
text(d, "ぽち袋・ポストカード・あけおめ動画", 60, 275, fill=BROWN, stroke=0)
text(d, "+ クリスマスカード", 64, 360, fill=RED, stroke=0)
text(d, "minne で販売中", 84, 1460, fill=BROWN, stroke=0)
text(d, "プロフィールのリンクから", 60, 1590, fill=BROWN, stroke=0)
c_dur = 4.0

parts = [(lambda t: (zzz(f := a_frame(t), t), f)[1], a_dur), (b_frame, b_dur), (lambda t: card, c_dur)]
starts, s = [], 0.0
for i, (_, dur) in enumerate(parts):
    starts.append(s)
    s += dur - (FADE if i < len(parts) - 1 else 0)
T = s

OUT = HERE / "video_base/frenchbulldog_xmas_reel.mp4"
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                      "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-movflags", "+faststart", str(OUT)],
                     stdin=subprocess.PIPE)
for n in range(int(T * FPS)):
    t = n / FPS
    i = max(k for k, st in enumerate(starts) if st <= t)
    fr = parts[i][0](t - starts[i]).convert("RGB")
    # 次の場面と重なっているところはフェード
    if i > 0 and t - starts[i] < FADE:
        prev = parts[i - 1][0](t - starts[i - 1]).convert("RGB")
        fr = Image.blend(prev, fr, (t - starts[i]) / FADE)
    p.stdin.write(fr.tobytes())
p.stdin.close()
p.wait()
print("done:", OUT.name, round(T, 1), "s")
