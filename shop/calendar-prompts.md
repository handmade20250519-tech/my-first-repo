# 2027年カレンダー(うちの子あるある)の作り方

- 紙面: `python3 make_calendar.py <月> <絵> "<ひとこと>" "<犬種名>" [左,上,右,下]`
  - A4縦・壁かけ(2480×3508・300dpi)。2026-12-16 ユーザーの希望で、はがき版はやめてA4だけ・月曜はじまり・予定を書きこめる枠つきに
  - 上に絵(2200×1480におさめる)、下に日付の枠。日曜・祝日は赤(枠はうすいピンク)、土曜は青(枠はうすい青)。祝日名は日付の下
  - 祝日は make_calendar.py の HOLIDAYS(2027年。春分3/21→3/22振替、秋分9/23)
- 絵は、その子のぽち袋の元の絵(templates/originals/<名前>_clean.png)を添付して Gemini に送る。横 4:3

## 犬版 12か月(2026-12-17 ユーザーと決めた)
| 月 | 犬種 | 場面 |
|---|---|---|
| 1 | ベドリントン・テリア | ひつじ年。どっちが羊?(完成) |
| 2 | 柴犬 | 節分。鬼のお面をつけられそうになって、前足をつっぱって断固拒否 |
| 3 | 狆 | ひなまつり。ひな人形の横でおすまし、ひなあられをじっと見つめる |
| 4 | 秋田犬 | お花見。満開の桜より、お団子をじっと見つめる |
| 5 | チワワ | こいのぼりに、小さな体でずっと吠える |
| 6 | トイプードル | 雨の日。カッパを着せられて、玄関で散歩を拒否 |
| 7 | ラブラドール | 七夕。笹の短冊(白いまま・文字なし)を、おやつとまちがえてかじる |
| 8 | フレンチ・ブルドッグ | ひんやりマットの上で、とけている |
| 9 | ワイヤーダックス | お月見。お団子をねらう(ユーザーの家の子。特別な月) |
| 10 | ポメラニアン | ハロウィン。かぼちゃの仮装で固まる |
| 11 | コーギー | 落ち葉の山にとびこんで、おしりだけ出ている |
| 12 | ゴールデン・レトリーバー | クリスマス(今あるクリスマスカードの絵を使う) |

次は2月(柴犬)の指示文から。猫版はそのあと。BASE(sopo-studio)のお店づくりも少しずつ進める(ロゴは brand/sopo-studio)。

## 1月 ベドリントン・テリア(ひつじ年。どっちが羊?)
2026-12-16 ユーザーの案。2027年は未年なので、羊に似たベドリントン。元の絵(羊のぬいぐるみと並んでいる)を添付。
```
Paint this in exactly the same drawing style as the attached original painting: fine, hand-drawn sumi ink lines made with a brush pen, thin and slightly uneven, with a little dry-brush texture; no thick, uniform black outlines; light, transparent watercolor washes with soft bleeding edges; the dog's face natural and realistic, not cartoonish or anime-style.

Please paint a new picture of the same Bedlington Terrier and the same small white toy lamb as in the attached painting, keeping the dog's exact face, soft curly coat, ears and body shape.

Scene: a calm Japanese New Year morning in a traditional tatami room. The Bedlington Terrier and the white lamb sit side by side on a red zabuton cushion, both facing the viewer and tilting their heads to the same side at exactly the same angle, as if the dog is trying to look like a sheep for the Year of the Sheep. The dog wears a small red-and-white New Year cord bow (mizuhiki-style) on its neck, and the lamb wears a matching one. They look so alike that it is hard to tell which one is the sheep.

Behind them, a little to the side: a kagami mochi (two round white rice cakes with a small orange on top) on a small wooden stand, and a simple arrangement of pine, red plum blossoms and red nandina berries. Soft winter morning light through a shoji screen. Keep the background simple and pale so the two white figures stand out.

The picture fades softly into plain white paper toward all four edges (vignette). Landscape 4:3, high resolution. No text, letters, numbers, seals or signatures anywhere, and no calligraphy scroll.
```

