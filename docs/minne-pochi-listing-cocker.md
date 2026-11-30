# 出品文(STEP5) コッカースパニエルのぽち袋+ポストカード+あけおめ動画 データ版

2026-11-30 新しく足した犬種(名前は cocker、アメリカン・コッカー)。絵の指示文は `minne-pochi-next-prompts.md` のコッカースパニエル。あるある: からっぽのお皿の前で、うるうるの目で「おかわりは?」

## 商品名

## 説明文
```
```

## ZIPの名前
uchinoko-aruaru_cocker_pochi.zip(中身: x)

## 商品画像
- 元絵 templates/originals/cocker.jpg。ポストカード(縦向き)・Geminiに渡す横長の画像 shop/video_base/cocker_gemini_16x9.png
- 2026-11-30 ぽち袋のPDF(CockerSpaniel.pdf、templates/pdf/。届いたファイルの名前は Cocker_Spaniel.pdf)から listing_cocker_1/3 と check/front_cocker_blank.png を作った。6ページとも64×95mm
- ポストカードの商品画像 shop/listing_cocker_postcard.jpg、机の写真 shop/scene_cocker_postcard_note.jpg
- 場面写真(scene_cocker_1)は、Geminiで場面の画像ができたら作る
- 商品画像の並び: 1 listing_cocker_1.jpg → 2 listing_cocker_video.jpg → 3 listing_cocker_3.jpg → 4 listing_cocker_postcard.jpg → 5 scene_cocker_1_note.jpg → 6 scene_cocker_postcard_note.jpg → 7 listing_shiba_4.jpg

## 場面写真(Geminiのプロンプト)
袋は真っ白で作ってもらい、本物の絵はあとで `shop/make_scene_blank.py` で貼る(袋の表は check/front_cocker_blank.png)。
```
A warm, natural lifestyle photo, square 1:1. A cozy Japanese kitchen corner in soft afternoon light, with a light-wood floor. The background is softly blurred.

On the floor in the front right, one small closed Japanese pochi-bukuro money envelope stands upright, propped against a small wooden box. We see only its FRONT side: one clean, flat, plain rectangle of matte white paper with crisp square corners. The flap is already closed and folded to the back, so NO flap, NO V-shaped fold, NO seam and NO fold lines are visible on the front. The rectangle is exactly 2:3 in width to height (6.4 cm wide, 9.5 cm tall), not narrower. The front is COMPLETELY BLANK: no drawing, no text, no pattern, no logo, no noshi mark. The envelope faces the camera straight on, flat and not tilted, with all four corners clearly visible and not covered by anything. It takes up about 25% of the image width, large and easy to see.

On the left, a real adult buff-colored American Cocker Spaniel with long, silky, wavy ears sits neatly on the floor in front of an empty white food bowl, looking up at the camera with big, round, pleading eyes, as if asking for a second helping. Real dog, not a cartoon. No people, no hands. The dog does not touch or cover the envelope.

Photorealistic, shallow depth of field, gentle shadows, calm muted colors. No text anywhere in the image.
```

## 動画(Geminiのプロンプト)
Geminiに shop/video_base/cocker_gemini_16x9.png を渡す(新しいチャットで)
```
この絵を、絵のまま動かしてください。カメラは固定して、ズームや寄りはしないでください。
コッカースパニエルが、からっぽのお皿の横にすわったまま、うるうるの目でこちらを見上げます。ときどきゆっくりまばたきをして、首を少しかしげます。長いふわふわの耳が、ほんの少しゆれます。お皿は動きません。
Keep it as a hand-painted ink and watercolor illustration. Not photorealistic. Do not mirror the image. Static camera, no zoom, keep the whole dog in frame.
```
