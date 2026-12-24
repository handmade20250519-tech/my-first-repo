"""オーダー商品の画像: もとの写真 → できた絵(ケレブ)。2000x2000。"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
from make_listing_extra import BG, INK, RED, S, shadow_paste

ROOT = Path(__file__).parent
D = ROOT / "order_samples/caleb"
KLEE = str(ROOT / "fonts/KleeOne-SemiBold.ttf")


def f(n):
    return ImageFont.truetype(KLEE, n)


def ctext(d, y, s, font, fill=INK, cx=S // 2):
    w = d.textlength(s, font=font)
    d.text((cx - w / 2, y), s, font=font, fill=fill)


def main():
    c = Image.new("RGBA", (S, S), BG + (255,))
    d = ImageDraw.Draw(c)
    ctext(d, 110, "写真から、こんな絵に", f(120))
    ctext(d, 270, "うちの子の「あるある」を、墨と淡い水彩の雰囲気で", f(56))
    W, H = 790, 1053
    photo = Image.open(D / "photo_front_long.jpg").convert("RGB")
    # 犬が真ん中に来るように縦長に切り出す
    pw, ph = photo.size
    cw = int(ph * W / H)
    x0 = max(0, min(pw - cw, 690 - cw // 2))
    photo = ImageOps.fit(photo.crop((x0, 0, x0 + cw, ph)), (W, H), Image.LANCZOS)
    paint = ImageOps.fit(Image.open(D / "painting_walk.jpg").convert("RGB"), (W, H), Image.LANCZOS)
    y = 400
    shadow_paste(c, photo, 110, y)
    shadow_paste(c, paint, S - 110 - W, y)
    d = ImageDraw.Draw(c)
    # 矢印
    ay = y + H // 2
    d.polygon([(945, ay - 50), (1055, ay), (945, ay + 50)], fill=RED)
    ctext(d, y + H + 40, "もとの写真", f(60), cx=110 + W // 2)
    ctext(d, y + H + 40, "できた絵", f(60), cx=S - 110 - W // 2)
    ctext(d, 1640, "見本:ワイヤーダックスのケレブ(ショップの子)", f(58))
    ctext(d, 1740, "「散歩中、カメラに鼻からせまってくる」", f(58), fill=RED)
    ctext(d, 1860, "※画像生成AI(Google Gemini)を使って仕上げたデジタルアートです", f(42))
    out = ROOT / "listing_order_sample_caleb.jpg"
    c.convert("RGB").save(out, quality=92)
    print(out)


if __name__ == "__main__":
    main()
