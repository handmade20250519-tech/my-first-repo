"""クリスマスカード宣伝リール(1080x1920, 約30秒, 音なし)。
見出し → カードの子たちが動く5本(Geminiの動画) → カレンダーを添えて → 販売の案内。
使い方: python3 make_xmas_promo_reel.py  → video_base/xmas_promo_reel.mp4"""
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).parent
CLIPS = HERE / "video_base/xmas_reel"
W, H, FPS = 1080, 1920, 30
FONT = str(HERE / "fonts/Yomogi-Regular.ttf")
PAPER = (250, 247, 240)
BROWN = (70, 50, 40)
SUBC = (130, 112, 100)
RED = (165, 40, 40)
GREEN = (50, 105, 70)
FADE = 0.35
ART = 900      # 動画を入れる正方形の大きさ
ART_Y = 400

# 動画, 切りぬき(1280x720の中の正方形), 使いはじめ(秒), 上のラベル, 種類, ひとこと
CLIPS_DEF = [
    ("bernese_raw.mp4", (400, 150, 880, 630), 0.5, ("犬51種", GREEN), "バーニーズ・マウンテン・ドッグ", "メリークリスマス！"),
    ("frenchbulldog_raw.mp4", (330, 120, 930, 720), 5.0, ("犬51種", GREEN), "フレンチ・ブルドッグ", "サンタさん、来てた！"),
    ("golden_raw.mp4", (300, 0, 1020, 720), 1.0, ("犬51種", GREEN), "ゴールデン・レトリーバー", "くつした、ちゃんと用意したよ。"),
    ("chatora_raw.mp4", (380, 0, 1100, 720), 5.0, ("猫23種", RED), "茶トラ", "ごちそう、まだかにゃ？"),
    ("kijishiro_raw.mp4", (280, 0, 1000, 720), 4.4, ("猫23種", RED), "キジ白", "ぬくぬくクリスマス。"),
]
DUR = 4.6


def f(size):
    return ImageFont.truetype(FONT, size)


def text(d, s, size, y, fill=BROWN):
    fz = size
    while d.textlength(s, font=f(fz)) > W - 80:
        fz -= 2
    w = d.textlength(s, font=f(fz))
    d.text(((W - w) / 2, y), s, font=f(fz), fill=fill)


def pill(d, s, y, col, size=60):
    w = d.textlength(s, font=f(size))
    d.rounded_rectangle(((W - w) / 2 - 40, y, (W + w) / 2 + 40, y + size + 40), radius=(size + 40) // 2, fill=col)
    d.text(((W - w) / 2, y + 18), s, font=f(size), fill="white")


def paper():
    return Image.new("RGBA", (W, H), PAPER + (255,))


def title():
    fr = paper()
    d = ImageDraw.Draw(fr)
    text(d, "うちの子あるある クリスマスカード", 58, 520, fill=SUBC)
    text(d, "クリスマス、", 120, 680, fill=RED)
    text(d, "まだ間に合う！", 120, 830, fill=RED)
    text(d, "プリンターがあれば", 70, 1060)
    text(d, "今夜、おうちで印刷できます", 70, 1160)
    return lambda t: fr, 2.6


def clip(i, tmp):
    file, box, start, (lab, col), breed, cap = CLIPS_DEF[i]
    out = Path(tmp) / f"c{i}"
    out.mkdir()
    x0, y0, x1, y1 = box
    subprocess.run(["ffmpeg", "-v", "error", "-ss", str(start), "-t", str(DUR), "-i", str(CLIPS / file),
                    "-vf", f"crop={x1 - x0}:{y1 - y0}:{x0}:{y0},scale={ART}:{ART}:flags=lanczos,fps={FPS}",
                    str(out / "%04d.png")], check=True)
    frames = sorted(out.glob("*.png"))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    pill(d, f"クリスマスカード {lab}", 240, col, 56)
    text(d, breed, 50, ART_Y + ART + 30, fill=SUBC)
    text(d, f"「{cap}」", 66, ART_Y + ART + 110)
    mask = Image.new("L", (ART, ART), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, ART - 1, ART - 1), radius=40, fill=255)
    x = (W - ART) // 2
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((x + 8, ART_Y + 14, x + ART + 8, ART_Y + ART + 14), radius=40, fill=(60, 45, 30, 70))
    sh = sh.filter(ImageFilter.GaussianBlur(14))

    def frame(t):
        k = min(int(t * FPS), len(frames) - 1)
        fr = paper()
        fr.alpha_composite(sh)
        fr.paste(Image.open(frames[k]).convert("RGB"), (x, ART_Y), mask)
        fr.alpha_composite(lay)
        return fr
    return frame, DUR


def calendar():
    fr = paper()
    d = ImageDraw.Draw(fr)
    text(d, "2027年カレンダーを添えれば", 66, 220)
    text(d, "すてきなクリスマスプレゼントに", 66, 320, fill=RED)
    cal = HERE / "calendar"
    for name, (x, y) in (("cal2027c_12.png", (470, 560)), ("cal2027_12.png", (70, 500))):
        im = Image.open(cal / name).convert("RGB")
        im = im.resize((540, round(540 * im.height / im.width)), Image.LANCZOS)
        s = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(s).rectangle((x + 10, y + 16, x + im.width + 10, y + im.height + 16), fill=(60, 45, 30, 90))
        fr.alpha_composite(s.filter(ImageFilter.GaussianBlur(14)))
        fr.paste(im, (x, y))
    text(d, "わんこ編・にゃんこ編  A4・各600円", 50, 1390, fill=SUBC)
    return lambda t: fr, 3.2


def ending():
    fr = paper()
    d = ImageDraw.Draw(fr)
    text(d, "ダウンロードして、すぐ印刷", 70, 300, fill=RED)
    text(d, "クリスマスカード(はがきサイズ・飾る用)", 46, 440, fill=SUBC)
    text(d, "犬51種まとめ 800円", 72, 540)
    text(d, "猫23種まとめ 500円", 72, 650)
    arts = ["bernese", "golden", "chatora", "kijishiro"]
    for k, n in enumerate(arts):
        a = Image.open(HERE / f"../templates/xmas/{n}_xmas.jpg").convert("RGB")
        a = a.crop((a.width * 0.12, a.height * 0.12, a.width * 0.88, a.height * 0.88))
        s = 235 / min(a.size)
        a = a.resize((round(a.width * s), round(a.height * s)), Image.LANCZOS)
        a = a.crop(((a.width - 235) // 2, (a.height - 235) // 2, (a.width - 235) // 2 + 235, (a.height - 235) // 2 + 235))
        fr.paste(a, (40 + k * 255, 820))
    text(d, "minne「うちの子あるある」", 70, 1120)
    text(d, "プロフィールのリンクから", 60, 1230, fill=RED)
    text(d, "※ダウンロード商品です。紙のカードはお届けしません", 34, 1350, fill=SUBC)
    return lambda t: fr, 3.8


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        parts = [title()] + [clip(i, tmp) for i in range(len(CLIPS_DEF))] + [calendar(), ending()]
        starts, s = [], 0.0
        for i, (_, dur) in enumerate(parts):
            starts.append(s)
            s += dur - (FADE if i < len(parts) - 1 else 0)
        TOT = s
        OUT = HERE / "video_base/xmas_promo_reel.mp4"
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
