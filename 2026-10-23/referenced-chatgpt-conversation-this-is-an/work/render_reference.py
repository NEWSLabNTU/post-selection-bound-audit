from pathlib import Path
import sys
import pdfplumber
import pypdfium2 as pdfium

sys.stdout.reconfigure(encoding="utf-8")

source = Path(r"C:\Users\12254\AppData\Local\Temp\codex-file-preview-pjqPKE\Numerical_Analysis_Midterm_YimingLu.pdf")
out_dir = Path(r"D:\Codex\2026-10-23\referenced-chatgpt-conversation-this-is-an\work\reference_render")
out_dir.mkdir(parents=True, exist_ok=True)

with pdfplumber.open(source) as pdf:
    for i, page in enumerate(pdf.pages[:5], start=1):
        print(f"\n--- PAGE {i} ---\n")
        print((page.extract_text(layout=True) or "")[:8000])

document = pdfium.PdfDocument(str(source))
for index in range(min(4, len(document))):
    page = document[index]
    bitmap = page.render(scale=1.6)
    bitmap.to_pil().save(out_dir / f"reference-{index + 1}.png")
