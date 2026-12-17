"""うちの子あるある 2027年カレンダー(A4縦・壁かけ・300dpi・月曜はじまり)の1か月分を作る。
日付は予定を書きこめる枠つき。
使い方: python3 make_calendar.py <月> <絵の画像> "<ひとこと>" "<犬種名>" [左,上,右,下(絵の切り取り)]
  例: python3 make_calendar.py 1 ../templates/originals/bedlington_clean.png "ひつじ年。どっちが羊?" "ベドリントン・テリア" 380,260,1640,1460
出力: calendar/cal2027_<月>.png と .pdf"""
import calendar
import datetime
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).parent
OUT = HERE / "calendar"
YEAR = 2027
W, H = 2480, 3508  # A4 210x297mm, 300dpi
PAPER = (255, 255, 255)
INK = (74, 60, 54)
SUB = (150, 135, 126)
RED = (186, 66, 56)
BLUE = (70, 104, 150)
LINE = (214, 204, 196)
SUNBG = (252, 243, 241)  # 日曜・祝日の枠
SATBG = (243, 246, 250)  # 土曜の枠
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
# 祝日ではない行事(日付の下に、うすい色で小さく)
EVENTS = {
    (2, 3): "節分", (2, 14): "バレンタイン", (3, 3): "ひなまつり", (5, 9): "母の日", (6, 20): "父の日",
    (7, 7): "七夕", (9, 15): "十五夜", (10, 31): "ハロウィン", (12, 25): "クリスマス", (12, 31): "大みそか",
}
EN = ["January", "February", "March", "April", "May", "June", "July", "August",
      "September", "October", "November", "December"]


def font(path, size, wght=None):
    f = ImageFont.truetype(path, size)
    if wght:
        f.set_variation_by_axes([wght])
    return f


def page(month, art, caption, breed, box=None, photo=False, tag="", credit=CREDIT):
    """photo=True: 写真のような絵用。にじませず、角の丸い四角におさめる。tag は出力名につける印。"""
    im = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(im)
    M = 140  # 左右の余白

    # 絵(上の 2200x1480 におさめる)
    a = Image.open(art).convert("RGB")
    if box:
        a = a.crop(box)
    aw, ah = W - M * 2, 1480
    s = min(aw / a.width, ah / a.height)
    a = a.resize((round(a.width * s), round(a.height * s)), Image.LANCZOS)
    if photo:
        # 写真は、はっきりした角の丸い四角にする(四隅だけ少しなめらかに)
        q = 4
        big = Image.new("L", (a.width * q, a.height * q), 0)
        ImageDraw.Draw(big).rounded_rectangle((0, 0, a.width * q - 1, a.height * q - 1), radius=44 * q, fill=255)
        mask = big.resize(a.size, Image.LANCZOS)
    else:
        # 絵の端を、紙の白へふんわりなじませる(絵の紙の色が四角く見えないように)
        fe = 90
        mask = Image.new("L", a.size, 0)
        ImageDraw.Draw(mask).rounded_rectangle((fe, fe, a.width - fe, a.height - fe), radius=fe, fill=255)
        mask = mask.filter(ImageFilter.GaussianBlur(fe / 2))
    im.paste(a, ((W - a.width) // 2, 110 + (ah - a.height) // 2), mask)

    # 月の見出し
    y0 = 1640
    num = font(CORM, 300, 600)
    d.text((M, y0 + 240), str(month), font=num, fill=INK, anchor="ls", features=LNUM)
    nx = M + d.textlength(str(month), font=num, features=LNUM) + 36
    d.text((nx, y0 + 140), EN[month - 1], font=font(CORM, 96, 600), fill=INK, anchor="ls")
    d.text((nx, y0 + 232), str(YEAR), font=font(CORM, 72, 500), fill=SUB, anchor="ls", features=LNUM)
    # ひとことが長いときは、英語の月名にかからないよう小さくする
    ex = nx + d.textlength(EN[month - 1], font=font(CORM, 96, 600))
    cs = 80
    while cs > 50 and d.textlength(caption, font=font(KLEE, cs)) > W - M - ex - 70:
        cs -= 2
    d.text((W - M, y0 + 136), caption, font=font(KLEE, cs), fill=INK, anchor="rs")
    d.text((W - M, y0 + 230), breed, font=font(KLEE, 56), fill=SUB, anchor="rs")

    # 曜日(月曜はじまり)
    top = y0 + 320
    names = ["月", "火", "水", "木", "金", "土", "日"]
    cw = (W - M * 2) / 7
    hf = font(KLEE, 50)
    for i, n in enumerate(names):
        col = RED if n == "日" else BLUE if n == "土" else SUB
        d.text((M + cw * i + cw / 2, top + 44), n, font=hf, fill=col, anchor="mm")
    gtop = top + 90

    # 日付の枠(予定を書きこめる)
    cal = calendar.Calendar(firstweekday=0).monthdayscalendar(YEAR, month)
    rh = (H - 200 - gtop) / len(cal)
    df = font(CORM, 76, 600)
    tf = font(KLEE, 34)
    for r, week in enumerate(cal):
        y = gtop + r * rh
        for i, day in enumerate(week):
            x = M + cw * i
            if not day:
                continue
            hol = HOLIDAYS.get((month, day))
            bg = SUNBG if hol or i == 6 else SATBG if i == 5 else None
            if bg:
                d.rectangle((x, y, x + cw, y + rh), fill=bg)
            col = RED if hol or i == 6 else BLUE if i == 5 else INK
            d.text((x + 22, y + 14), str(day), font=df, fill=col, anchor="la", features=LNUM)
            if hol:
                d.text((x + 24, y + 104), hol, font=tf, fill=RED, anchor="la")
            elif (month, day) in EVENTS:
                d.text((x + 24, y + 104), EVENTS[(month, day)], font=tf, fill=SUB, anchor="la")
    # 枠の線
    for r in range(len(cal) + 1):
        y = gtop + r * rh
        d.line([(M, y), (W - M, y)], fill=LINE, width=3 if r in (0, len(cal)) else 2)
    for i in range(8):
        x = M + cw * i
        d.line([(x, gtop), (x, gtop + rh * len(cal))], fill=LINE, width=3 if i in (0, 7) else 2)

    d.text((W - M, H - 110), credit, font=font(KLEE, 32), fill=SUB, anchor="rs")
    OUT.mkdir(exist_ok=True)
    out = OUT / f"cal{YEAR}{tag}_{month:02d}.png"
    im.save(out)
    im.save(out.with_suffix(".pdf"), resolution=300)
    print("done:", out.name)
    return out


if __name__ == "__main__":
    m, art, cap, breed = int(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4]
    box = tuple(int(v) for v in sys.argv[5].split(",")) if len(sys.argv) > 5 else None
    page(m, art, cap, breed, box)
