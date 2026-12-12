"""リールの後ろに「ポストカード」「あけおめ動画」「セットの案内」をつなげる。

使い方: python3 make_reel_extend.py <key> <日本語名>
  入力: video_base/<key>_reel.mp4(10秒のリール)、scene_<key>_postcard_note.jpg、
        greeting/<key>_akeome_mihon.mp4、listing_<key>_1.jpg
  出力: video_base/<key>_reel_long.mp4(約21秒)
"""
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).parent
W, H, FPS = 1080, 1920, 30
FONT = str(HERE / "fonts/Yomogi-Regular.ttf")
BEIGE = (239, 232, 224)
BROWN = (70, 50, 40)


def text(d, s, size, y, fill="white", stroke=4):
    f = ImageFont.truetype(FONT, size)
    w = d.textlength(s, font=f)
    d.text(((W - w) / 2, y), s, font=f, fill=fill,
           stroke_width=stroke, stroke_fill=BROWN if stroke else None)


def run(args):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *args], check=True)


def main(key, name):
    tmp = Path(tempfile.mkdtemp())
    enc = ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-r", str(FPS)]

    # A: いまのリール
    run(["-i", str(HERE / f"video_base/{key}_reel.mp4"), "-an", *enc, str(tmp / "a.mp4")])

    # B: ポストカード(机の写真がゆっくり寄る)4秒
    sc = Image.open(HERE / f"scene_{key}_postcard_note.jpg").convert("RGB")
    bg = sc.resize((H, H)).crop(((H - W) // 2, 0, (H - W) // 2 + W, H)).filter(ImageFilter.BoxBlur(30))
    bg.save(tmp / "b_bg.png")
    sc.resize((1254, 1254)).save(tmp / "b_sq.png")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    text(d, "ぽち袋と同じ絵の", 84, 210)
    text(d, "ポストカードも", 92, 310)
    text(d, "飾る用・お手紙用の2種類", 64, 1620)
    ov.save(tmp / "b_tx.png")
    n = 4 * FPS
    run(["-loop", "1", "-i", str(tmp / "b_bg.png"), "-loop", "1", "-i", str(tmp / "b_sq.png"),
         "-i", str(tmp / "b_tx.png"), "-filter_complex",
         f"[1]scale=2508:2508,zoompan=z='1+0.06*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x1080:fps={FPS}[sq];"
         f"[0][sq]overlay=0:420[v];[v][2]overlay=0:0",
         "-t", "4", *enc, str(tmp / "b.mp4")])

    # C: あけおめ動画(見本を小さめに)5秒
    bgc = Image.new("RGB", (W, H), BEIGE)
    bgc.save(tmp / "c_bg.png")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    text(d, "動く「あけおめ動画」も", 80, 120, fill=BROWN, stroke=0)
    text(d, "LINEでそのまま送れます", 60, 1790, fill=BROWN, stroke=0)
    ov.save(tmp / "c_tx.png")
    vw, vh = 864, 1536
    run(["-loop", "1", "-i", str(tmp / "c_bg.png"), "-stream_loop", "-1",
         "-i", str(HERE / f"greeting/{key}_akeome_mihon.mp4"), "-i", str(tmp / "c_tx.png"),
         "-filter_complex",
         f"[1]scale={vw}:{vh},pad={vw + 8}:{vh + 8}:4:4:color=0x463228[m];"
         f"[0][m]overlay=(W-w)/2:230[v];[v][2]overlay=0:0",
         "-t", "5", "-an", *enc, str(tmp / "c.mp4")])

    # D: セットの案内 3秒
    card = Image.new("RGB", (W, H), BEIGE)
    sample = Image.open(HERE / f"listing_{key}_1.jpg").convert("RGB").resize((920, 920), Image.LANCZOS)
    card.paste(sample, ((W - 920) // 2, 460))
    d = ImageDraw.Draw(card)
    text(d, f"{name}の", 84, 170, fill=BROWN, stroke=0)
    text(d, "ぽち袋・ポストカード・あけおめ動画", 62, 290, fill=BROWN, stroke=0)
    text(d, "minne で販売中", 84, 1460, fill=BROWN, stroke=0)
    text(d, "プロフィールのリンクから", 60, 1590, fill=BROWN, stroke=0)
    card.save(tmp / "d.png")
    run(["-loop", "1", "-i", str(tmp / "d.png"), "-t", "3", *enc, str(tmp / "d.mp4")])

    # つなぐ(0.4秒のフェード)
    da = 10.0
    out = HERE / f"video_base/{key}_reel_long.mp4"
    run(["-i", str(tmp / "a.mp4"), "-i", str(tmp / "b.mp4"), "-i", str(tmp / "c.mp4"), "-i", str(tmp / "d.mp4"),
         "-filter_complex",
         f"[0][1]xfade=transition=fade:duration=0.4:offset={da - 0.4}[x1];"
         f"[x1][2]xfade=transition=fade:duration=0.4:offset={da + 4 - 0.8}[x2];"
         f"[x2][3]xfade=transition=fade:duration=0.4:offset={da + 9 - 1.2}",
         *enc, "-movflags", "+faststart", str(out)])
    print("done:", out.name)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
