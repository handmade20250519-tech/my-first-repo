# SUZURIの手順

2026-11-30 作成。minneは新着にしか人が来ないため、犬種名やグッズで探す人が多いSUZURIに、今ある絵を置く。
規約: SUZURIはAIで作った絵を禁止していない(使ったAIの規約で商用利用できること、第8条に当たらないこと)。GeminiはProプランに登録ずみ。

## 画像の種類(shop/suzuri/)
- 画像は大きいのでリポジトリには入れていない。`python3 shop/make_suzuri_all.py [名前 …]` で作り直せる(55種類で約10分)
- 文字入りの全種類の名前と犬種名は make_suzuri_all.py の BREEDS にある
| ファイル | 中身 | 使うアイテム |
|---|---|---|
| 〇〇_text_clear.png | 文字入り、絵と文字の形に白をしいたもの。スマホケースの縦長 | クリアケース |
| 〇〇_text.png | 文字入り、背景は透明。スマホケースの縦長 | 白いケース |
| 〇〇_text_clear_goods.png | 上の白をしいたものを、絵と文字のまわりで切りつめたもの | ステッカー、濃い色のTシャツ・トート |
| 〇〇_text_goods.png | 背景が透明なものを切りつめたもの | 白・生成りのトート、白いマグカップ |
- 文字は「世界一かわいいのは/〇〇」。書体は Yomogi(OFL)、色は茶色がかったうすい墨色
- 作り方: `python3 shop/make_suzuri_png.py 元絵 名前 --label "英字"` → `python3 shop/make_suzuri_text.py 名前 犬種名`
  (〇〇_goods.png の切りつめは、今は手で回した。まとめて作るときにスクリプトに入れる)

## 進め方
1. 試し(5種類): メインクーン、ダルメシアン、ポメラニアン、キャバリア、ボーダーコリー
2. 2〜3週間、見られた数・お気に入り・売れた数を見る
3. よければ、ほかの犬種・猫種を足す
   - 元絵がある(高画質): 38種類
   - 動画用の画像から作れる(少しやわらかい): 秋田、バーニーズ、ビション、ブリティッシュ、茶白、茶トラ、ハチワレ、イタグレ、マルプー、三毛、ニューファンドランド、パピヨン、サモエド、柴犬、スフィンクス、セントバーナード、トイプードル
   - ぽち袋のPDFから作る: 動画がまだの残りの種類

## SUZURIでの出品(1種類ごと)
1. 「アイテムを作る」で、画像を上げる
2. アイテムを選ぶ(下の表)。絵は引き伸ばさず、そのままの大きさで配置する
3. アイテムの色は、白か淡い色(〇〇_text_clear 系なら濃い色も可)
4. 商品名・説明文・タグを入れる
5. トリブン(自分の取り分)を決めて、公開する

| アイテム | ファイル |
|---|---|
| クリアスマホケース | 〇〇_text_clear.png |
| 白いスマホケース | 〇〇_text.png |
| ステッカー | 〇〇_sticker.png(絵と文字をひとつの白いふちでつつんだもの。`make_suzuri_sticker.py`) |
| トートバッグ(生成り) | 〇〇_text_goods.png |
| マグカップ(白) | 〇〇_text_goods.png |

## 商品名(ひな形)
世界一かわいいのはポメラニアン 墨絵の〇〇(アイテム名)

## 説明文(ひな形)
```
「世界一かわいいのは、うちのポメラニアン」
そう思っている方へ。墨と淡い水彩で描いたようなポメラニアンに、ひとことを添えました。

絵は、私がテーマや構図を考え、画像生成AIを使って仕上げたデジタルアートです。手描きではありません。
ほかの犬種・猫の柄もあります。ショップのページからご覧ください。
```

## タグ(ひな形)
ポメラニアン / ポメ / 犬 / 墨絵 / 世界一かわいい

## トリブン
- 最初は低め(ステッカー100〜200円、スマホケース・トート300〜500円くらい)にして、売れ方を見る
- SUZURIのもとの値段は、アイテムを作る画面で確かめる

