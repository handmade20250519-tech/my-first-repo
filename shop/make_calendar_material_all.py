"""2027年カレンダー第2弾「季節の素材でできた犬」を作る。
使い方: python3 make_calendar_material_all.py
出力: calendar/cal2027m_01.png ... (写真用の型: にじませず、角の丸い四角)"""
import make_calendar as mc

T = "../templates/calendar_material/"
CREDIT = "art: うちの子あるある  minne.com/@manasora193"
PAGES = [
    (1, "bedlington_snow_01.jpg", "ひつじ年。とけるまえに、見てください。", "ベドリントン・テリア ・ 雪"),
    (2, "shiba_wagashi_02.jpg", "おいしいよ！たべてみて。", "柴犬 ・ 練り切り"),
    (3, "chin_silk_03.jpg", "おひなさまよりかわいいんだから。", "狆(ちん) ・ 絹糸"),
    (4, "spitz_sakura_04.jpg", "風がふくと、ちょっと散ります。", "日本スピッツ ・ 桜の花びら"),
    (5, "chihuahua_chirimen_05.jpg", "かぶと、にあってますか？", "チワワ ・ ちりめん細工"),
    (6, "toypoodle_hydrangea_06.jpg", "雨のおさんぽもへいきだもん！", "トイプードル ・ あじさい"),
    (7, "labrador_water_07.jpg", "水とひとつになるよ！！", "ラブラドール・レトリーバー ・ 水"),
    (8, "frenchbulldog_kakigori_08.jpg", "あつい夏はこれっきゃないっしょ！", "フレンチ・ブルドッグ ・ かき氷"),
    (9, "wire_susuki_09.jpg", "ススキのふわふわがぼくのふわふわ。", "ワイヤーヘアード・ダックスフンド ・ すすき"),
    (10, "pomeranian_pumpkin_10.jpg", "みどりのぼうし、かっこいいでしょ！", "ポメラニアン ・ かぼちゃ"),
    (11, "corgi_momiji_11.jpg", "落ち葉をあつめたら、こうなりました。", "ウェルシュ・コーギー ・ もみじと銀杏"),
    (12, "golden_lights_12.jpg", "サンタさんに、見つけてもらえるように。", "ゴールデン・レトリーバー ・ 金色の灯り"),
]

if __name__ == "__main__":
    import subprocess, sys, zipfile
    for m, art, cap, breed in PAGES:
        mc.page(m, T + art, cap, breed, photo=True, tag="m", credit=CREDIT)
    # 表紙 → まとめPDF → 出品画像 → ZIP
    subprocess.run([sys.executable, "make_calendar_material_cover.py"], check=True)
    subprocess.run([sys.executable, "make_calendar_book.py", "m", "material"], check=True)
    subprocess.run([sys.executable, "make_calendar_material_listing.py"], check=True)
    pdf = mc.OUT / f"uchinoko_calendar{mc.YEAR}_dogs_material.pdf"
    zp = pdf.with_suffix(".zip")
    with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(pdf, pdf.name)
    print("done:", zp.name, f"{zp.stat().st_size / 1e6:.1f}MB")
