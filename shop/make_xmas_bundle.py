"""クリスマスカード(飾る用)まとめ商品: 犬・猫それぞれ1つのPDFと商品画像を作る。
postcard/postcard_<名前>_xmas_full[_yoko].pdf と check/postcard_<名前>_xmas_full[_yoko].png を使う。
出力: bundle/xmas_cards_dogs.pdf, bundle/xmas_cards_cats.pdf(1ページ目は印刷のしかた、2ページ目はもくじ。しおり付き)
      listing_xmas_bundle_<dogs|cats>_1.jpg(全部の一覧), _2.jpg(収録リスト), _3.jpg(見本3枚)
使い方: python3 make_xmas_bundle.py"""
import io
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter
from pypdf import PdfReader, PdfWriter
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

import make_listing_extra as ex

ROOT = Path(__file__).parent
OUT = ROOT / "bundle"
S = ex.S
RED = (160, 50, 40)

# (名前, 表示名, 50音順に並べるための読み)
DOGS = [
    ("afghan", "アフガンハウンド", "あふがん"), ("akita", "秋田犬", "あきた"), ("basset", "バセットハウンド", "ばせっと"),
    ("beagle", "ビーグル", "びーぐる"), ("bedlington", "ベドリントンテリア", "べどりんとん"),
    ("bernese", "バーニーズ・マウンテン・ドッグ", "ばーにーず"), ("bichon", "ビション・フリーゼ", "びしょん"),
    ("bordercollie", "ボーダーコリー", "ぼーだー"), ("borzoi", "ボルゾイ", "ぼるぞい"), ("boston", "ボストンテリア", "ぼすとん"),
    ("bulldog", "ブルドッグ", "ぶるどっぐ"), ("cavalier", "キャバリア", "きゃばりあ"), ("chihuahua", "チワワ", "ちわわ"),
    ("chin", "狆", "ちん"), ("chipoo", "チワプー", "ちわぷー"), ("chowchow", "チャウチャウ", "ちゃうちゃう"),
    ("cocker", "コッカースパニエル", "こっかー"), ("corgi", "コーギー", "こーぎー"),
    ("dachshund", "ミニチュアダックス(スムース)", "だっくす1"), ("dachshundlong", "ミニチュアダックス(ロング)", "だっくす2"),
    ("wire", "ワイヤーダックス", "だっくす3"), ("dalmatian", "ダルメシアン", "だるめしあん"), ("doberman", "ドーベルマン", "どーべるまん"),
    ("frenchbulldog", "フレンチ・ブルドッグ", "ふれんち"), ("germanshepherd", "ジャーマン・シェパード", "じゃーまん"),
    ("golden", "ゴールデン・レトリーバー", "ごーるでん"), ("greatdane", "グレート・デーン", "ぐれーと"),
    ("husky", "シベリアン・ハスキー", "しべりあん"), ("italiangreyhound", "イタリアン・グレーハウンド", "いたりあん"),
    ("jackrussell", "ジャックラッセルテリア", "じゃっく"), ("japanesemix", "日本の雑種", "にほん"),
    ("labrador", "ラブラドール", "らぶらどーる"), ("maltese", "マルチーズ", "まるちーず"), ("maltipoo", "マルプー", "まるぷー"),
    ("mameshiba", "豆柴", "まめしば"), ("minipin", "ミニチュア・ピンシャー", "みにちゅあぴ"),
    ("newfoundland", "ニューファンドランド", "にゅー"), ("papillon", "パピヨン", "ぱぴよん"), ("pekingese", "ペキニーズ", "ぺきにーず"),
    ("pomeranian", "ポメラニアン", "ぽめらにあん"), ("pug", "パグ", "ぱぐ"), ("samoyed", "サモエド", "さもえど"),
    ("schnauzer", "ミニチュア・シュナウザー", "みにちゅあしゅ"), ("sheltie", "シェルティ", "しぇるてぃ"), ("shiba", "柴犬", "しば"),
    ("shihtzu", "シーズー", "しーずー"), ("spitz", "スピッツ", "すぴっつ"), ("stbernard", "セント・バーナード", "せんと"),
    ("toypoodle", "トイプードル", "といぷーどる"), ("westie", "ウエスティ", "うえすてぃ"), ("yorkie", "ヨークシャー・テリア", "よーくしゃー"),
]
CATS = [
    ("abyssinian", "アビシニアン", "あびしにあん"), ("americanshorthair", "アメリカンショートヘア", "あめりかん"),
    ("bengal", "ベンガル", "べんがる"), ("british", "ブリティッシュショートヘア", "ぶりてぃっしゅ"), ("chashiro", "茶白", "ちゃしろ"),
    ("chatora", "茶トラ", "ちゃとら"), ("hachiware", "ハチワレ", "はちわれ"), ("kijishiro", "キジ白", "きじしろ"),
    ("kijitora", "キジトラ", "きじとら"), ("kuroneko", "黒猫", "くろねこ"), ("mainecoon", "メインクーン", "めいんくーん"),
    ("mike", "三毛猫", "みけねこ"), ("munchkin", "マンチカン", "まんちかん"), ("norwegian", "ノルウェージャンフォレストキャット", "のるうぇー"),
    ("ragdoll", "ラグドール", "らぐどーる"), ("russianblue", "ロシアンブルー", "ろしあん"), ("sabatora", "サバトラ", "さばとら"),
    ("sabi", "サビ猫", "さびねこ"), ("scottish", "スコティッシュフォールド", "すこてぃっしゅ"), ("siamese", "シャム猫", "しゃむ"),
    ("singapura", "シンガプーラ", "しんがぷーら"), ("sphynx", "スフィンクス", "すふぃんくす"), ("whitecat", "白猫", "しろねこ"),
]