## SUZURIの後回し(2026-11-30)
- ジャックラッセル: 2026-12-03 Geminiで大きく出し直した絵で作った(後回しは終わり)
- ラグドール、MIX: 漫画っぽいので、元絵を直すかもしれない。直してから作る
- マンチカン: 2026-12-05 大きく描き直した元絵(munchkin_noname.png)でステッカーを作った
- 黒猫: 2026-12-05 描き直した墨絵(kuroneko_noname.png)でステッカーを作った

## ショップのアイコンとヘッダー(2026-12-03)
- `python3 shop/make_suzuri_shop.py` → shop/suzuri_shop/
- suzuri_icon.jpg(1000×1000): トイプードルと茶トラの上半身。ステッカーと同じ絵。背景はminneと同じ生成り色(#F4EFE6)
- suzuri_header.jpg(1500×500): 左にトイプードル・茶トラ・ロングダックス、右に黒柴(豆柴)・三毛・ポメラニアン、まん中に「世界一かわいいのは/うちの子」。suzuri_header_notext.jpg は文字なし
- 2026-12-03 グレート・デーンは元絵を作り直したので、SUZURIの画像も作った(BREEDS に greatdane を追加)

## かっこいい・かわいい姿のステッカー(2026-12-07〜)
- ユーザーの考え: あるあるのポーズは、うちの子あるあるを知らない人には「なぜこのポーズ?」が伝わりにくい。今出している子たちの、いちばんかっこいい・かわいい姿のステッカーも出したい。ゆくゆくは、同じ犬種の毛色違い(チワワなど)や、いろいろなミックス犬も出したい
- 1つ目はズッキュンがついたジャックラッセル。Geminiには、あるあるの絵(templates/originals/jackrussell.jpg)を一緒に渡して、同じ子・同じ絵柄で立ち姿を描いてもらう
- プロンプト(ジャックラッセルの立ち姿):
```
Using the attached illustration as the reference, draw the SAME Jack Russell Terrier in the SAME art style: fine, lively ink outlines with soft, light watercolor washes, lots of white space, calm muted colors.

SUBJECT: ONLY ONE DOG: a single adult Jack Russell Terrier standing proudly on all four legs, at its most handsome and dignified. Three-quarter side view, body facing left, head turned slightly toward the viewer and lifted a little, alert and confident. Chest out, back straight and level, legs straight and firm, all four paws on the ground. Tail held high and straight up. Folded button ears tipped forward, bright dark eyes looking ahead with a keen, intelligent expression, mouth closed. Realistic Jack Russell anatomy and proportions: a small, compact, athletic, muscular terrier, slightly longer than tall, a flat skull, a strong muzzle, a short smooth coat.
Keep exactly the same markings as the reference: a white body; tan on the head and ears, with a black patch around one ear and the side of the head; a white blaze and white muzzle; pink inside the ears; a small black patch at the base of the tail. 
NOT a cartoon, NOT chibi, NOT kawaii: no oversized head, no oversized eyes, no smile line, no blush, no sparkles, no motion lines, no ball, no props. Keep the painting readable when printed small (about 5 cm tall).

COMPOSITION: One dog only, centered, LARGE: the dog fills about 85% of the canvas height. Plain pure white background, no frame, no floor; only a very faint pale watercolor shadow under the paws.

TEXT: No text, letters, numbers, seals, signatures or watermarks anywhere.

OUTPUT: Highest available resolution, 1:1 square. Crisp, print-ready artwork.
```
- 2026-12-07 スムースの立ち姿ができた: templates/originals/jackrussell_stand_smooth.png(2000×2000)。ユーザー「いいですね!」
- 毛のタイプ違いも作る。ラフ(横向きの立ち姿)とブロークン(こちらを向いた姿)。Geminiにはスムースの立ち姿を一緒に渡す
- プロンプト(ラフコート・横向き):
```
Using the attached illustration as the reference, draw a Jack Russell Terrier in EXACTLY the same art style, pose and composition: fine, lively ink outlines with soft, light watercolor washes, lots of white space, calm muted colors. Same three-quarter side view, body facing right, standing proudly on all four legs, tail held high, head lifted, keen expression, mouth closed.

The ONLY change: this dog has a ROUGH COAT. A dense, harsh, wiry coat about 2–3 cm long all over the body, slightly tousled, drawn with short broken ink strokes that show the coarse texture; bushy eyebrows; a short, scruffy beard and moustache on the muzzle; slightly longer, rougher fur on the legs, chest and tail. The body shape under the coat is the same small, compact, athletic terrier.
Markings: a white body; tan on the head and ears, with a darker patch around one ear and the side of the head; a white blaze and white muzzle; pink inside the ears; a small black patch at the base of the tail.
NOT a cartoon, NOT chibi, NOT kawaii: no oversized head, no oversized eyes, no smile line, no blush, no sparkles, no motion lines, no props. NOT a Wire Fox Terrier and NOT a Border Terrier: keep the Jack Russell head, ears and proportions.

COMPOSITION: One dog only, centered, LARGE: the dog fills about 85% of the canvas width. Plain pure white background, no frame, no floor; only a very faint pale watercolor shadow under the paws.
TEXT: No text, letters, numbers, seals, signatures or watermarks anywhere.
OUTPUT: Highest available resolution, 1:1 square. Crisp, print-ready artwork.
```
- プロンプト(ブロークンコート・こちらを向いた姿):
```
Using the attached illustration as the reference, draw a Jack Russell Terrier in EXACTLY the same art style: fine, lively ink outlines with soft, light watercolor washes, lots of white space, calm muted colors.

POSE: The dog stands facing the viewer, seen from the front (body and face turned toward us, very slightly angled), standing squarely on all four legs, front legs straight and parallel, chest out. The head is held up and it looks straight at the viewer with bright, intelligent dark eyes and a gentle, alert expression, mouth closed. Folded button ears tipped forward. The tail is held up, just visible above the back.

COAT: a BROKEN COAT, in between smooth and rough: a mostly short, close coat with a slightly rough texture, drawn with a few short broken ink strokes; small, soft eyebrow tufts; a few slightly longer whiskery hairs on the muzzle and chin (a hint of a beard, not a full beard). The body shape is the same small, compact, athletic terrier with a deep chest.
Markings: a white body; tan on the head and ears, with a darker patch around one ear and the side of the head; a white blaze running up between the eyes; a white muzzle; pink inside the ears.
NOT a cartoon, NOT chibi, NOT kawaii: no oversized head, no oversized eyes, no smile line, no blush, no sparkles, no motion lines, no props. Keep the Jack Russell head, ears and proportions.

COMPOSITION: One dog only, centered, LARGE: the dog fills about 85% of the canvas height. Plain pure white background, no frame, no floor; only a very faint pale watercolor shadow under the paws.
TEXT: No text, letters, numbers, seals, signatures or watermarks anywhere.
OUTPUT: Highest available resolution, 1:1 square. Crisp, print-ready artwork.
```
- 2026-12-07 ブロークン(こちら向き): templates/originals/jackrussell_stand_broken.png。ラフの1回目(jackrussell_stand_rough_v1.png)は、ユーザー「もう少し毛が長い方がらしい」→ 出し直しのプロンプト(1回目の絵を一緒に渡す):
```
Using the attached illustration, redraw the SAME dog in EXACTLY the same art style, pose, composition and markings. The ONLY change: make the ROUGH COAT noticeably LONGER and fuller.
- The coat is a long, harsh, shaggy rough coat about 4–6 cm long over the whole body, standing slightly away from the body and a little unkempt, drawn with longer, layered, broken ink strokes. The fur clearly breaks the outline of the body everywhere: along the back, under the chest and belly (a ragged fringe hanging down), on the back of the thighs, and around the neck (a soft ruff).
- Bushy, longer eyebrows that partly shade the eyes; a full, scruffy beard and moustache on the muzzle and chin.
- Longer, rough fur on all four legs down to the paws, and a shaggy, plume-like tail.
- Keep the Jack Russell head shape, folded button ears, small compact terrier body underneath, and the same white, tan and black markings. NOT a Wire Fox Terrier, NOT a Border Terrier, NOT a Schnauzer.
Plain pure white background, the dog fills about 85% of the canvas width, no text, 1:1 square, highest available resolution.
```
- 2026-12-07 ラフの出し直し: templates/originals/jackrussell_stand_rough.png(ユーザー「いいと思います!」)。ジャックはスムース・ラフ・ブロークンの3つがそろった
- 次はラブラドールの毛色違い。イエローは今のあるあるの絵(ごはん皿をくわえた絵)があるので、黒とチョコレートを作る。Geminiにはジャックのスムースの立ち姿(jackrussell_stand_smooth.png)を絵柄の見本として渡す
- プロンプト(ブラックラブ・横向きの立ち姿):
```
Using the attached illustration ONLY as a reference for the art style (not for the breed), draw a different dog in EXACTLY the same art style: fine, lively ink outlines with soft, light watercolor washes, lots of white space, calm muted colors.

SUBJECT: ONLY ONE DOG: a single adult BLACK Labrador Retriever standing proudly on all four legs, at its most handsome and gentle. Three-quarter side view, body facing right, head turned slightly toward the viewer, alert and friendly. Chest out, back straight and level, legs straight and firm, all four paws on the ground. The thick "otter" tail held out level behind it. Kind, warm brown eyes, soft drop ears, mouth closed. Realistic Labrador anatomy and proportions: a strong, solid, athletic medium-large dog with a broad head, a clear stop, a wide muzzle, a deep chest and a short, dense, smooth coat.
Coat color: solid glossy black, painted with layered soft charcoal and black washes, with gentle gray highlights on the head, shoulders, back and legs so the shape of the body, the face, the eyes and the ears stays clearly readable. A dark nose.
NOT a cartoon, NOT chibi, NOT kawaii: no oversized head, no oversized eyes, no smile line, no blush, no sparkles, no motion lines, no props. NOT a Flat-Coated Retriever: short smooth coat, no feathering.

COMPOSITION: One dog only, centered, LARGE: the dog fills about 85% of the canvas width. Plain pure white background, no frame, no floor; only a very faint pale watercolor shadow under the paws.
TEXT: No text, letters, numbers, seals, signatures or watermarks anywhere.
OUTPUT: Highest available resolution, 1:1 square. Crisp, print-ready artwork.
```
- プロンプト(チョコレートラブ・こちらを向いておすわり):
```
Using the attached illustration ONLY as a reference for the art style (not for the breed), draw a different dog in EXACTLY the same art style: fine, lively ink outlines with soft, light watercolor washes, lots of white space, calm muted colors.

SUBJECT: ONLY ONE DOG: a single adult CHOCOLATE Labrador Retriever sitting upright and proud, facing the viewer, seen from the front (very slightly angled). Front legs straight and parallel, chest out, head held up, looking straight at the viewer with kind, warm, light hazel-brown eyes and a gentle, attentive expression, mouth closed. Soft drop ears. The thick "otter" tail curled neatly around the front of its paws. Realistic Labrador anatomy and proportions: a strong, solid, athletic medium-large dog with a broad head, a clear stop, a wide muzzle, a deep chest and a short, dense, smooth coat.
Coat color: solid rich chocolate brown, painted with layered warm brown watercolor washes, darker on the back and ears and lighter on the chest and muzzle. A brown nose (liver-colored, not black).
NOT a cartoon, NOT chibi, NOT kawaii: no oversized head, no oversized eyes, no smile line, no blush, no sparkles, no motion lines, no props.

COMPOSITION: One dog only, centered, LARGE: the dog fills about 85% of the canvas height. Plain pure white background, no frame, no floor; only a very faint pale watercolor shadow under the dog.
TEXT: No text, letters, numbers, seals, signatures or watermarks anywhere.
OUTPUT: Highest available resolution, 1:1 square. Crisp, print-ready artwork.
```
- 2026-12-07 ラブラドールの黒(横向きの立ち姿)・チョコレート(こちら向きのおすわり)ができた
- ステッカーを作った: 元絵は templates/originals/ の jacksmooth / jackrough / jackbroken / labblack / labchoco _noname.png(上の jackrussell_stand_*.png は同じ絵なので消した。ラフの1回目 jackrussell_stand_rough_v1.png だけ残す)。文字は「世界一かわいいのは スムースジャック/ラフジャック/ブロークンジャック/ブラックラブ/チョコラブ」(ダックスと同じ形)
- `python3 shop/make_suzuri_all.py jacksmooth jackrough jackbroken labblack labchoco`
- プロンプト(イエローラブ・ふせ。Geminiにはブラックラブとチョコラブの絵を一緒に渡す):
```
Using the attached illustrations as the reference, draw a third Labrador Retriever in EXACTLY the same art style as the two attached dogs: fine, lively ink outlines with soft, light watercolor washes, lots of white space, calm muted colors, the same level of detail and the same realistic proportions.

SUBJECT: ONLY ONE DOG: a single adult YELLOW Labrador Retriever lying down calmly in a relaxed "sphinx" pose, facing the viewer at a slight three-quarter angle: front legs stretched straight out in front with the paws neatly side by side, hind legs tucked under the body, back straight. The head is held up, looking toward the viewer with kind, warm dark-brown eyes and a gentle, peaceful, trusting expression, mouth closed. Soft drop ears. The thick "otter" tail resting on the ground behind it. Realistic Labrador anatomy and proportions: a strong, solid, athletic medium-large dog with a broad head, a clear stop, a wide muzzle, a deep chest and a short, dense, smooth coat.
Coat color: soft warm yellow (light golden cream), painted with layered pale yellow-ochre watercolor washes, a little deeper on the ears and back and lighter on the chest and muzzle. A black nose and dark eye rims.
NOT a Golden Retriever: short smooth coat, no long feathering on the ears, chest, legs or tail. NOT a cartoon, NOT chibi, NOT kawaii: no oversized head, no oversized eyes, no smile line, no blush, no sparkles, no motion lines, no props.

COMPOSITION: One dog only, centered, LARGE: the dog fills about 85% of the canvas width. Plain pure white background, no frame, no floor; only a very faint pale watercolor shadow under the dog.
TEXT: No text, letters, numbers, seals, signatures or watermarks anywhere.
OUTPUT: Highest available resolution, 1:1 square. Crisp, print-ready artwork.
```
- 2026-12-07 イエローラブ(ふせ)ができた: templates/originals/labyellow_noname.png → ステッカー「世界一かわいいのは イエローラブ」。ラブは3色そろった

## ドーベルマン(2026-12-08 新しい犬種)
- 元絵 templates/originals/doberman.jpg → 名前を消した doberman_noname.png から `python3 shop/make_suzuri_all.py doberman`(BREEDS に "doberman": "ドーベルマン")→ suzuri/doberman_sticker.png(1586×1913)
- 文字は「世界一かわいいのは ドーベルマン」。タイトル「世界一かわいいのはドーベルマン 墨絵のステッカー」

## 実写版シリーズ(AI使用)のステッカー(2026-12-09 ユーザーの案。まずバセットハウンドで試す)
- ユーザーが別シリーズ「(AIを使った)実写版シリーズ」として出すことにした。絵はChatGPTで作る(場面写真と同じ)。Geminiでも作ってみたが、コミカルさが薄いので、ChatGPTの絵を使う(ユーザーの判断)
- ユーザーの考え: 場面写真のバセットハウンドがとてもかわいいので、写真の犬だけのステッカーを出したい。場面写真から切り抜くと小さく(犬は700〜900px)、床との境目やぶれたしっぽがきれいにならないので、ChatGPTで白い背景の写真風の絵を作ってもらった
- 元絵 templates/originals/bassetphoto.jpg(1254×1254、白い背景)。足もとの影は、そのままだと白くするときにギザギザになるので、影だけぼかした templates/originals/bassetphoto_clean.png を作った
- `python3 shop/make_suzuri_all.py bassetphoto`(BREEDS に "bassetphoto": "バセットハウンド")→ suzuri/bassetphoto_sticker.png(1697×2221)
- タイトル案「世界一かわいいのはバセットハウンド 実写風ステッカー(AI使用)」。説明にAIで作った写真風の絵だと書く。墨絵版と並べて、見られ方・お気に入りを比べる
- 作り直し用のプロンプト(ChatGPTに渡した):
```
A photorealistic photo of a real adult tricolor Basset Hound (black saddle, rich tan head and long ears, white muzzle, chest, legs and tail tip), standing on all four legs at a slight three-quarter front angle, looking up at the camera with soft, droopy, pleading eyes. Very long, soft ears hanging down to the floor, loose skin, wrinkles on the face and neck, tail held up with a white tip, NOT motion-blurred. The whole dog is in frame, including all four paws, the ears and the tail tip, with some empty space around it.
Plain pure white seamless studio background, soft even lighting, sharp focus on the whole dog, no floor texture, no shadow except a very faint soft shadow under the paws. No text, no props, no people.
Highest available resolution (4K), 1:1 aspect ratio.
```

### 実写版: 場面写真から切り抜く方法(2026-12-09)
- 場面写真(背景あり)からも作れる。`pip install rembg onnxruntime` で背景を消す。
- モデルは2つを試して良い方を使う: `isnet-general-use`(ブリティッシュ)と `birefnet-general-lite`(スコティッシュ・ペキニーズ・ブルドッグ。ぽち袋と別々に切れる)。
- 一番大きいかたまりだけ残して白背景に貼り、templates/originals/<名前>photo_clean.png に保存 → `make_suzuri_all.py <名前>photo`。
- できたもの: britishphoto, scottishphoto, pekingesephoto, bulldogphoto(リードつき)。
- ラグドールは、クッションが切れて手が浮いてしまうので、白背景で作り直してもらう。
- 2026-12-09 追記: 白背景で作り直してもらった5匹(british/scottish/pekingese/ragdoll/bulldog photo)は、
  rembg(birefnet-general-lite)で切り抜いて templates/originals/<名前>photo_cut.png(RGBA)に保存。
  `_cut.png` があると make_suzuri_png.main_cut を使う(白を白に飛ばす処理をしないので、ラグドールの白い毛がテカらない)。
  ふちの白っぽい色は取りのぞいてある(灰色のふちが出ないように)。

### MIX犬シリーズ(実写版)2026-12-12
- ユーザーの方針: SUZURIでMIX犬シリーズのステッカーを出していく(まず実写版)
- 背景ありの写真を rembg(birefnet-general-lite)で切り抜き、一番大きいかたまりだけ残して templates/originals/<名前>_cut.png
- japaneseshirophoto(白いMIX)、blackwhitemixphoto(黒白MIX)。インスタ用 suzuri/insta/18・19
- 墨絵版: japaneseshiro(白いMIX)、blackwhitemix(黒白MIX、templates/originals/blackwhitemix.jpg)。インスタ用 17・20
- taremimixphoto(たれ耳MIX、茶色・口元が黒いたぬき顔)実写版。インスタ用 21
- taremimix(たれ耳MIX)墨絵版 templates/originals/taremimix.jpg。インスタ用 22
- toramixphoto(トラ毛MIX)実写版。インスタ用 23
- toramix(トラ毛MIX)墨絵版(ほかより細かく写実的)templates/originals/toramix.jpg(1500px)。インスタ用 24
- maromixphoto(まろ眉MIX、黒×茶の四つ目)実写版。インスタ用 25
- maromix(まろ眉MIX)墨絵版 templates/originals/maromix.jpg。インスタ用 26。これで5タイプそろった
- japanesemixphoto(茶色のMIX、リードをくわえた場面写真 364.jpg から切り抜き)実写版。インスタ用 27。これで実写版6匹
