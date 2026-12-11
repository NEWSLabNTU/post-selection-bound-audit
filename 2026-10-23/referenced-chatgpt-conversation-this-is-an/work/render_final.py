from pathlib import Path
import sys
import pdfplumber
import pypdfium2 as pdfium

sys.stdout.reconfigure(encoding="utf-8")
source = Path(r"D:\Codex\2026-10-23\referenced-chatgpt-conversation-this-is-an\work\f1tenth_research_journal\F1TENTH_Research_Journal_Yiming_Lu_2026-10-23.pdf")
out_dir = Path(r"D:\Codex\2026-10-23\referenced-chatgpt-conversation-this-is-an\work\final_render")
out_dir.mkdir(parents=True, exist_ok=True)

with pdfplumber.open(source) as pdf:
    print(f"pages={len(pdf.pages)}")
    for i, page in enumerate(pdf.pages, start=1):
        text = page.extract_text() or ""
        print(f"page {i}: chars={len(text)}")

document = pdfium.PdfDocument(str(source))
for index in range(len(document)):
    bitmap = document[index].render(scale=1.45)
    bitmap.to_pil().save(out_dir / f"page-{index + 1}.png")

from PIL import Image, ImageOps, ImageDraw
thumbs = []
for index in range(len(document)):
    page_image = Image.open(out_dir / f"page-{index + 1}.png").convert("RGB")
    page_image.thumbnail((420, 595))
    tile = Image.new("RGB", (440, 625), "white")
    tile.paste(page_image, ((440 - page_image.width) // 2, 20))
    ImageDraw.Draw(tile).text((10, 5), f"Page {index + 1}", fill="black")
    thumbs.append(tile)
sheet = Image.new("RGB", (1320, 1250), "#dddddd")
for index, tile in enumerate(thumbs):
    sheet.paste(tile, ((index % 3) * 440, (index // 3) * 625))
sheet.save(out_dir / "contact_sheet.png")
