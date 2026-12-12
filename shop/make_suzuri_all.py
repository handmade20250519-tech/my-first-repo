"""SUZURIの画像を、犬種・猫種ごとにまとめて作る。
元絵(templates/originals)があればそれを、なければ動画用の画像(video_base/<名前>_video_base.png)を使う。
1種類ごとに: <名前>_suzuri.png → _text.png / _text_clear.png(スマホケース) → _text_goods.png(トート・マグ) → _sticker.png
使い方: python3 make_suzuri_all.py [名前 …](省略するとBREEDSの全部。作ってあるものも作り直す)"""
import sys
from pathlib import Path
from PIL import Image
import make_suzuri_png as sp, make_suzuri_text as st, make_suzuri_sticker as sk

HERE = Path(__file__).parent
ORIG = HERE.parent / "templates" / "originals"
BREEDS = {  # 名前: 文字に入れる犬種・猫種名
    "abyssinian": "アビシニアン", "afghan": "アフガンハウンド", "americanshorthair": "アメリカンショートヘア",
    "basset": "バセットハウンド", "beagle": "ビーグル", "bedlington": "ベドリントンテリア", "bengal": "ベンガル",
    "bordercollie": "ボーダーコリー", "borzoi": "ボルゾイ", "boston": "ボストンテリア", "bulldog": "ブルドッグ",
    "cavalier": "キャバリア", "chipoo": "チワプー", "chowchow": "チャウチャウ", "cocker": "コッカースパニエル",
    "corgi": "コーギー", "dachshund": "スムースダックス", "dachshundlong": "ロングダックス", "wire": "ワイヤーダックス",
    "dalmatian": "ダルメシアン", "frenchbulldog": "フレンチブルドッグ", "germanshepherd": "ジャーマンシェパード",
    "kijitora": "キジトラ", "labrador": "ラブラドール", "mainecoon": "メインクーン", "maltese": "マルチーズ",
    "mameshiba": "豆柴", "pekingese": "ペキニーズ", "pomeranian": "ポメラニアン", "sabatora": "サバトラ",
    "schnauzer": "シュナウザー", "sheltie": "シェルティ", "shihtzu": "シーズー", "siamese": "シャム",
    "spitz": "スピッツ", "westie": "ウエスティ", "whitecat": "白猫", "yorkie": "ヨーキー",
    # 元絵がなく、動画用の画像から作るもの(少しやわらかい仕上がり)
    "akita": "秋田犬", "bernese": "バーニーズ", "bichon": "ビションフリーゼ", "british": "ブリティッシュショートヘア",
    "chashiro": "茶白", "chatora": "茶トラ", "hachiware": "ハチワレ", "italiangreyhound": "イタグレ",
    "maltipoo": "マルプー", "mike": "三毛猫", "newfoundland": "ニューファンドランド", "papillon": "パピヨン",
    "samoyed": "サモエド", "shiba": "柴犬", "sphynx": "スフィンクス", "stbernard": "セントバーナード",
    "toypoodle": "トイプードル",
    # 2026-11-30 ユーザーが送った元絵(templates/originals)
    "chin": "狆", "sabi": "サビ猫", "pug": "パグ", "scottish": "スコティッシュフォールド", "chihuahua": "チワワ",
    "russianblue": "ロシアンブルー", "norwegian": "ノルウェージャン", "husky": "ハスキー",
    "munchkin": "マンチカン", "kuroneko": "黒猫",
    # 2026-12-07 かっこいい・かわいい姿(あるあるではない)。毛のタイプ・毛色違い
    "jacksmooth": "スムースジャック", "jackrough": "ラフジャック", "jackbroken": "ブロークンジャック",
    "labblack": "ブラックラブ", "labchoco": "チョコラブ", "labyellow": "イエローラブ", "doberman": "ドーベルマン", "bassetphoto": "バセットハウンド", "kijishiro": "キジ白", "minipin": "ミニピン", "minipinsolo": "ミニピン", "singapura": "シンガプーラ", "japanesemix": "MIX", "ragdoll": "ラグドール", "japaneseshiro": "白いMIX", "japaneseshirophoto": "白いMIX", "blackwhitemixphoto": "黒白MIX", "blackwhitemix": "黒白MIX", "taremimixphoto": "たれ耳MIX", "taremimix": "たれ耳MIX", "toramixphoto": "トラ毛MIX", "toramix": "トラ毛MIX", "maromixphoto": "まろ眉MIX", "maromix": "まろ眉MIX", "japanesemixphoto": "MIX",  # ステッカーはボールなしの正面の絵(2026-12-10 ユーザーの希望)
    "britishphoto": "ブリティッシュショートヘア", "scottishphoto": "スコティッシュフォールド", "pekingesephoto": "ペキニーズ", "bulldogphoto": "ブルドッグ", "ragdollphoto": "ラグドール", "golden": "ゴールデンレトリバー", "greatdane": "グレートデーン", "jackrussell": "ジャックラッセル",  # 元絵はポストカードのPDFの中の画像(ライブラリには小さい画像しか残っていなかった)
}


def source(name):
    for suf in ("_cut.png", "_flip.png", "_noname.png", "_clean.png", ".jpg", ".png"):  # ぽち袋と同じ向き・名前を消したものを先に
        p = ORIG / f"{name}{suf}"
        if p.exists():
            return p
    return HERE / "video_base" / f"{name}_video_base.png"


def goods(name):
    im = Image.open(HERE / "suzuri" / f"{name}_text.png")
    x0, y0, x1, y1 = im.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
    m = 40
    im.crop((max(x0 - m, 0), max(y0 - m, 0), min(x1 + m, im.width), min(y1 + m, im.height))).save(
        HERE / "suzuri" / f"{name}_text_goods.png")


def one(name):
    src = source(name)
    if src.name.endswith(("_noname.png", "_cut.png")):
        sp.main(src, name)  # 名前を消してある絵
    else:  # _clean.png も名前が残っていることがある(ベドリントン・シェルティ・ウエスティ・ボルゾイ)
        try:
            sp.main(src, name, label="x")  # 絵の下の名前を消す
        except SystemExit:
            sp.main(src, name)  # 名前のない絵
    st.main(name, BREEDS[name])
    goods(name)
    sk.main(name)
    print(f"--- {name}: {src.name}")


if __name__ == "__main__":
    for n in sys.argv[1:] or BREEDS:
        one(n)
