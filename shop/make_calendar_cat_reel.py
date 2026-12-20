"""猫・水彩版カレンダーのリール(1080x1920, 約22秒, 音なし)。
はじめの見出し → 12か月の絵(ひとことつき・ゆっくり寄る) → カレンダーのページ → 販売の案内。
使い方: python3 make_calendar_cat_reel.py  → video_base/calendar_cat_reel.mp4"""
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

from make_calendar_cat_all import PAGES, T as ART

HERE = Path(__file__).parent
W, H, FPS = 1080, 1920, 30
FONT = str(HERE / "fonts/Yomogi-Regular.ttf")
PAPER = (250, 247, 240)
BROWN = (70, 50, 40)
SUBC = (130, 112, 100)
RED = (160, 45, 40)
FADE = 0.35


def f(size):
    return ImageFont.truetype(FONT, size)


def text(d, s, size, y, fill=BROWN):
    w = d.textlength(s, font=f(size))
    d.text(((W - w) / 2, y), s, font=f(size), fill=fill)


def pill(d, s, y, col, size=60):
    w = d.textlength(s, font=f(size))
    d.rounded_rectangle(((W - w) / 2 - 40, y, (W + w) / 2 + 40, y + size + 40), radius=(size + 40) // 2, fill=col)
    d.text(((W - w) / 2, y + 18), s, font=f(size), fill="white")


def title():
    fr = Image.new("RGBA", (W, H), PAPER + (255,))
    d = ImageDraw.Draw(fr)
    text(d, "2027年カレンダー", 70, 560, fill=RED)
    text(d, "猫と暮らす人なら", 90, 760)
    text(d, "「わかる！」", 120, 890)
    text(d, "うちの子あるある", 100, 1060)
    text(d, "12か月・12にゃん", 60, 1290, fill=SUBC)
    text(d, "やさしい水彩で描いたような絵", 56, 1380, fill=SUBC)
    return lambda t: fr, 2.6


def month(i, dur):
    """絵の端を紙の色へなじませ、ゆっくり寄せる"""
    m, file, cap, breed = PAGES[i]
    src = Image.open(ART + file).convert("RGB")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    pill(d, f"{m}月", 300, RED, 64)
    text(d, breed, 58 if len(breed) < 14 else 50, 1300, fill=SUBC)
    fz = 64
    while d.textlength(cap, font=f(fz)) > W - 80:
        fz -= 2
    text(d, cap, fz, 1400)
    ih = W * 3 // 4
    fe = 50
    mask = Image.new("L", (W, ih), 0)
    ImageDraw.Draw(mask).rounded_rectangle((fe, fe, W - fe, ih - fe), radius=fe, fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(fe / 2))

    def frame(t):
        z = 1 + 0.07 * t / dur
        cw, ch = src.width / z, src.height / z
        x0, y0 = (src.width - cw) / 2, (src.height - ch) / 2
        im = src.resize((W, ih), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch))
        fr = Image.new("RGBA", (W, H), PAPER + (255,))
        fr.paste(im, (0, 460), mask)
        fr.alpha_composite(lay)
        return fr
    return frame, dur


def calendar_page():
    fr = Image.new("RGBA", (W, H), PAPER + (255,))
    d = ImageDraw.Draw(fr)
    text(d, "A4に印刷して飾れる", 72, 170)
    text(d, "データ版のカレンダー", 72, 270)
    cal = HERE / "calendar"
    back = Image.open(cal / "cal2027c_12.png").convert("RGB")
    back = back.resize((640, round(640 * back.height / back.width)), Image.LANCZOS)
    front = Image.open(cal / "cal2027c_00_cover.png").convert("RGB")
    front = front.resize((700, round(700 * front.height / front.width)), Image.LANCZOS)
    for im, (x, y) in ((back, (380, 470)), (front, (60, 420))):
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sh).rectangle((x + 10, y + 16, x + im.width + 10, y + im.height + 16), fill=(60, 45, 30, 90))
        fr.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
        fr.paste(im, (x, y))
    text(d, "月曜はじまり・祝日入り・予定の枠つき", 48, 1420)
    return lambda t: fr, 3.2


def ending():
    fr = Image.new("RGBA", (W, H), PAPER + (255,))
    d = ImageDraw.Draw(fr)
    text(d, "2027年カレンダー", 76, 330)
    text(d, "ダウンロード版 600円", 76, 440, fill=RED)
    for k, i in enumerate([0, 7, 10]):
        a = Image.open(ART + PAGES[i][1]).convert("RGB")
        a = a.crop((a.width * 0.1, a.height * 0.1, a.width * 0.9, a.height * 0.9))
        s = 320 / a.height
        a = a.resize((round(a.width * s), 320), Image.LANCZOS)
        a = a.crop(((a.width - 320) // 2, 0, (a.width - 320) // 2 + 320, 320))
        fr.paste(a, (30 + k * 345, 640))
    text(d, "minne「うちの子あるある」", 72, 1040)
    text(d, "で販売中", 72, 1135)
    text(d, "わんこ版のカレンダーもあります", 46, 1270)
    text(d, "プロフィールのリンクから", 58, 1380, fill=RED)
    return lambda t: fr, 3.6


parts = [title()] + [month(i, 1.5) for i in range(12)] + [calendar_page(), ending()]
starts, s = [], 0.0
for i, (_, dur) in enumerate(parts):
    starts.append(s)
    s += dur - (FADE if i < len(parts) - 1 else 0)
TOT = s

if __name__ == "__main__":
    OUT = HERE / "video_base/calendar_cat_reel.mp4"
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-movflags", "+faststart", str(OUT)],
                         stdin=subprocess.PIPE)
    for n in range(int(TOT * FPS)):
        t = n / FPS
        i = max(k for k, st in enumerate(starts) if st <= t)
        fr = parts[i][0](t - starts[i]).convert("RGB")
        if i > 0 and t - starts[i] < FADE:
            prev = parts[i - 1][0](t - starts[i - 1]).convert("RGB")
            fr = Image.blend(prev, fr, (t - starts[i]) / FADE)
        p.stdin.write(fr.tobytes())
    p.stdin.close()
    p.wait()
    print("done:", OUT.name, round(TOT, 1), "s")