1回目は顔がドゥードルっぽくなった(段差のあるおでこ・もじゃもじゃの口まわり)。絵と元の絵の両方を添付して、次の文で顔だけ直した(2026-12-16 採用: templates/calendar/bedlington_01.jpg)。
```
Please keep this picture exactly as it is (the room, the red cushion, the lamb, the New Year decorations, the pose and the drawing style), and only change the dog's head so that it looks like a real Bedlington Terrier, exactly like the dog in the second attached painting: a narrow, pear-shaped head with no stop, so the forehead and the long muzzle form one smooth, straight line; a soft, rounded topknot of fluffy hair on top of the head; thin, low-set ears with a silky tassel of hair only at the tips; a clean, smooth muzzle without a shaggy beard or mustache; small, gentle almond-shaped eyes. Same soft ink-and-watercolor style. No text anywhere.
```

## 2月 柴犬(節分。鬼の役は、やりません。)
柴は元の絵が残っていないので、クリスマスカードの「拒否シバ」(templates/xmas/shiba_xmas.jpg)を添付する。同じ画風・同じ拒否のポーズを引きつげる。
```
Paint this in exactly the same drawing style as the attached painting: fine, hand-drawn sumi ink lines made with a brush pen, thin and slightly uneven, with a little dry-brush texture; no thick, uniform black outlines; light, transparent watercolor washes with soft bleeding edges; the dog's face natural and realistic, not cartoonish or anime-style.

Please paint a new picture of the same Shiba Inu as in the attached painting, keeping its exact face, red-and-cream coat, curled tail and the same stubborn refusing pose. Remove everything about Christmas: no Santa, no reindeer, no sleigh, no antlers, no snow, no roof.

Scene: Setsubun, the Japanese bean-throwing festival in early February, in a bright traditional tatami room with shoji screens. From the right edge, only a person's two hands and forearms in a soft knitted sweater gently hold out a small red oni (ogre) paper mask with two little yellow horns and a thin elastic band, trying to put it on the Shiba so it can play the oni. The Shiba firmly refuses: it sits planted on the tatami with its front legs stiff and pushed forward, leaning back, its head turned sharply away from the mask, eyes half closed, nose in the air, with a grumpy, unamused "absolutely not" expression.

In front of the dog, a small square wooden masu box full of roasted soybeans, with a few beans scattered on the tatami. A small sprig of holly (hiiragi) in a vase in the background. The oni mask is cute and friendly, not scary. Keep the background simple and pale so the dog stands out.

The picture fades softly into plain white paper toward all four edges (vignette). Landscape 4:3, high resolution. No text, letters, numbers, seals or signatures anywhere.
```

2026-12-17 採用: templates/calendar/shiba_02.jpg(柊いわしも自然に入った)。ひとこと「鬼の役は、やりません。」
行事(節分・ひなまつり・七夕・十五夜 9/15 など)は make_calendar.py の EVENTS に入れ、日付の下にうすい色で出す。

