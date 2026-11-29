# 出品文(STEP5) アビシニアンのぽち袋+ポストカード+あけおめ動画 データ版

2026-11-29 新しく足した猫種(名前は abyssinian)。絵の指示文は `minne-pochi-next-prompts.md` のアビシニアン。

## 商品名

## 説明文
```
```

## ZIPの名前
uchinoko-aruaru_abyssinian_pochi.zip(中身: x)

## 商品画像
- 絵(templates/originals/abyssinian.jpg)は、名前の文字が、棚からたれたしっぽの横(しっぽより上)にあり、いつもの「いちばん下の行の名前を消す」ができないので、名前だけ手で消した abyssinian_noname.png を作り、strip_name をとばして make_postcard / make_video_base を動かした
- ポストカード(縦向き): 商品画像 shop/listing_abyssinian_postcard.jpg、机の写真 shop/scene_abyssinian_postcard_note.jpg。Geminiに渡す横長の画像 shop/video_base/abyssinian_gemini_16x9.png
- 2026-11-29 ぽち袋のPDF(Abyssinian.pdf、templates/pdf/)から listing_abyssinian_1/3 と check/front_abyssinian_blank.png を作った。6ページとも64×95mm。袋の名前は赤茶色の書体
- 2026-11-29 場面写真: templates/scenes/319.jpg(ユーザーがGeminiで作った)に front_abyssinian_pad.png(0.60)を貼った → shop/scene_abyssinian_1_note.jpg
- 商品画像の並び: 1 listing_abyssinian_1.jpg → 2 listing_abyssinian_video.jpg → 3 listing_abyssinian_3.jpg → 4 listing_abyssinian_postcard.jpg → 5 scene_abyssinian_1_note.jpg → 6 scene_abyssinian_postcard_note.jpg → 7 listing_shiba_4.jpg

## 場面写真(Geminiのプロンプト)
袋は真っ白で作ってもらい、本物の絵はあとで `shop/make_scene_blank.py` で貼る(袋の表は check/front_abyssinian_blank.png)。
```
A warm, natural lifestyle photo, square 1:1. A cozy Japanese living room in soft afternoon light, with a tall wooden bookshelf and a light-wood floor. The background is softly blurred.

On a low wooden side table in the front right, one small closed Japanese pochi-bukuro money envelope stands upright, propped against a small wooden box. We see only its FRONT side: one clean, flat, plain rectangle of matte white paper with crisp square corners. The flap is already closed and folded to the back, so NO flap, NO V-shaped fold, NO seam and NO fold lines are visible on the front. The rectangle is exactly 2:3 in width to height (6.4 cm wide, 9.5 cm tall), not narrower. The front is COMPLETELY BLANK: no drawing, no text, no pattern, no logo, no noshi mark. The envelope faces the camera straight on, flat and not tilted, with all four corners clearly visible and not covered by anything. It takes up about 25% of the image width, large and easy to see.

On the left, high up on top of the tall bookshelf, a real adult ruddy Abyssinian cat sits elegantly and looks down at the camera with a calm, proud expression, its long tail hanging down over the edge. Real cat, not a cartoon. No people, no hands. The cat does not touch or cover the envelope.

Photorealistic, shallow depth of field, gentle shadows, calm muted colors. No text anywhere in the image.
```