CREDIT = "illust: うちの子あるある  minne.com/@manasora193"
pdfmetrics.registerFont(TTFont("IPAG", ex.FONT))


def credit(page):
    """カードの右下(端から内側)に、作者名とお店のURLを薄く小さく入れる"""
    w, h = float(page.mediabox.width), float(page.mediabox.height)
    buf = io.BytesIO()
    cv = canvas.Canvas(buf, pagesize=(w, h))
    cv.setFont("IPAG", 5)
    cv.setFillColorRGB(0.55, 0.51, 0.49)
    if w > h:  # 横向きは「Merry Christmas」のすぐ右に来るので、2行にして右へ寄せる
        a, b = CREDIT.split("  ")
        cv.drawRightString(w - 6 * mm, 6.2 * mm, a)
        cv.drawRightString(w - 6 * mm, 4 * mm, b)
    else:
        cv.drawRightString(w - 6 * mm, 4 * mm, CREDIT)
    cv.save()
    buf.seek(0)
    page.merge_page(PdfReader(buf).pages[0])
    return page


def files(name):
    yoko = (ROOT / f"postcard/postcard_{name}_xmas_full_yoko.pdf").exists()
    s = "_yoko" if yoko else ""
    return ROOT / f"postcard/postcard_{name}_xmas_full{s}.pdf", ROOT / f"check/postcard_{name}_xmas_full{s}.png"