## 3月 狆(ひなまつり。わたしも、おひなさま。)
元の絵(templates/originals/chin.jpg。白黒・片方の前足を上げている)を添付する。
```
Paint this in exactly the same drawing style as the attached original painting: fine, hand-drawn sumi ink lines made with a brush pen, thin and slightly uneven, with a little dry-brush texture; no thick, uniform black outlines; light, transparent watercolor washes with soft bleeding edges; the dog's face natural and realistic, not cartoonish or anime-style.

Please paint a new picture of the same Japanese Chin as in the attached painting, keeping its exact face, black-and-white long silky coat, plumed tail and the same cute pose with one front paw raised. Do not include any text from the original.

Scene: Hinamatsuri, the Japanese Doll Festival in early March, in a bright, calm tatami room. A small, simple two-step hina doll display covered with a red felt cloth: on the top step, the emperor and empress dolls in elegant kimono with a small gold folding screen behind them; on the lower step, a pair of small paper lanterns (bonbori) and little vases of pink peach blossoms. The dolls are small and softly painted, with gentle, simple faces.

The Japanese Chin sits right on the lower step of the red cloth between the lanterns, very prim and upright, as if it were one of the hina dolls, wearing a tiny red-and-gold kimono-patterned ribbon on its neck. But its eyes are glancing sideways at a small lacquered dish of colorful hina-arare rice crackers (pink, white, green and yellow) placed on the tatami just in front of the display, and it raises one front paw a little, hoping for a treat.

Keep the background simple and pale, with soft spring light from a shoji screen, so the dog stands out. Balanced composition with the dog clearly the center of attention.

The picture fades softly into plain white paper toward all four edges (vignette). Landscape 4:3, high resolution. No text, letters, numbers, seals or signatures anywhere.
```

2026-12-17 採用: templates/calendar/chin_03.jpg(狆がひな飾りの真ん中に、主役のようにすわった)。ひとこと「わたしも、おひなさま。」犬種名「狆(ちん)」

## 4月 秋田犬(お花見。花より、だんご。)
秋田は元の絵が残っていないので、ポストカードの絵から犬だけ切り出した templates/originals/akita_from_postcard.png を添付する。
```
Paint this in exactly the same drawing style as the attached original painting: fine, hand-drawn sumi ink lines made with a brush pen, thin and slightly uneven, with a little dry-brush texture; no thick, uniform black outlines; light, transparent watercolor washes with soft bleeding edges; the dog's face natural and realistic, not cartoonish or anime-style.

Please paint a new picture of the same Akita dog as in the attached painting, keeping its exact face, red-and-white coat, curled tail and big, sturdy body. Remove the snow.

Scene: hanami, cherry-blossom viewing in a park on a sunny spring day. Behind the dog, a beautiful cherry tree in full bloom with soft pink blossoms, and a few petals gently falling. The Akita sits big and dignified on a red felt picnic mat on the grass, with its back to the beautiful cherry blossoms, completely ignoring them. Instead it stares intently, with serious, focused eyes and a tiny drop of drool, at a plate of hanami dango (skewers of three small round rice dumplings: pink, white and green) placed on the mat right in front of its nose, next to a small lacquered bento box and a cup of green tea. A couple of cherry petals have landed on its head without it noticing.

Keep the background soft and pale so the dog stands out. The dog is clearly the center of attention, large in the picture.

The picture fades softly into plain white paper toward all four edges (vignette). Landscape 4:3, high resolution. No text, letters, numbers, seals or signatures anywhere.
```

2026-12-17 採用: templates/calendar/akita_04.jpg(目線はお団子に合わないが、よだれをたらして我慢している顔)。ひとこと「花より、だんご。（がまん中）」

## 5月 チワワ(こいのぼり。空に、でっかい魚がいる!)
元の絵(templates/originals/chihuahua.png。吠えながらぷるぷるしている)を添付する。
```
Paint this in exactly the same drawing style as the attached original painting: fine, hand-drawn sumi ink lines made with a brush pen, thin and slightly uneven, with a little dry-brush texture; no thick, uniform black outlines; light, transparent watercolor washes with soft bleeding edges; the dog's face natural and realistic, not cartoonish or anime-style.

Please paint a new picture of the same Chihuahua as in the attached painting, keeping its exact face, big ears, cream-and-white coat and the same brave barking pose with its legs braced and a few small trembling lines beside its legs. Do not include any text from the original.

Scene: Children's Day in early May, a sunny garden with green grass under a clear blue sky. Above, a set of huge koinobori carp streamers (a big black carp, a red carp and a small blue carp, with a colorful windsock on top) swims proudly in the wind on a tall pole. The tiny Chihuahua stands bravely on the grass at the bottom, looking straight up at the enormous carp and barking at them with all its might, its mouth open and its big ears pricked up, trembling a little but not giving up. The koinobori look enormous compared with the tiny dog, which is funny.

The dog is in the lower part of the picture and clearly the center of attention; the carp are big but softly painted. Keep the background simple and pale so the dog stands out.

The picture fades softly into plain white paper toward all four edges (vignette). Landscape 4:3, high resolution. No text, letters, numbers, family crests, seals or signatures anywhere.
```

