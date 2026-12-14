# クリスマスカードのお知らせリール(1080x1920, 約22秒, 音なし)
# カードが1枚ずつ、ふわっと落ちてきて重なっていく。下に犬種・猫種名。
import subprocess, random, math, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = Path(__file__).parent
W, H, FPS = 1080, 1920, 30
FONT = str(HERE / "fonts/KleeOne-SemiBold.ttf")
# python3 make_xmas_reel.py new  → 最初のリールに入っていない子だけのリール(全種そろったお知らせ)
NEW = "new" in sys.argv[1:]
args = [a for a in sys.argv[1:] if a != "new"]
OUT = args[0] if args else str(HERE / ("video_base/xmas_reel_new.mp4" if NEW else "video_base/xmas_reel.mp4"))

JA = {"singapura": "シンガプーラ", "minipin": "ミニチュアピンシャー", "kijishiro": "キジ白", "doberman": "ドーベルマン",
      "siamese": "シャム", "cocker": "コッカースパニエル", "chowchow": "チャウチャウ", "boston": "ボストンテリア",
      "abyssinian": "アビシニアン", "basset": "バセットハウンド", "spitz": "スピッツ", "dachshundlong": "ダックスフンド(ロング)",
      "bengal": "ベンガル", "germanshepherd": "ジャーマンシェパード", "mameshiba": "豆柴", "mainecoon": "メインクーン",
      "dalmatian": "ダルメシアン", "bulldog": "ブルドッグ", "pekingese": "ペキニーズ", "chin": "狆", "bichon": "ビションフリーゼ",
      "chashiro": "茶白", "papillon": "パピヨン", "sphynx": "スフィンクス", "newfoundland": "ニューファンドランド",
      "bernese": "バーニーズ", "stbernard": "セントバーナード", "maltese": "マルチーズ", "schnauzer": "ミニチュアシュナウザー",
      "whitecat": "白猫", "corgi": "コーギー", "beagle": "ビーグル", "golden": "ゴールデンレトリバー", "sabatora": "サバトラ",
      "pomeranian": "ポメラニアン", "dachshund": "ダックスフンド(スムース)", "westie": "ウエスティー",
      "bedlington": "ベドリントンテリア", "russianblue": "ロシアンブルー", "akita": "秋田犬", "pug": "パグ",
      "norwegian": "ノルウェージャン"}

if NEW:
    import make_xmas_bundle as bundle
    ALL = {k: n for k, n, _ in bundle.DOGS + bundle.CATS}
    TOTAL = (len(bundle.DOGS), len(bundle.CATS))
    JA = {k: n for k, n in ALL.items() if k not in JA}

cards = []
for k in JA:
    p = HERE / f"check/postcard_{k}_xmas_full.png"
    if not p.exists():
        p = HERE / f"check/postcard_{k}_xmas_full_yoko.png"
    cards.append((k, p))
random.seed(7)
random.shuffle(cards)

BG = (246, 240, 230)
INTRO, STEP, OUTRO = 2.6, 0.40, (4.0 if NEW else 3.6)
FALL = 0.32
T = INTRO + STEP * len(cards) + OUTRO
CX, CY = W // 2, 1000


def font(s):
    return ImageFont.truetype(FONT, s)


def ctext(d, y, s, size, fill=(90, 60, 45), stroke=0):
    f = font(size)
    w = d.textlength(s, font=f)
    d.text(((W - w) / 2, y), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=BG)