def toc_page(title, items):
    """もくじ(はがきサイズ縦・300dpi)。items は (ページ, 表示名)"""
    w, h = 1181, 1748
    im = Image.new("RGB", (w, h), "white")
    d = ImageDraw.Draw(im)
    d.text((w / 2, 110), title, font=ex.f(58), fill=RED, anchor="mm")
    d.text((w / 2, 185), "数字はPDFのページ番号です。印刷したいページを選んでください", font=ex.f(28), fill=ex.INK, anchor="mm")
    cols = 2 if len(items) > 26 else 1
    rows = -(-len(items) // cols)
    lh = min(56, (h - 300) // rows)
    fs = 30 if cols == 2 else min(40, lh - 10)
    for i, (p, n) in enumerate(items):
        c, r = i // rows, i % rows
        x = 20 + c * 570 if cols == 2 else 260
        y = 260 + r * lh
        d.text((x + 60, y), str(p), font=ex.f(fs), fill=RED, anchor="ra")
        d.text((x + 85, y), n, font=ex.f(fs), fill=ex.INK, anchor="la")
    buf = io.BytesIO()
    im.save(buf, "PDF", resolution=300)
    buf.seek(0)
    return PdfReader(buf).pages[0]

HOWTO = [  # (種類, 文字)。種類 h=見出し n=番号つき手順 t=本文 s=小さい注意
    ("t", "このPDFは、1ページに1枚・はがきサイズ"),
    ("t", "(100×148mm)で作ってあります。"),
    ("n", "1|もくじ(2ページ目)で、印刷したい子の"),
    ("t2", "ページ番号を見ます。"),
    ("n", "2|プリンターに、はがき用紙をセットします。"),
    ("n", "3|このPDFを開いて「印刷」を選び、"),
    ("t2", "次のように設定します。"),
    ("b", "ページ:印刷したい番号だけ(例:15)"),
    ("b", "用紙サイズ:はがき"),
    ("b", "倍率:100%(実際のサイズ)"),
    ("s2", "「用紙に合わせる」「拡大・縮小」は選ばない"),
    ("b", "向き:自動(横向きのカードもそのままでOK)"),
    ("n", "4|印刷します。はじめに普通紙で1枚"),
    ("t2", "ためし刷りをすると安心です。"),
    ("h", "印刷画面の出し方"),
    ("b", "パソコン:PDFを開いて Ctrl+P(Macは ⌘+P)"),
    ("b", "iPhone:ファイルアプリでPDFを開く→"),
    ("t3", "共有ボタン→「プリント」"),
    ("b", "Android:PDFを開く→右上のメニュー→「印刷」"),
    ("h", "ご注意"),
    ("s", "※画面のスクリーンショットではなく、このPDFから"),
    ("s", "　印刷してください。正しい大きさできれいに出ます。"),
    ("s", "※色の見え方は、プリンターや用紙によって変わります。"),
    ("s", "※カード右下の作者名・URLは消さずにお使いください。"),
]


def howto_page():
    """印刷のしかた(はがきサイズ縦・300dpi)"""
    w, h = 1181, 1748
    im = Image.new("RGB", (w, h), "white")
    d = ImageDraw.Draw(im)
    d.text((w / 2, 110), "印刷のしかた", font=ex.f(64), fill=RED, anchor="mm")
    y, L = 200, 90
    for kind, t in HOWTO:
        if kind == "h":
            y += 26
            d.text((L, y), "■ " + t, font=ex.f(38), fill=RED)
            y += 58
            continue
        if kind == "n":
            y += 14
            num, t = t.split("|")
            d.ellipse((L, y - 2, L + 46, y + 44), fill=RED)
            d.text((L + 23, y + 21), num, font=ex.f(32), fill="white", anchor="mm")
            x, fs = L + 62, 36
        elif kind == "t2":
            x, fs = L + 62, 36
        elif kind == "b":
            d.text((L + 72, y), "・", font=ex.f(34), fill=ex.INK)
            x, fs = L + 106, 34
        elif kind == "t3":
            x, fs = L + 106, 34
        elif kind == "s2":
            x, fs = L + 136, 28
        elif kind == "s":
            x, fs = L, 30
        else:
            x, fs = L, 36
        assert x + d.textlength(t, font=ex.f(fs)) <= w - 60, t
        d.text((x, y), t, font=ex.f(fs), fill=ex.INK)
        y += fs + 20
    assert y < h - 60, y
    buf = io.BytesIO()
    im.save(buf, "PDF", resolution=300)
    buf.seek(0)
    return PdfReader(buf).pages[0]


def make_pdf(kind, label, items):
    items = sorted(items, key=lambda t: t[2])
    wr = PdfWriter()
    wr.add_page(howto_page())
    wr.add_outline_item("印刷のしかた", 0)
    wr.add_page(toc_page(f"クリスマスカード {label} {len(items)}種 もくじ",
                         [(i + 3, n) for i, (_, n, _) in enumerate(items)]))
    wr.add_outline_item("もくじ", 1)
    for i, (k, n, _) in enumerate(items):
        wr.add_page(credit(PdfReader(files(k)[0]).pages[0]))
        wr.add_outline_item(n, i + 2)
    wr.add_metadata({"/Title": f"クリスマスカード {label} {len(items)}種"})
    wr.compress_identical_objects()
    OUT.mkdir(exist_ok=True)
    out = OUT / f"xmas_cards_{kind}.pdf"
    with open(out, "wb") as fp:
        wr.write(fp)
    print("done:", out.name, f"{out.stat().st_size / 1e6:.1f}MB")
    return items


def put(c, im, x, y, blur=10, off=6):
    im = im.convert("RGBA")
    sh = Image.new("RGBA", c.size, (0, 0, 0, 0))
    sh.paste((60, 45, 30, 80), (x + off, y + off * 2), im.getchannel("A"))
    c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))
    c.alpha_composite(im, (x, y))