2026-12-17 採用: templates/calendar/chihuahua_05.jpg。ひとこと「空に、でっかい魚がいる!」

## 6月 トイプードル(雨の日。散歩は、また今度。)
添付する絵: templates/originals/toypoodle_from_postcard.png(ポストカードから犬だけ切り出した)
```
Paint this in exactly the same drawing style as the attached original painting: fine, hand-drawn sumi ink lines made with a brush pen, thin and slightly uneven, with a little dry-brush texture; no thick, uniform black outlines; light, transparent watercolor washes with soft bleeding edges; the dog's face natural and realistic, not cartoonish or anime-style.

Please paint a new picture of the same Toy Poodle as in the attached painting, keeping its exact face, apricot curly coat and the little pink ribbon on its ear. Do not include any text from the original.

Scene: a rainy day in June, at the genkan (entrance) of a Japanese house. The front door is open and outside it is raining softly, with blooming hydrangeas (blue and purple ajisai) by the door and raindrops falling. The Toy Poodle is wearing a little yellow raincoat with a hood, put on by its owner for a walk, and a leash is attached to its harness, stretching taut out of the frame toward the door. But the poodle firmly refuses: it sits planted on the genkan floor with its front legs stiff, leaning back, looking at the rain with a deeply unhappy, sulky face, ears drooping. A small pair of rain boots stands nearby.

Keep the background simple and pale so the dog stands out; the dog is clearly the center of attention.

The picture fades softly into plain white paper toward all four edges (vignette). Landscape 4:3, high resolution. No text, letters, numbers, seals or signatures anywhere.
```

## 7月 ラブラドール(七夕。ねがいごと:おやつ。)
添付する絵: templates/originals/labrador.jpg(銀のお皿をくわえて走ってくる)
```
Paint this in exactly the same drawing style as the attached original painting: fine, hand-drawn sumi ink lines made with a brush pen, thin and slightly uneven, with a little dry-brush texture; no thick, uniform black outlines; light, transparent watercolor washes with soft bleeding edges; the dog's face natural and realistic, not cartoonish or anime-style.

Please paint a new picture of the same yellow Labrador Retriever as in the attached painting, keeping its exact face, coat color and friendly expression. Do not include the bowl or any text from the original.

Scene: Tanabata, the Star Festival in early July, on the engawa (wooden veranda) of a Japanese house on a summer evening. A tall bamboo branch decorated for Tanabata stands beside the veranda, with colorful paper strips (tanzaku) in pink, yellow, blue and green, and paper chains and paper streamers hanging from it. The tanzaku are completely blank, with no writing at all. The Labrador sits happily under the bamboo and is gently chewing on the end of one blank yellow paper strip, as if it were a treat, with a satisfied, innocent face and its tail wagging. A string of the decorations hangs slightly pulled down by the dog. Soft summer twilight with a few stars and a hint of the Milky Way in a pale blue-violet sky.

Keep the background simple and pale so the dog stands out; the dog is clearly the center of attention.

The picture fades softly into plain white paper toward all four edges (vignette). Landscape 4:3, high resolution. No text, letters, numbers, seals or signatures anywhere.
```

