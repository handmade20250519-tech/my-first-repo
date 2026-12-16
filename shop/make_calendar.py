"""うちの子あるある 2027年カレンダー(はがきサイズ縦・300dpi)の1か月分を作る。
使い方: python3 make_calendar.py <月> <絵の画像> "<ひとこと>" "<犬種名>" [左,上,右,下(絵の切り取り)] [mon]
  例: python3 make_calendar.py 1 ../templates/originals/bedlington_clean.png "ひつじ年。どっちが羊?" "ベドリントン・テリア" 380,260,1640,1460
出力: calendar/cal2027_<月>.png と .pdf"""
import calendar
import datetime
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).parent
OUT = HERE / "calendar"
YEAR = 2027
W, H = 1181, 1748  # 100x148mm, 300dpi
PAPER = (255, 255, 255)
INK = (74, 60, 54)
SUB = (150, 135, 126)
RED = (186, 66, 56)
BLUE = (70, 104, 150)
LINE = (226, 218, 210)
KLEE = str(HERE / "fonts/KleeOne-SemiBold.ttf")
CORM = str(HERE / "fonts/CormorantGaramond-Variable.ttf")
CREDIT = "illust: うちの子あるある  minne.com/@manasora193"

# 2027年の祝日(内閣府「国民の祝日」。春分・秋分は国立天文台の暦要項による)
HOLIDAYS = {
    (1, 1): "元日", (1, 11): "成人の日", (2, 11): "建国記念の日", (2, 23): "天皇誕生日",
    (3, 21): "春分の日", (3, 22): "振替休日", (4, 29): "昭和の日",
    (5, 3): "憲法記念日", (5, 4): "みどりの日", (5, 5): "こどもの日",
    (7, 19): "海の日", (8, 11): "山の日", (9, 20): "敬老の日", (9, 23): "秋分の日",
    (10, 11): "スポーツの日", (11, 3): "文化の日", (11, 23): "勤労感謝の日",
}
LNUM = ["lnum"]  # Cormorant の数字を、ふつうの形(1 が I に見えない)にする
EN = ["January", "February", "March", "April", "May", "June", "July", "August",
      "September", "October", "November", "December"]


def font(path, size, wght=None):
    f = ImageFont.truetype(path, size)
    if wght:
        f.set_variation_by_axes([wght])
    return f


def page(month, art, caption, breed, box=None, monday=False):
    im = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(im)

    # 絵(上の 1081x820 におさめる)
    a = Image.open(art).convert("RGB")
    if box:
        a = a.crop(box)
    aw, ah = 1081, 820
    s = min(aw / a.width, ah / a.height)
    a = a.resize((round(a.width * s), round(a.height * s)), Image.LANCZOS)
    im.paste(a, ((W - a.width) // 2, 40 + (ah - a.height) // 2))

    # 月の見出し
    y0 = 890
    num = font(CORM, 150, 600)
    d.text((70, y0 + 120), str(month), font=num, fill=INK, anchor="ls", features=LNUM)
    nx = 70 + d.textlength(str(month), font=num, features=LNUM) + 18
    d.text((nx, y0 + 70), EN[month - 1], font=font(CORM, 46, 600), fill=INK, anchor="ls")
    d.text((nx, y0 + 116), str(YEAR), font=font(CORM, 36, 500), fill=SUB, anchor="ls", features=LNUM)
    d.text((W - 70, y0 + 66), caption, font=font(KLEE, 38), fill=INK, anchor="rs")
    d.text((W - 70, y0 + 114), breed, font=font(KLEE, 28), fill=SUB, anchor="rs")

    # 日付
    top = y0 + 160
    names = ["月", "火", "水", "木", "金", "土", "日"] if monday else ["日", "月", "火", "水", "木", "金", "土"]
    cal = calendar.Calendar(firstweekday=0 if monday else 6).monthdayscalendar(YEAR, month)
    left, cw = 70, (W - 140) / 7
    rows = len(cal)
    rh = min(112, (H - 70 - (top + 58)) / rows)
    hf = font(KLEE, 28)
    for i, n in enumerate(names):
        col = RED if n == "日" else BLUE if n == "土" else SUB
        d.text((left + cw * i + cw / 2, top + 30), n, font=hf, fill=col, anchor="mm")
    d.line([(left, top + 56), (W - left, top + 56)], fill=LINE, width=2)
    df = font(CORM, 54, 600)
    tf = font(KLEE, 20)
    for r, week in enumerate(cal):
        y = top + 64 + r * rh
        for i, day in enumerate(week):
            if not day:
                continue
            wd = datetime.date(YEAR, month, day).weekday()  # 月=0 … 日=6
            hol = HOLIDAYS.get((month, day))
            col = RED if hol or wd == 6 else BLUE if wd == 5 else INK
            cx = left + cw * i + cw / 2
            d.text((cx, y + 44), str(day), font=df, fill=col, anchor="mm", features=LNUM)
            if hol:
                d.text((cx, y + 88), hol, font=tf, fill=RED, anchor="mm")
        d.line([(left, y + rh - 4), (W - left, y + rh - 4)], fill=LINE, width=1)

    d.text((W - 70, H - 32), CREDIT, font=font(KLEE, 16), fill=SUB, anchor="rs")
    OUT.mkdir(exist_ok=True)
    out = OUT / f"cal{YEAR}_{month:02d}.png"
    im.save(out)
    im.save(out.with_suffix(".pdf"), resolution=300)
    print("done:", out.name)
    return out


if __name__ == "__main__":
    m, art, cap, breed = int(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4]
    box = tuple(int(v) for v in sys.argv[5].split(",")) if len(sys.argv) > 5 and "," in sys.argv[5] else None
    page(m, art, cap, breed, box, monday="mon" in sys.argv[5:])
