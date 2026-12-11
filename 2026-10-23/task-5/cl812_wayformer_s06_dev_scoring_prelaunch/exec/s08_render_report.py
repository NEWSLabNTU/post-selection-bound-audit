"""Render the checked S08 report and its synthetic log excerpts."""
import hashlib
import json
import re
from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Paragraph


root = Path(__file__).resolve().parents[1]
source = root / "DELIVERY_CL812_S08_PRODUCTION_PREPARATION.md"
raw = source.read_bytes()
digest = hashlib.sha256(raw).hexdigest()
assert digest == "dab447e1a71ab1e12f693bfdd1830fa3a7739486b4a3f5f9375910f91cd05e33"
body, claims = raw.decode("utf-8-sig").split("```claims", 1)
sections = re.split(r"^## (.+)$", body, flags=re.MULTILINE)
receipt = json.loads((root / "records/S08_PRODUCTION_PREPARATION.json").read_text("utf-8-sig"))
for font, name in (("regular", "msyh"), ("bold", "msyhbd")):
    pdfmetrics.registerFont(TTFont(font, f"C:/Windows/Fonts/{name}.ttc", subfontIndex=0))

pdf = Canvas(str(source.with_suffix(".pdf")), pagesize=A4, invariant=1)
pdf.setTitle("CL812 · Wayformer 20261006 生产准备交付")
width, height = A4
margin = 48


def page(number, title):
    pdf.setFillColor(colors.HexColor("#215954"))
    pdf.setFont("bold", 9)
    pdf.drawString(margin, height - 45, "CL812    /    WAYFORMER    /    20261006 生产准备交付")
    pdf.setFillColor(colors.HexColor("#1c3336"))
    pdf.setFont("bold", 22)
    pdf.drawString(margin, height - 88, title)
    pdf.setStrokeColor(colors.HexColor("#adc6bf"))
    pdf.line(margin, 49, width - margin, 49)
    pdf.setFont("regular", 8)
    pdf.drawString(margin, 32, "2026-12-01     ·     补充 08     ·     Markdown 报告 SHA-256  " + digest[:16])
    pdf.drawRightString(width - margin, 32, f"{number} / 4")
    return height - 112


def paragraph(value, y, size=11, leading=18, gap=11):
    style = ParagraphStyle("body", fontName="regular", fontSize=size, leading=leading,
                           wordWrap="CJK", textColor=colors.HexColor("#1c3336"))
    line = escape(value.replace("`", ""))
    line = re.sub(r"\*\*(.*?)\*\*", r'<font name="bold">\1</font>', line)
    block = Paragraph(line, style)
    _, used = block.wrap(width - 2 * margin, 1000)
    if y - used < 59:
        raise ValueError(f"Page overflow near {value[:30]}")
    block.drawOn(pdf, margin, y - used)
    return y - used - gap


for n, (title, section) in enumerate(zip(sections[1::2], sections[2::2]), start=1):
    y = page(n, title)
    for value in section.strip().split("\n\n"):
        if value.startswith("|"):
            for row in value.splitlines()[2:]:
                cells = [c.strip() for c in row.strip("|").split("|")]
                y = paragraph("  ·  ".join(cells), y, 9, 14, 6)
        else:
            y = paragraph(value, y, 10.5 if n == 3 else 11, 17 if n == 3 else 18)
    pdf.showPage()

y = page(4, "试编号新增原文与产物摘要")
for field, label in (("base", "原字节副本"), ("variant", "单编号反例副本")):
    y = paragraph(f"**{label}**", y)
    for line in receipt["log"][field]["added"].strip().splitlines():
        y = paragraph(line, y, 9, 14, 5)
    y -= 10
for code, label in (("C13", "生产组映射"), ("C14", "真实 H5（构建清单登记值）"),
                    ("C15", "构建来历文件")):
    claim = next(line for line in claims.splitlines() if line.startswith(code + " |"))
    fingerprint = re.search(r"\b[0-9a-f]{64}\b", claim).group()
    y = paragraph(f"**{label}**　SHA-256", y, 10, 14, 2)
    y = paragraph(fingerprint, y, 9, 13, 10)
pdf.showPage()
pdf.save()