## 8月 フレンチ・ブルドッグ(ひんやりマットから、うごけません。)
添付する絵: templates/originals/frenchbulldog.jpg(へそ天でごろん)
```
Paint this in exactly the same drawing style as the attached original painting: fine, hand-drawn sumi ink lines made with a brush pen, thin and slightly uneven, with a little dry-brush texture; no thick, uniform black outlines; light, transparent watercolor washes with soft bleeding edges; the dog's face natural and realistic, not cartoonish or anime-style.

Please paint a new picture of the same French Bulldog as in the attached painting, keeping its exact face, dark brindle coat with the white patch on its chest, bat ears and the same relaxed pose lying on its back. Do not include any text from the original.

Scene: a very hot summer afternoon in a Japanese living room. The French Bulldog lies completely melted, flat on its back with its legs loose and its tongue slightly out, on a light blue cool gel mat on the wooden floor, looking blissfully relaxed, as if it has melted into the mat. Around it: an electric fan blowing gently, a glass wind chime (furin) hanging by the open window with a sudare bamboo blind, a slice of watermelon on a plate, and a glass of iced barley tea with condensation. Bright summer light outside the window, soft shade inside.

Keep the background simple and pale so the dog stands out; the dog is clearly the center of attention.

The picture fades softly into plain white paper toward all four edges (vignette). Landscape 4:3, high resolution. No text, letters, numbers, seals or signatures anywhere.
```

## 9月 ワイヤーダックス(お月見。おだんご、ひとつだけ……。)
添付する絵: templates/originals/wire.png(ユーザーの家の子の絵)
```
Paint this in exactly the same drawing style as the attached original painting: fine, hand-drawn sumi ink lines made with a brush pen, thin and slightly uneven, with a little dry-brush texture; no thick, uniform black outlines; light, transparent watercolor washes with soft bleeding edges; the dog's face natural and realistic, not cartoonish or anime-style.

Please paint a new picture of the same Wire-haired Dachshund as in the attached painting, keeping its exact face, wiry brindle-gray coat, beard and eyebrows and long low body. Do not include the grass in its mouth or any text from the original.

Scene: Tsukimi, moon viewing in mid-September, on the engawa (wooden veranda) of a Japanese house at night. A huge, bright full moon shines in the deep blue night sky, and pampas grass (susuki) sways in a vase. On a small wooden stand (sanbo) there is a neat pyramid of white round tsukimi dango. The Wire-haired Dachshund sits right next to the stand, not looking at the moon at all: it stares with great concentration at the dango pyramid, its nose stretched toward it, eyebrows raised, one front paw lifted, with a tiny drop of drool, as if thinking "just one...". Its silhouette is softly lit by the moonlight.

Keep the colors soft and not too dark, so the dog stands out clearly; the dog is clearly the center of attention.

The picture fades softly into plain white paper toward all four edges (vignette). Landscape 4:3, high resolution. No text, letters, numbers, seals or signatures anywhere.
```

## 10月 ポメラニアン(ハロウィン。かぼちゃのまま、固まりました。)
添付する絵: templates/originals/pomeranian.jpg(元気に走ってくる)
```
Paint this in exactly the same drawing style as the attached original painting: fine, hand-drawn sumi ink lines made with a brush pen, thin and slightly uneven, with a little dry-brush texture; no thick, uniform black outlines; light, transparent watercolor washes with soft bleeding edges; the dog's face natural and realistic, not cartoonish or anime-style.

Please paint a new picture of the same Pomeranian as in the attached painting, keeping its exact face and fluffy cream coat. Do not include any text from the original.

Scene: Halloween at home in late October. The fluffy Pomeranian is wearing a round orange pumpkin costume with a little green stem hat, put on by its owner, so only its face and tiny paws stick out of the pumpkin. It stands frozen stiff in the middle of the room, completely motionless, eyes wide and blank, mouth shut, as if it does not know how to move in the costume. Around it: a few carved jack-o'-lanterns with soft warm candle light, a small basket of wrapped candies, autumn leaves and a little paper bat garland. The mood is cute and cozy, not scary.

Keep the background simple and pale so the dog stands out; the dog is clearly the center of attention.

The picture fades softly into plain white paper toward all four edges (vignette). Landscape 4:3, high resolution. No text, letters, numbers, seals or signatures anywhere.
```

