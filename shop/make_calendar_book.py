"""表紙+12か月を1つのPDF(A4・300dpi・しおりつき)にまとめる。
使い方: python3 make_calendar_book.py  → calendar/uchinoko_calendar2027_dogs.pdf"""
import io
from PIL import Image
from pypdf import PdfReader, PdfWriter
from make_calendar import OUT, YEAR

names = [f"cal{YEAR}_00_cover"] + [f"cal{YEAR}_{m:02d}" for m in range(1, 13)]
ims = [Image.open(OUT / f"{n}.png").convert("RGB") for n in names]
buf = io.BytesIO()
ims[0].save(buf, "PDF", save_all=True, append_images=ims[1:], resolution=300, quality=92)
r = PdfReader(io.BytesIO(buf.getvalue()))
w = PdfWriter()
for i, p in enumerate(r.pages):
    w.add_page(p)
    w.add_outline_item("表紙" if i == 0 else f"{i}月", i)
out = OUT / f"uchinoko_calendar{YEAR}_dogs.pdf"
w.write(out)
print("done:", out.name, len(r.pages), "pages")
