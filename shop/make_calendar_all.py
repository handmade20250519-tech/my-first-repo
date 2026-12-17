"""2027年カレンダー(犬)を全部まとめて作り直す: 12か月 → 表紙 → まとめPDF → 出品画像 → ZIP。
使い方: python3 make_calendar_all.py"""
import subprocess
import sys
import zipfile

import make_calendar as mc

T = "../templates/"
PAGES = [
    (1, "calendar/bedlington_01.jpg", "ひつじ年。どっちが羊?", "ベドリントン・テリア"),
    (2, "calendar/shiba_02.jpg", "鬼の役は、やりません。", "柴犬"),
    (3, "calendar/chin_03.jpg", "わたしも、おひなさま。", "狆(ちん)"),
    (4, "calendar/spitz_04.jpg", "桜吹雪、あびてます。", "日本スピッツ"),
    (5, "calendar/chihuahua_05.jpg", "空に、でっかい魚がいる！", "チワワ"),
    (6, "calendar/toypoodle_06.jpg", "雨の日の散歩は、また今度。", "トイプードル"),
    (7, "calendar/labrador_07.jpg", "ねがいごと、もうすぐかないそう。", "ラブラドール・レトリーバー"),
    (8, "calendar/frenchbulldog_08.jpg", "ひんやりマットから、うごけません。", "フレンチ・ブルドッグ"),
    (9, "calendar/wire_09.jpg", "おだんご、ひとつだけ……。", "ワイヤーヘアード・ダックスフンド"),
    (10, "calendar/pomeranian_10.jpg", "かぼちゃのまま、固まりました。", "ポメラニアン"),
    (11, "calendar/corgi_11.jpg", "落ち葉のなかから、こんにちは。", "ウェルシュ・コーギー"),
    (12, "xmas/golden_xmas.jpg", "サンタさん、これにもプレゼントお願いします。", "ゴールデン・レトリーバー"),
]


if __name__ == "__main__":
    for m, art, cap, breed in PAGES:
        mc.page(m, T + art, cap, breed)
    for script in ("make_calendar_cover.py", "make_calendar_book.py", "make_calendar_listing.py"):
        subprocess.run([sys.executable, script], check=True)
    pdf = mc.OUT / f"uchinoko_calendar{mc.YEAR}_dogs.pdf"
    zp = pdf.with_suffix(".zip")
    with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(pdf, pdf.name)
    print("done:", zp.name, f"{zp.stat().st_size / 1e6:.1f}MB")
