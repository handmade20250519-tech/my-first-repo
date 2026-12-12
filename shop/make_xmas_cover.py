"""クリスマス期間の商品画像1枚目: クリスマスカード(絵いっぱいの方)を手前に大きく、ぽち袋(おとしだま)をうしろに。
make_covers.py と同じ配置ルール(ダウンロード商品マークは左上、右下はハートボタン用に空ける)。
出力: listing_<名前>_1_xmas.jpg(12/25がすぎたら listing_<名前>_1.jpg に戻す)
使い方: python3 make_xmas_cover.py singapura minipin ..."""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

from make_covers import BG, INK, ROOT, S, cells, f

RED = (160, 50, 40)


def make(name):
    otoshi = cells(name)[1]
    yoko = (ROOT / f"check/postcard_{name}_xmas_full_yoko.png").exists()
    xmas = Image.open(ROOT / f"check/postcard_{name}_xmas_full{'_yoko' if yoko else ''}.png").convert("RGB")
    c = Image.new("RGBA", (S, S), BG + (255,))
    d = ImageDraw.Draw(c)

    def card(im, w=None, h=None, angle=0):
        if w:
            h = int(im.height * w / im.width)
        else:
            w = int(im.width * h / im.height)
        im = im.resize((w, h), Image.LANCZOS).convert("RGBA")
        return im.rotate(angle, expand=True, resample=Image.BICUBIC)

    def put(im, x, y):
        sh = Image.new("RGBA", c.size, (0, 0, 0, 0))
        a = im.getchannel("A").point(lambda v: 70 if v else 0)
        sh.paste((60, 45, 30, 255), (x + 14, y + 20), a)
        c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
        c.alpha_composite(im, (x, y))

    if yoko:  # 横長カードは左上に大きく、袋は右うしろ
        put(card(otoshi, h=1060, angle=-4), 1250, 470)
        put(card(xmas, w=1300, angle=2), 60, 360)
    else:  # 縦長カードは左に大きく、袋は右うしろ
        put(card(otoshi, h=1150, angle=-6), 1080, 360)
        put(card(xmas, h=1420, angle=3), 170, 230)
    badge = Image.open(ROOT.parent / "templates/listing/badge_download.png")
    c.alpha_composite(badge, (60, 22))
    d.text((110, S - 215), "印刷して作る ぽち袋", font=f(78), fill=INK)
    d.text((110, S - 120), "＋ クリスマスカード付き", font=f(62), fill=RED)
    d.text((S - 60, 50), "デザイン見本", font=f(44), fill=INK, anchor="ra")
    out = ROOT / f"listing_{name}_1_xmas.jpg"
    c.convert("RGB").save(out, quality=90)
    print("done", out.name)


if __name__ == "__main__":
    for n in sys.argv[1:]:
        make(n)