def prep(path, i):
    im = Image.open(path).convert("RGBA")
    if im.width > im.height:
        tw = 860
    else:
        tw = 560
    im = im.resize((tw, round(im.height * tw / im.width)), Image.LANCZOS)
    pad = 40
    sh = Image.new("RGBA", (im.width + pad * 2, im.height + pad * 2), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle((pad + 6, pad + 12, pad + im.width + 6, pad + im.height + 12), fill=(60, 40, 30, 90))
    sh = sh.filter(ImageFilter.GaussianBlur(14))
    sh.alpha_composite(im, (pad, pad))
    ang = random.uniform(-7, 7)
    dx, dy = random.uniform(-70, 70), random.uniform(-35, 35)
    return sh, ang, dx, dy


prepped = [prep(p, i) for i, (k, p) in enumerate(cards)]

# 雪
fl = [dict(x=random.uniform(0, W), y=random.uniform(0, H), r=random.uniform(3, 8), v=random.uniform(50, 120),
           ph=random.uniform(0, 6.3), a=random.uniform(120, 210)) for _ in range(90)]


def snow(fr, t):
    sn = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(sn)
    for f in fl:
        y = (f["y"] + f["v"] * t) % (H + 40) - 20
        x = f["x"] + 20 * math.sin(t * 1.2 + f["ph"])
        d.ellipse((x - f["r"], y - f["r"], x + f["r"], y + f["r"]), fill=(255, 255, 255, int(f["a"])))
    return Image.alpha_composite(fr, sn.filter(ImageFilter.GaussianBlur(1.5)))


def place(base, card, ang, dx, dy, s=1.0, alpha=1.0, yoff=0):
    im = card
    if s != 1.0:
        im = im.resize((round(im.width * s), round(im.height * s)), Image.BILINEAR)
    im = im.rotate(ang, resample=Image.BICUBIC, expand=True)
    if alpha < 1:
        a = im.getchannel("A").point(lambda v: int(v * alpha))
        im.putalpha(a)
    base.alpha_composite(im, (int(CX + dx - im.width / 2), int(CY + dy + yoff - im.height / 2)))


bgimg = Image.new("RGBA", (W, H), BG + (255,))
# 上の見出し(カードが出ている間ずっと)
head = Image.new("RGBA", (W, H), (0, 0, 0, 0))
hd = ImageDraw.Draw(head)
if NEW:
    ctext(hd, 200, "うちの子あるある ぽち袋", 58)
    ctext(hd, 280, "クリスマスカード", 84, fill=(160, 45, 40))
    ctext(hd, 380, "新しい子たち", 84, fill=(160, 45, 40))
else:
    ctext(hd, 200, "うちの子あるある ぽち袋に", 58)
    ctext(hd, 280, "クリスマスカードが", 84, fill=(160, 45, 40))
    ctext(hd, 380, "付きました", 84, fill=(160, 45, 40))

intro = Image.new("RGBA", (W, H), (0, 0, 0, 0))
idr = ImageDraw.Draw(intro)
if NEW:
    ctext(idr, 640, "うちの子あるある", 70)
    ctext(idr, 760, "印刷して作る ぽち袋の", 70)
    ctext(idr, 930, "クリスマスカード", 104, fill=(160, 45, 40))
    ctext(idr, 1060, f"{len(cards)}種類 追加", 104, fill=(160, 45, 40))
    ctext(idr, 1260, "追加料金なし・同じ 600円", 64)
else:
    ctext(idr, 640, "うちの子あるある", 70)
    ctext(idr, 760, "印刷して作る ぽち袋に", 70)
    ctext(idr, 930, "クリスマスカードが", 104, fill=(160, 45, 40))
    ctext(idr, 1060, "付きました", 104, fill=(160, 45, 40))
    ctext(idr, 1260, "追加料金なし・同じ 600円", 64)

outro = Image.new("RGBA", (W, H), (0, 0, 0, 0))
od = ImageDraw.Draw(outro)
od.rounded_rectangle((90, 560, W - 90, 1420), radius=40, fill=(255, 252, 247, 255))
if NEW:
    ctext(od, 630, "犬・猫 ぜんぶで", 64)
    ctext(od, 730, f"{sum(TOTAL)} 種類 そろいました", 96, fill=(160, 45, 40))
    ctext(od, 880, "カードだけのまとめも", 58)
    ctext(od, 970, f"犬{TOTAL[0]}種・猫{TOTAL[1]}種(12/25まで)", 58)
    ctext(od, 1180, "minne「うちの子あるある」", 62)
    ctext(od, 1270, "で販売中", 62)
else:
    ctext(od, 640, "飾れるカード + お手紙用カード", 58)
    ctext(od, 740, "2種類が ぽち袋のセットに", 58)
    ctext(od, 880, f"いま {len(cards)} 種類", 96, fill=(160, 45, 40))
    ctext(od, 1010, "ほかの子も 続々追加中", 64)
    ctext(od, 1180, "minne「うちの子あるある」", 62)
    ctext(od, 1270, "で販売中", 62)

GREAT = ImageFont.truetype(str(HERE / "fonts/GreatVibes-Regular.ttf"), 150)


def merry(fr, alpha):
    l = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(l)
    s = "Merry Christmas"
    w = d.textlength(s, font=GREAT)
    d.text(((W - w) / 2, 330), s, font=GREAT, fill=(150, 60, 50, int(255 * alpha)))
    fr.alpha_composite(l)


pile = bgimg.copy()
landed = 0
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                      "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "19", "-movflags", "+faststart", OUT],
                     stdin=subprocess.PIPE)
N = int(T * FPS)
for n in range(N):
    t = n / FPS
    if t < INTRO:
        fr = bgimg.copy()
        merry(fr, min(1, t / 0.6))
        a = min(1, t / 0.5)
        lay = intro.copy()
        lay.putalpha(lay.getchannel("A").point(lambda v: int(v * a)))
        fr.alpha_composite(lay)
        fr = snow(fr, t)
    else:
        tc = t - INTRO
        idx = min(len(cards), int(tc / STEP) + 1)
        while landed < idx - 1:
            c, ang, dx, dy = prepped[landed]
            place(pile, c, ang, dx, dy)
            landed += 1
        fr = pile.copy()
        if idx <= len(cards) and tc < STEP * len(cards):
            c, ang, dx, dy = prepped[idx - 1]
            u = min(1, (tc - (idx - 1) * STEP) / FALL)
            e = 1 - (1 - u) ** 3
            place(fr, c, ang * e + 12 * (1 - e), dx, dy, s=1.12 - 0.12 * e, alpha=min(1, u * 2.5), yoff=-120 * (1 - e))
            name = JA[cards[idx - 1][0]]
        else:
            while landed < len(cards):
                c, ang, dx, dy = prepped[landed]
                place(pile, c, ang, dx, dy)
                landed += 1
            fr = pile.copy()
            name = None
        fr.alpha_composite(head)
        if name:
            d = ImageDraw.Draw(fr)
            fs = 70
            while d.textlength(name, font=font(fs)) > W - 200:
                fs -= 2
            f = font(fs)
            b = d.textbbox((0, 0), name, font=f)
            w = b[2] - b[0]
            d.rounded_rectangle(((W - w) / 2 - 45, 1480, (W + w) / 2 + 45, 1585), radius=52, fill=(160, 45, 40))
            d.text(((W - w) / 2 - b[0], 1532 - (b[1] + b[3]) / 2), name, font=f, fill="white")
        to = t - (INTRO + STEP * len(cards))
        if to > 0:
            a = min(1, to / 0.5)
            lay = outro.copy()
            lay.putalpha(lay.getchannel("A").point(lambda v: int(v * a)))
            fr.alpha_composite(lay)
        fr = snow(fr, t)
    p.stdin.write(fr.convert("RGB").tobytes())
p.stdin.close()
p.wait()
print("done", OUT, round(T, 1), "s")
