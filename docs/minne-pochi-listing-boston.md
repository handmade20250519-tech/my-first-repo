# 出品文(STEP5) ボストンテリアのぽち袋+ポストカード+あけおめ動画 データ版

2026-11-29 新しく足した犬種(名前は boston)。絵の指示文は `minne-pochi-next-prompts.md` のボストンテリア。

## 商品名

## 説明文
```
```

## ZIPの名前
uchinoko-aruaru_boston_pochi.zip(中身: x)

## 商品画像
- ポストカード(縦向き): `make_postcard.py templates/originals/boston.jpg boston full/letter --label "Boston Terrier"`。商品画像 shop/listing_boston_postcard.jpg、机の写真 shop/scene_boston_postcard_note.jpg。Geminiに渡す横長の画像 shop/video_base/boston_gemini_16x9.png
- 2026-11-29 ぽち袋のPDF(BostonTerrier.pdf、templates/pdf/。届いたファイルの名前は Boston_Terrier.pdf)から listing_boston_1/3 と check/front_boston_blank.png を作った。6ページとも64×95mm。袋の名前・文字は黒っぽい灰色の書体
- 2026-11-29 場面写真: templates/scenes/320.jpg(ユーザーがGeminiで作った)に front_boston_pad.png(0.61)を貼った → shop/scene_boston_1_note.jpg
- 商品画像の並び: 1 listing_boston_1.jpg → 2 listing_boston_video.jpg → 3 listing_boston_3.jpg → 4 listing_boston_postcard.jpg → 5 scene_boston_1_note.jpg → 6 scene_boston_postcard_note.jpg → 7 listing_shiba_4.jpg

## 場面写真(Geminiのプロンプト)
袋は真っ白で作ってもらい、本物の絵はあとで `shop/make_scene_blank.py` で貼る(袋の表は check/front_boston_blank.png)。
```
A warm, natural lifestyle photo, square 1:1. A cozy Japanese living room in soft afternoon light, with a light-wood floor. The background is softly blurred.

On the floor in the front right, one small closed Japanese pochi-bukuro money envelope stands upright, propped against a small wooden box. We see only its FRONT side: one clean, flat, plain rectangle of matte white paper with crisp square corners. The flap is already closed and folded to the back, so NO flap, NO V-shaped fold, NO seam and NO fold lines are visible on the front. The rectangle is exactly 2:3 in width to height (6.4 cm wide, 9.5 cm tall), not narrower. The front is COMPLETELY BLANK: no drawing, no text, no pattern, no logo, no noshi mark. The envelope faces the camera straight on, flat and not tilted, with all four corners clearly visible and not covered by anything. It takes up about 25% of the image width, large and easy to see.

On the left, a real adult black-and-white Boston Terrier sits neatly on the floor, tilting its head to one side and looking at the camera with big, round, curious eyes. Real dog, not a cartoon. No clothes, no bow tie. No people, no hands. The dog does not touch or cover the envelope.

Photorealistic, shallow depth of field, gentle shadows, calm muted colors. No text anywhere in the image.
```
