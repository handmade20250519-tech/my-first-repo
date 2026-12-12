"""MIX犬6匹のリール: Geminiの横長動画 → 1匹ずつ(実写版と絵のステッカー) → 6匹の案内。
使い方: python3 make_mix_reel.py  → video_base/mix6_reel.mp4
"""
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).parent
W, H, FPS = 1080, 1920, 30
FONT = str(HERE / "fonts/Yomogi-Regular.ttf")
BEIGE = (239, 232, 224)
BROWN = (70, 50, 40)
PAIRS = [("japaneseshirophoto", "japaneseshiro"), ("blackwhitemixphoto", "blackwhitemix"),
         ("taremimixphoto", "taremimix"), ("toramixphoto", "toramix"),
         ("maromixphoto", "maromix"), ("japanesemixphoto", "japanesemix")]
SLIDE = 1.5


def text(d, s, size, y, fill="white", stroke=4):
    f = ImageFont.truetype(FONT, size)
    w = d.textlength(s, font=f)
    d.text(((W - w) / 2, y), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=BROWN if stroke else None)


def sticker(name, box):
    st = Image.open(HERE / f"suzuri/{name}_sticker.png").convert("RGBA")
    s = min(box[0] / st.width, box[1] / st.height)
    return st.resize((round(st.width * s), round(st.height * s)), Image.LANCZOS)


def put(bg, st, cx, cy):
    x, y = round(cx - st.width / 2), round(cy - st.height / 2)
    sh = Image.new("RGBA", st.size, (0, 0, 0, 0))
    sh.putalpha(st.split()[3].point(lambda v: int(v * 0.22)))
    layer = Image.new("RGBA", bg.size, (0, 0, 0, 0))
    layer.paste(sh, (x + 6, y + 12), sh)
    bg.alpha_composite(layer.filter(ImageFilter.GaussianBlur(14)))
    bg.alpha_composite(st, (x, y))


def run(args):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *args], check=True)


def main():
    tmp = Path(tempfile.mkdtemp())
    enc = ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-r", str(FPS)]

    # A: Geminiの動画(横長のまま真ん中に。上下はぼかし)
    for i, top in enumerate(["それ、ぼくの！", "…やっぱりぼくの"]):
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        text(d, top, 96, 400)
        text(d, "世界一かわいいのは", 64, 1360)
        text(d, "うちのMIX", 96, 1450)
        ov.save(tmp / f"a{i}.png")
    T = 5.5
    run(["-i", str(HERE / "video_base/mix6_reel_raw.mp4"), "-i", str(tmp / "a0.png"), "-i", str(tmp / "a1.png"),
         "-filter_complex",
         "[0]split[a][b];[a]scale=-2:1920,crop=1080:1920,boxblur=30:3,eq=brightness=0.02[bg];"
         "[b]scale=1080:-2[v0];[bg][v0]overlay=0:(H-h)/2[v];"
         f"[v][1]overlay=0:0:enable='lt(t,{T})'[v1];[v1][2]overlay=0:0:enable='gte(t,{T})'",
         "-an", *enc, str(tmp / "a.mp4")])

    # B: 1匹ずつ(左に実写版、右に絵)
    files = []
    for i, (photo, paint) in enumerate(PAIRS):
        bg = Image.new("RGBA", (W, H), BEIGE + (255,))
        d = ImageDraw.Draw(bg)
        text(d, "SUZURIのステッカー", 72, 230, fill=BROWN, stroke=0)
        text(d, f"{i + 1} / 6", 52, 330, fill=BROWN, stroke=0)
        put(bg, sticker(photo, (480, 980)), 280, 960)
        put(bg, sticker(paint, (480, 980)), 800, 960)
        f = ImageFont.truetype(FONT, 56)
        for cx, s in [(280, "写真"), (800, "絵")]:
            d.text((cx, 1530), s, font=f, fill=BROWN, anchor="ma")
        text(d, "どちらも選べます", 60, 1680, fill=BROWN, stroke=0)
        p = tmp / f"b{i}.png"
        bg.convert("RGB").save(p)
        files.append(p)

    # C: 6匹の写真ステッカーを並べた案内
    card = Image.new("RGBA", (W, H), BEIGE + (255,))
    d = ImageDraw.Draw(card)
    text(d, "世界一かわいいのは", 72, 170, fill=BROWN, stroke=0)
    text(d, "うちのMIX", 110, 270, fill=BROWN, stroke=0)
    for j, (photo, _) in enumerate(PAIRS):
        put(card, sticker(photo, (320, 470)), 190 + (j % 3) * 350, 700 + (j // 3) * 520)
    text(d, "SUZURIでステッカー販売中", 68, 1560, fill=BROWN, stroke=0)
    text(d, "プロフィールのリンクから", 56, 1670, fill=BROWN, stroke=0)
    card.convert("RGB").save(tmp / "c.png")

    lst = tmp / "slides.txt"
    lines = []
    for p in files:
        lines += [f"file '{p}'", f"duration {SLIDE}"]
    lines += [f"file '{tmp / 'c.png'}'", "duration 3.5", f"file '{tmp / 'c.png'}'"]
    lst.write_text("\n".join(lines) + "\n")
    run(["-f", "concat", "-safe", "0", "-i", str(lst), "-vf", f"fps={FPS},format=yuv420p", *enc, str(tmp / "bc.mp4")])

    out = HERE / "video_base/mix6_reel.mp4"
    dur_a = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                  str(tmp / "a.mp4")], capture_output=True, text=True).stdout)
    run(["-i", str(tmp / "a.mp4"), "-i", str(tmp / "bc.mp4"), "-filter_complex",
         f"[0][1]xfade=transition=fade:duration=0.4:offset={dur_a - 0.4}", *enc, "-movflags", "+faststart", str(out)])
    print("done:", out.name)


if __name__ == "__main__":
    main()