def base():
    c = Image.new("RGBA", (S, S), ex.BG + (255,))
    return c, ImageDraw.Draw(c)


def badge():
    """左上の「ダウンロード商品」マーク(カードだけの商品なので下の行を変える)"""
    w, h = 560, 200
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((4, 4, w - 4, h - 4), radius=40, fill=(255, 255, 255, 235), outline=(178, 60, 50), width=8)
    d.text((w / 2, 72), "ダウンロード商品", font=ex.f(64), fill=(178, 60, 50), anchor="mm")
    d.text((w / 2, 145), "紙のカードはお届けしません", font=ex.f(36), fill=ex.INK, anchor="mm")
    return im


def listing_grid(kind, label, items):
    """1枚目: 全部のカードをずらっと並べる。左上にマーク、右下はハートボタン用に空ける"""
    c, d = base()
    n = len(items)
    cols = 9 if n > 30 else 6
    rows = -(-n // cols)
    gx, gy = 1880 / cols, 1440 / rows
    top = 270
    for i, (k, _, _) in enumerate(items):
        im = Image.open(files(k)[1]).convert("RGB")
        r = min((gx - 18) / im.width, (gy - 22) / im.height)
        im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
        cx = 60 + (i % cols + 0.5) * gx
        cy = top + (i // cols + 0.5) * gy
        put(c, im, round(cx - im.width / 2), round(cy - im.height / 2), blur=6, off=3)
    c.alpha_composite(badge(), (60, 22))
    d.text((S - 60, 50), "デザイン見本", font=ex.f(44), fill=ex.INK, anchor="ra")
    d.text((S - 60, 140), f"{label} {n}種", font=ex.f(110), fill=RED, anchor="ra")
    d.text((110, S - 215), "クリスマスカード まとめ", font=ex.f(84), fill=ex.INK)
    d.text((110, S - 115), "はがきサイズ・飾る用の印刷データ", font=ex.f(60), fill=RED)
    out = ROOT / f"listing_xmas_bundle_{kind}_1.jpg"
    c.convert("RGB").save(out, quality=90)
    print("done:", out.name)


def listing_list(kind, label, items):
    """2枚目: 収録している種類の一覧"""
    c, d = base()
    d.text((S / 2, 120), f"収録している{label} {len(items)}種", font=ex.f(96), fill=ex.INK, anchor="mm")
    d.text((S / 2, 230), "50音順・PDFのしおりともくじから選べます", font=ex.f(50), fill=ex.INK, anchor="mm")
    cols = 3 if len(items) > 26 else 2
    rows = -(-len(items) // cols)
    lh = min(90, 1560 // rows)
    fs = min(56, lh - 14)
    cw = 1800 / cols
    for i, (_, nm, _) in enumerate(items):
        x = 100 + (i // rows) * cw
        y = 340 + (i % rows) * lh
        d.ellipse((x, y + fs / 2 - 9, x + 18, y + fs / 2 + 9), fill=RED)
        fz = fs
        while ex.f(fz).getlength(nm) > cw - 60:
            fz -= 2
        d.text((x + 34, y + (fs - fz) / 2), nm, font=ex.f(fz), fill=ex.INK)
    out = ROOT / f"listing_xmas_bundle_{kind}_2.jpg"
    c.convert("RGB").save(out, quality=90)
    print("done:", out.name)


def listing_samples(kind, picks):
    """3枚目: 見本を大きく3枚(縦2枚と横1枚)"""
    c, d = base()
    d.text((S / 2, 120), "1枚ずつ、その子のための場面", font=ex.f(92), fill=ex.INK, anchor="mm")
    d.text((S / 2, 230), "はがき用紙にそのまま印刷できます(100×148mm)", font=ex.f(50), fill=ex.INK, anchor="mm")
    t1, t2, y1 = picks
    a = Image.open(files(t1)[1]).convert("RGB")
    b = Image.open(files(t2)[1]).convert("RGB")
    e = Image.open(files(y1)[1]).convert("RGB")
    h = 860
    a = a.resize((round(a.width * h / a.height), h), Image.LANCZOS)
    b = b.resize((round(b.width * h / b.height), h), Image.LANCZOS)
    put(c, a, 300, 320, blur=16, off=8)
    put(c, b, S - 300 - b.width, 320, blur=16, off=8)
    w = 980
    e = e.resize((w, round(e.height * w / e.width)), Image.LANCZOS)
    put(c, e, (S - w) // 2, 1260, blur=16, off=8)
    out = ROOT / f"listing_xmas_bundle_{kind}_3.jpg"
    c.convert("RGB").save(out, quality=90)
    print("done:", out.name)


def listing_sets(kind, label, items):
    """4枚目から: 50音順に3枚ずつ、名前付きで大きく見せる(縦横の組み合わせで並べ方を変える)"""
    groups = [items[i:i + 3] for i in range(0, len(items), 3)]
    for gi, g in enumerate(groups, 1):
        c, d = base()
        d.text((S / 2, 105), f"{label}のクリスマスカード  {gi} / {len(groups)}", font=ex.f(88), fill=ex.INK, anchor="mm")
        d.text((S / 2, 195), "50音順・はがき用紙にそのまま印刷できます(100×148mm)", font=ex.f(46), fill=ex.INK, anchor="mm")
        cards = []
        for k, nm, _ in g:
            im = Image.open(files(k)[1]).convert("RGB")
            cards.append((im, nm, im.width > im.height))
        T = [x for x in cards if not x[2]]
        Y = [x for x in cards if x[2]]

        def place(card, x, y, w=None, h=None):
            im, nm, _ = card
            if w:
                h = round(im.height * w / im.width)
            else:
                w = round(im.width * h / im.height)
            put(c, im.resize((w, h), Image.LANCZOS), round(x), round(y), blur=14, off=7)
            fz = 50
            while ex.f(fz).getlength(nm) > max(w + 100, 660):
                fz -= 2
            d.text((x + w / 2, y + h + 48), nm, font=ex.f(fz), fill=ex.INK, anchor="mm")
            return w, h

        nt, ny = len(T), len(Y)
        if (nt, ny) == (2, 1):
            h = 820
            w = round(T[0][0].width * h / T[0][0].height)
            gap = 160
            x = (S - 2 * w - gap) / 2
            place(T[0], x, 260, h=h)
            place(T[1], x + w + gap, 260, h=h)
            w2 = 1000
            place(Y[0], (S - w2) / 2, 1170, w=w2)
        elif (nt, ny) == (1, 2):
            place(T[0], 110, 300, h=1300)
            for i, yc in enumerate(Y):
                place(yc, 1060, 300 + i * 700, w=830)
        elif (nt, ny) == (0, 3):
            for i in range(2):
                place(Y[i], 70 + i * 960, 280, w=900)
            place(Y[2], (S - 1000) / 2, 1000, w=1000)
        elif (nt, ny) == (3, 0):
            h = 880
            w = round(T[0][0].width * h / T[0][0].height)
            gap = (S - 3 * w) / 4
            for i in range(3):
                place(T[i], gap + i * (w + gap), 560, h=h)
        elif (nt, ny) == (2, 0):
            h = 1300
            w = round(T[0][0].width * h / T[0][0].height)
            gap = (S - 2 * w) / 3
            for i in range(2):
                place(T[i], gap + i * (w + gap), 320, h=h)
        elif (nt, ny) == (1, 1):
            place(T[0], 110, 360, h=1250)
            place(Y[0], 1060, 700, w=830)
        elif (nt, ny) == (0, 2):
            for i in range(2):
                place(Y[i], (S - 1080) / 2, 280 + i * 830, w=1080)
        else:  # 1枚だけ
            im, _, yk = cards[0]
            place(cards[0], (S - 1300) / 2 if yk else (S - 1000) / 2, 400, **({"w": 1300} if yk else {"h": 1350}))
        out = ROOT / f"listing_xmas_bundle_{kind}_set{gi:02d}.jpg"
        c.convert("RGB").save(out, quality=90)
    print("done:", kind, len(groups), "sets")


if __name__ == "__main__":
    for kind, label, items, picks in (("dogs", "犬", DOGS, ("italiangreyhound", "maltipoo", "shiba")),
                                      ("cats", "猫", CATS, ("hachiware", "kuroneko", "british"))):
        items = make_pdf(kind, label, items)
        listing_grid(kind, label, items)
        listing_list(kind, label, items)
        listing_samples(kind, picks)
        listing_sets(kind, label, items)
