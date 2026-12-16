# 2027年カレンダー(うちの子あるある)の作り方

- 紙面: `python3 make_calendar.py <月> <絵> "<ひとこと>" "<犬種名>" [左,上,右,下]`
  - A4縦・壁かけ(2480×3508・300dpi)。2026-12-16 ユーザーの希望で、はがき版はやめてA4だけ・月曜はじまり・予定を書きこめる枠つきに
  - 上に絵(2200×1480におさめる)、下に日付の枠。日曜・祝日は赤(枠はうすいピンク)、土曜は青(枠はうすい青)。祝日名は日付の下
  - 祝日は make_calendar.py の HOLIDAYS(2027年。春分3/21→3/22振替、秋分9/23)
- 絵は、その子のぽち袋の元の絵(templates/originals/<名前>_clean.png)を添付して Gemini に送る。横 4:3

## 1月 ベドリントン・テリア(ひつじ年。どっちが羊?)
2026-12-16 ユーザーの案。2027年は未年なので、羊に似たベドリントン。元の絵(羊のぬいぐるみと並んでいる)を添付。
```
Paint this in exactly the same drawing style as the attached original painting: fine, hand-drawn sumi ink lines made with a brush pen, thin and slightly uneven, with a little dry-brush texture; no thick, uniform black outlines; light, transparent watercolor washes with soft bleeding edges; the dog's face natural and realistic, not cartoonish or anime-style.

Please paint a new picture of the same Bedlington Terrier and the same small white toy lamb as in the attached painting, keeping the dog's exact face, soft curly coat, ears and body shape.

Scene: a calm Japanese New Year morning in a traditional tatami room. The Bedlington Terrier and the white lamb sit side by side on a red zabuton cushion, both facing the viewer and tilting their heads to the same side at exactly the same angle, as if the dog is trying to look like a sheep for the Year of the Sheep. The dog wears a small red-and-white New Year cord bow (mizuhiki-style) on its neck, and the lamb wears a matching one. They look so alike that it is hard to tell which one is the sheep.

Behind them, a little to the side: a kagami mochi (two round white rice cakes with a small orange on top) on a small wooden stand, and a simple arrangement of pine, red plum blossoms and red nandina berries. Soft winter morning light through a shoji screen. Keep the background simple and pale so the two white figures stand out.

The picture fades softly into plain white paper toward all four edges (vignette). Landscape 4:3, high resolution. No text, letters, numbers, seals or signatures anywhere, and no calligraphy scroll.
```