## 11月 コーギー(落ち葉に、とびこみました。)
添付する絵: templates/originals/corgi.jpg(おしりを向けてふせている)
```
Paint this in exactly the same drawing style as the attached original painting: fine, hand-drawn sumi ink lines made with a brush pen, thin and slightly uneven, with a little dry-brush texture; no thick, uniform black outlines; light, transparent watercolor washes with soft bleeding edges; the dog's face natural and realistic, not cartoonish or anime-style.

Please paint a new picture of the same Pembroke Welsh Corgi as in the attached painting, keeping its exact red-and-white coat, short legs and fluffy round bottom. Do not include any text from the original.

Scene: a park on a sunny late-autumn day, with maple and ginkgo trees in red, orange and golden yellow. On the ground is a big, soft pile of fallen leaves. The Corgi has just dived head-first into the leaf pile: its whole head and front half are buried in the leaves, and only its fluffy round bottom and short back legs stick out of the pile, wiggling happily. A few leaves are flying up in the air around it. A rake leans against a tree nearby.

Keep the background simple and pale so the dog stands out; the dog is clearly the center of attention.

The picture fades softly into plain white paper toward all four edges (vignette). Landscape 4:3, high resolution. No text, letters, numbers, seals or signatures anywhere.
```

2026-12-17 6月採用: templates/calendar/toypoodle_06.jpg。ひとこと「雨の日の散歩は、また今度。」

### 7月 採用（作り直し）
- 短冊をかじる案・骨クッキー案は「理由が伝わらない」ため不採用。
- スイカ案（縁側でスイカを見つめる／スイカの絵の短冊）を採用 → templates/calendar/labrador_07.jpg
- ひとこと:「ねがいごと、もうすぐかないそう。」

### 8月 採用
- templates/calendar/frenchbulldog_08.jpg(扇風機・ひんやりマットでへそ天)
- ひとこと:「ひんやりマットから、うごけません。」

### 9月 採用
- 最初の絵は目線がお団子に合わず、落書きもあったため修正 → templates/calendar/wire_09.jpg
- ひとこと:「おだんご、ひとつだけ……。」

### 10月 採用
- templates/calendar/pomeranian_10.jpg(かぼちゃの着ぐるみ)
- ひとこと:「かぼちゃのまま、固まりました。」

### 11月 採用
- 最初の絵はおしりだけでコーギーと分からず、顔を出す絵に修正 → templates/calendar/corgi_11.jpg
- ひとこと:「落ち葉のなかから、こんにちは。」

### 12月 採用
- 既存の templates/xmas/golden_xmas.jpg(1500x1125)を使用
- ひとこと:「サンタさん、これにもプレゼントお願いします。」(長いので自動で少し小さく表示)

## 表紙・まとめPDF
- 表紙: shop/make_calendar_cover.py → calendar/cal2027_00_cover.png(12か月の絵を3×4に並べる)
- まとめ: shop/make_calendar_book.py → calendar/uchinoko_calendar2027_dogs.pdf(13ページ・A4・しおりつき・約13MB)

### 4月 差し替え(秋田犬 → 日本スピッツ)
- 秋田犬(赤毛)が2月の柴犬とそっくりに見えるため変更。白い秋田犬も試したが、食べものの場面(4月だんご・7月スイカ・9月だんご)が多いので場面ごと変更。
- 桜吹雪の川べりで、日本スピッツが花びらを浴びている絵 → templates/calendar/spitz_04.jpg
- ひとこと:「桜吹雪、あびてます。」
- 表紙とまとめPDFも作り直し済み。

## 出品画像
- shop/make_calendar_listing.py → shop/listing_calendar2027_dogs_1〜4.jpg(2000×2000)
  1:表紙+11月の重ね 2:12か月一覧 3:6月を大きく+ポイント 4:月と犬種・ひとこと一覧
