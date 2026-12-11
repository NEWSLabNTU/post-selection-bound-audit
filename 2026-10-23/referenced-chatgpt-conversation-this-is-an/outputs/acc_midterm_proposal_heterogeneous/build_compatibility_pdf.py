from __future__ import annotations

import argparse
import re
import textwrap
from pathlib import Path

from pypdf import PdfReader
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas


FONT_DIR = Path(r"C:\Windows\Fonts")
# One Unicode font for the complete hidden text layer prevents extractors from
# reordering adjacent CJK and mathematical runs by their geometric positions.
pdfmetrics.registerFont(
    TTFont("CompatibilityText", str(FONT_DIR / "NotoSansSC-VF.ttf"))
)


def image_number(path: Path) -> int:
    match = re.search(r"(\d+)$", path.stem)
    if not match:
        raise ValueError(f"Cannot determine page number from {path}")
    return int(match.group(1))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--images", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    reader = PdfReader(args.source)
    images = sorted(args.images.glob("page-*.jpg"), key=image_number)
    if len(images) != len(reader.pages):
        raise ValueError(f"Expected {len(reader.pages)} page images, found {len(images)}")

    page_width, page_height = A4
    pdf = canvas.Canvas(str(args.output), pagesize=A4, pageCompression=1)
    pdf.setTitle("ACC Heterogeneous Platoon Proposal - Compatibility Export")
    pdf.setAuthor("陸一銘; 楊宥廷; 吳昀宸")
    pdf.setSubject(
        "Flattened visual pages with a canonical searchable text layer for robust extraction"
    )

    for page, image in zip(reader.pages, images):
        pdf.drawImage(
            str(image), 0, 0, width=page_width, height=page_height,
            preserveAspectRatio=False, mask=None,
        )

        # The visible layer is a high-resolution image of the verified vector PDF.
        # The invisible layer below is canonical text extracted from that verified
        # source.  Keeping it at normal baseline positions avoids subscript and
        # OpenType-math loss in third-party PDF parsers.
        text = pdf.beginText(18, page_height - 18)
        text.setTextRenderMode(3)
        # A normal leading larger than the common extractor y-tolerance keeps
        # adjacent hidden lines from being merged into vertical columns.
        text.setLeading(8.0)
        text.setFont("CompatibilityText", 5.0)
        for raw_line in (page.extract_text() or "").splitlines():
            # Noto Sans SC covers the complete CJK/math set used here except
            # precomposed x-dot and script-I.  Their decomposed/plain forms
            # preserve semantics and extract reliably across PDF libraries.
            line = raw_line.replace("ẋ", "ẋ").replace("ℐ", "I")
            chunks = textwrap.wrap(
                line,
                width=100,
                replace_whitespace=False,
                drop_whitespace=False,
                break_long_words=True,
                break_on_hyphens=False,
            ) or [""]
            for chunk in chunks:
                text.textLine(chunk)
        pdf.drawText(text)
        pdf.showPage()

    pdf.save()
    print(args.output)


if __name__ == "__main__":
    main()
