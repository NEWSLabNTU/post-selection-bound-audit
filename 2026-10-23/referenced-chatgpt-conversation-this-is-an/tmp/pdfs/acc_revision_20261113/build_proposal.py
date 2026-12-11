from pathlib import Path
import html
import re

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    KeepTogether,
    ListFlowable,
    ListItem,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)
from reportlab.graphics.shapes import Drawing, Line, Polygon, Rect, String


ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "proposal_content.md"
# Use a versioned filename so PDF viewers cannot silently retain a cached
# rendering of an earlier revision that used the same path.
OUTPUT = ROOT / "ACC_Midterm_Proposal_Heterogeneous_Platoon_Final_v5.pdf"

FONT_DIR = Path(r"C:\Windows\Fonts")
pdfmetrics.registerFont(TTFont("Song", str(FONT_DIR / "simsun.ttc"), subfontIndex=0))
pdfmetrics.registerFont(TTFont("JhengHeiBold", str(FONT_DIR / "msjhbd.ttc"), subfontIndex=0))
pdfmetrics.registerFont(TTFont("TimesNR", str(FONT_DIR / "times.ttf")))
pdfmetrics.registerFont(TTFont("TimesNRBold", str(FONT_DIR / "timesbd.ttf")))
pdfmetrics.registerFont(TTFont("TimesNRItalic", str(FONT_DIR / "timesi.ttf")))
# Use the regular Cambria face for mathematical text.  The OpenType Math
# subfont produced incomplete ToUnicode maps in some PDF extractors, causing
# visible equations to copy as missing symbols or stray apostrophes.
pdfmetrics.registerFont(TTFont("Cambria", str(FONT_DIR / "cambria.ttc"), subfontIndex=0))
pdfmetrics.registerFontFamily(
    "Song", normal="Song", bold="JhengHeiBold", italic="Song", boldItalic="JhengHeiBold"
)
pdfmetrics.registerFontFamily(
    "TimesNR", normal="TimesNR", bold="TimesNRBold", italic="TimesNRItalic", boldItalic="TimesNRBold"
)

PAGE_W, PAGE_H = A4
LEFT = 25 * mm
RIGHT = 25 * mm
TOP = 25 * mm
BOTTOM = 24 * mm
CONTENT_W = PAGE_W - LEFT - RIGHT

styles = getSampleStyleSheet()
body = ParagraphStyle(
    "BodyTC",
    parent=styles["BodyText"],
    fontName="Song",
    fontSize=9.9,
    leading=14.9,
    alignment=TA_JUSTIFY,
    wordWrap="CJK",
    textColor=colors.black,
    firstLineIndent=19.8,
    spaceAfter=4,
    allowWidows=0,
    allowOrphans=0,
)
body_noindent = ParagraphStyle("BodyNoIndent", parent=body, firstLineIndent=0)
body_center = ParagraphStyle("BodyCenter", parent=body_noindent, alignment=TA_CENTER)
abstract_body = ParagraphStyle(
    "AbstractBody", parent=body, fontSize=9.25, leading=13.25, firstLineIndent=0, spaceAfter=2.5
)
h1 = ParagraphStyle(
    "H1", parent=body_noindent, fontName="JhengHeiBold", fontSize=14, leading=18,
    spaceBefore=8, spaceAfter=5, keepWithNext=1
)
h2 = ParagraphStyle(
    "H2", parent=body_noindent, fontName="JhengHeiBold", fontSize=11.6, leading=15.5,
    spaceBefore=7, spaceAfter=3.5, keepWithNext=1
)
title_zh = ParagraphStyle(
    "TitleZH", parent=body_center, fontName="JhengHeiBold", fontSize=18.0, leading=23, spaceAfter=3
)
subtitle_en = ParagraphStyle(
    "SubtitleEN", parent=body_center, fontName="TimesNRItalic", fontSize=11.6, leading=15, spaceAfter=0
)
doc_type = ParagraphStyle(
    "DocType", parent=body_center, fontName="JhengHeiBold", fontSize=10.6, leading=14, spaceAfter=0
)
metadata = ParagraphStyle(
    "Metadata", parent=body_center, fontName="TimesNR", fontSize=10.5, leading=14.5, spaceAfter=0
)
metadata_cjk = ParagraphStyle(
    "MetadataCJK", parent=body_center, fontName="Song", fontSize=10.6, leading=14.5, spaceAfter=0
)
author_affiliation = ParagraphStyle(
    "AuthorAffiliation", parent=body_center, fontName="TimesNR", fontSize=8.25, leading=10.8, spaceAfter=0
)
abstract_head = ParagraphStyle(
    "AbstractHead", parent=body_center, fontName="JhengHeiBold", fontSize=10.8, leading=14, spaceAfter=4
)
caption_style = ParagraphStyle(
    "Caption", parent=body_center, fontName="Song", fontSize=8.55, leading=11.3, spaceBefore=3.5, spaceAfter=5
)
table_cell = ParagraphStyle(
    "TableCell", parent=body_noindent, fontSize=8.45, leading=11.6, alignment=TA_LEFT, spaceAfter=0
)
table_head = ParagraphStyle(
    "TableHead", parent=table_cell, fontName="JhengHeiBold", alignment=TA_LEFT
)
equation_style = ParagraphStyle(
    "Equation", parent=body_center, fontName="Cambria", fontSize=10.9, leading=14.8, spaceAfter=0
)
eq_no_style = ParagraphStyle(
    "EqNo", parent=body_noindent, fontName="TimesNR", fontSize=9.1, leading=14.8, alignment=TA_CENTER
)
reference_style = ParagraphStyle(
    "Reference", parent=body_noindent, fontName="TimesNR", fontSize=8.9, leading=12.3,
    leftIndent=7 * mm, firstLineIndent=-7 * mm, spaceAfter=4, alignment=TA_LEFT
)
note_style = ParagraphStyle(
    "Note", parent=body_noindent, fontSize=8.8, leading=12.2, leftIndent=4 * mm, rightIndent=4 * mm,
    borderWidth=0.45, borderColor=colors.Color(0.45, 0.45, 0.45), borderPadding=6,
    spaceBefore=3, spaceAfter=3
)


def P(text, style=body):
    return Paragraph(text, style)


def H1(number, text):
    return Paragraph(f"{number}&nbsp;&nbsp;{text}", h1)


def H2(number, text):
    return Paragraph(f"{number}&nbsp;&nbsp;{text}", h2)


def equation(text, number):
    t = Table(
        [[Paragraph(text, equation_style), Paragraph(f"({number})", eq_no_style)]],
        colWidths=[CONTENT_W - 18 * mm, 18 * mm],
        hAlign="LEFT",
    )
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    return t


def numbered(items):
    return ListFlowable(
        [ListItem(P(item, body_noindent), leftIndent=0) for item in items],
        bulletType="1", start="1", leftIndent=17, bulletFontName="TimesNR", bulletFontSize=9.5,
        bulletOffsetY=1, spaceBefore=2, spaceAfter=3
    )


def bullets(items):
    return ListFlowable(
        [ListItem(P(item, body_noindent), leftIndent=0) for item in items],
        bulletType="bullet", bulletChar="•", leftIndent=17, bulletFontName="TimesNR",
        bulletFontSize=9.5, bulletOffsetY=1, spaceBefore=2, spaceAfter=3
    )


def booktabs(data, widths, caption=None, font_size=None):
    cell = table_cell
    head = table_head
    if font_size:
        cell = ParagraphStyle("TempCell", parent=table_cell, fontSize=font_size, leading=font_size + 2.8)
        head = ParagraphStyle("TempHead", parent=table_head, fontSize=font_size, leading=font_size + 2.8)
    converted = []
    for r, row in enumerate(data):
        converted.append([Paragraph(str(value), head if r == 0 else cell) for value in row])
    t = Table(converted, colWidths=widths, repeatRows=1, hAlign="CENTER")
    t.setStyle(TableStyle([
        ("LINEABOVE", (0, 0), (-1, 0), 0.8, colors.black),
        ("LINEBELOW", (0, 0), (-1, 0), 0.4, colors.Color(0.35, 0.35, 0.35)),
        ("LINEBELOW", (0, -1), (-1, -1), 0.8, colors.black),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 3.4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.4),
    ]))
    if caption:
        return KeepTogether([Paragraph(caption, caption_style), t, Spacer(1, 3)])
    return t


def workflow_figure():
    d = Drawing(CONTENT_W, 96)
    x0, y, w, h, gap = 5, 37, 91, 34, 16
    labels = [
        ("H / O / A", "三種車隊配置"),
        ("固定 θN", "比較異質性與排列"),
        ("θN / θC", "配置內比較整定"),
        ("逐車與頭尾指標", "ISO 參考線"),
    ]
    for i, (a, b) in enumerate(labels):
        x = x0 + i * (w + gap)
        d.add(Rect(x, y, w, h, strokeColor=colors.black, fillColor=None, strokeWidth=0.7, rx=2, ry=2))
        title_font = "TimesNRBold" if i == 0 else ("Cambria" if i == 2 else "JhengHeiBold")
        d.add(String(x + w / 2, y + 20, a, textAnchor="middle", fontName=title_font, fontSize=8.6))
        d.add(String(x + w / 2, y + 8, b, textAnchor="middle", fontName="Song", fontSize=7.9))
        if i < 3:
            x1 = x + w + 2
            x2 = x + w + gap - 3
            d.add(Line(x1, y + h / 2, x2, y + h / 2, strokeWidth=0.7))
            d.add(Polygon([x2, y + h / 2, x2 - 5, y + h / 2 + 2.5, x2 - 5, y + h / 2 - 2.5], fillColor=colors.black))
    d.add(Line(x0 + 4 * (w + gap) - gap - 8, 20, x0 + 5, 20, strokeWidth=0.55))
    d.add(Polygon([x0 + 5, 20, x0 + 10, 22.5, x0 + 10, 17.5], fillColor=colors.black))
    d.add(String(CONTENT_W / 2, 6, "先控制單一因素，再檢查交互影響與數值一致性", textAnchor="middle", fontName="Song", fontSize=8.1))
    return KeepTogether([d, Paragraph("<b>Figure 1:</b> 分階段車隊配置與整定比較流程。", caption_style)])


def author_block():
    names = ["陸一銘", "楊宥廷", "吳昀宸"]
    affiliations = [
        "Department of Mechanical Engineering<br/>National Taiwan University",
        "Department of Civil Engineering<br/>National Taiwan University",
        "Department of Mechanical Engineering<br/>National Taiwan University",
    ]
    table = Table(
        [
            [Paragraph(name, metadata_cjk) for name in names],
            [Paragraph(affiliation, author_affiliation) for affiliation in affiliations],
        ],
        colWidths=[CONTENT_W / 3] * 3,
        hAlign="CENTER",
    )
    table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, 0), 0),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 2.5),
        ("TOPPADDING", (0, 1), (-1, 1), 0),
        ("BOTTOMPADDING", (0, 1), (-1, 1), 0),
    ]))
    return table


class AcademicDocTemplate(BaseDocTemplate):
    def __init__(self, filename):
        super().__init__(
            filename, pagesize=A4, leftMargin=LEFT, rightMargin=RIGHT, topMargin=TOP,
            bottomMargin=BOTTOM,
            title="Actuator-Lag Heterogeneity and Time-Headway Tuning in ACC Platoons",
            author="陸一銘; 楊宥廷; 吳昀宸",
            subject="Vehicle Dynamics and Control midterm research proposal",
            creator="LaTeX-style academic PDF generated with ReportLab",
        )
        frame = Frame(
            LEFT, BOTTOM, CONTENT_W, PAGE_H - TOP - BOTTOM,
            leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0
        )
        self.addPageTemplates([PageTemplate(id="academic", frames=[frame], onPage=self.draw_page)])

    @staticmethod
    def draw_page(canvas, doc):
        canvas.saveState()
        header_y = PAGE_H - 14.5 * mm
        canvas.setFont("TimesNR", 8.7)
        canvas.drawString(LEFT, header_y, "Vehicle Dynamics and Control")
        canvas.setStrokeColor(colors.Color(0.40, 0.40, 0.40))
        canvas.setLineWidth(0.35)
        canvas.line(LEFT, header_y - 2.1 * mm, PAGE_W - RIGHT, header_y - 2.1 * mm)
        canvas.setFillColor(colors.black)
        canvas.setFont("TimesNR", 8.7)
        canvas.drawCentredString(PAGE_W / 2, 12.8 * mm, str(doc.page))
        canvas.restoreState()


def strip_links(text):
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1", text)


def math_inline(expr):
    text = expr.strip()
    replacements = {
        r"\bar{\tau}": "τ̄", r"\bar a": "ā", r"\bar j": "j̄", r"\bar r": "r̄",
        r"\mathcal{T}": "T", r"\mathcal{I}": "I", r"\Delta": "Δ",
        r"\theta": "θ", r"\tau": "τ", r"\omega": "ω", r"\xi": "ξ",
        r"\ldots": "…", r"\rightarrow": "→", r"\geq": "≥", r"\leq": "≤",
        r"\in": "∈", r"\forall": "∀", r"\neq": "≠", r"\pm": "±",
        r"\mathrm{s}^{-2}": "s⁻²", r"\mathrm{s}^{-1}": "s⁻¹",
        r"\mathrm{m/s^3}": "m/s³", r"\mathrm{m/s^2}": "m/s²",
        r"\mathrm{m/s}": "m/s", r"\mathrm{s}": "s", r"\mathrm{m}": "m",
        r"\times": "×", r"\cdot": "·", r"\pi": "π", r"\cos": "cos",
        r"\operatorname{round}": "round", r"\vert": "|",
        r"\max": "max", r"\min": "min", r"\int": "∫", r"\sum": "∑", r"\prod": "∏",
        r"\dot a_i": "ȧᵢ", r"\dot{a}_i": "ȧᵢ", r"\delta": "δ",
        r"\left": "", r"\right": "",
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    text = re.sub(r"\\text\{([^}]*)\}", r"\1", text)
    text = re.sub(r"\\mathrm\{([^}]*)\}", r"\1", text)
    text = text.replace(r"\,", " ").replace(r"\ ", " ")
    subs = {
        "_0": "₀", "_1": "₁", "_2": "₂", "_3": "₃", "_4": "₄", "_5": "₅",
        "_6": "₆", "_7": "₇", "_8": "₈", "_9": "₉", "_i": "ᵢ", "_m": "ₘ",
        "_N": "ₙ", "_C": "c", "_p": "ₚ", "_v": "ᵥ", "_t": "ₜ", "_k": "ₖ",
        "_{i-1}": "ᵢ₋₁", "_{0\\rightarrow9}": "₀→₉",
        "_{i,t}": "ᵢ,ₜ", "_{p,N}": "ₚ,ₙ", "_{v,N}": "ᵥ,ₙ",
        "_{p,C}": "ₚ,c", "_{v,C}": "ᵥ,c",
    }
    for old, new in subs.items():
        text = text.replace(old, new)
    for n, sup in zip("123456789", "¹²³⁴⁵⁶⁷⁸⁹"):
        text = text.replace(f"^({n})", f"⁽{sup}⁾").replace(f"^{{({n})}}", f"⁽{sup}⁾")
    text = text.replace("^2", "²").replace("^3", "³").replace("^{-1}", "⁻¹").replace("^{-2}", "⁻²")
    text = text.replace("{", "").replace("}", "")
    return text


def math_inline_markup(expr):
    special = {
        r"e^{-sT_d}": "exp(-sT<sub>d</sub>)",
        r"T_N": "T<sub>N</sub>",
        r"T_C": "T<sub>C</sub>",
        r"\theta_N": "θ<sub>N</sub>",
        r"\theta_C": "θ<sub>C</sub>",
        r"h_N\neq h_C": "h<sub>N</sub> ≠ h<sub>C</sub>",
        r"h_C>h_N": "h<sub>C</sub> &gt; h<sub>N</sub>",
        r"\theta_N=(h_N,k_{p,N},k_{v,N})": "θ<sub>N</sub> = (h<sub>N</sub>, k<sub>p,N</sub>, k<sub>v,N</sub>)",
        r"\theta_C=(h_C,k_{p,C},k_{v,C})": "θ<sub>C</sub> = (h<sub>C</sub>, k<sub>p,C</sub>, k<sub>v,C</sub>)",
        r"J=w_1\max_{i,t}|e_i(t)|+w_2\max_{i,t}|a_i(t)|+w_3\max_{i,t}|j_i(t)|": "J = w<sub>1</sub> max<sub>i,t</sub>|e<sub>i</sub>(t)| + w<sub>2</sub> max<sub>i,t</sub>|a<sub>i</sub>(t)| + w<sub>3</sub> max<sub>i,t</sub>|j<sub>i</sub>(t)|",
        r"v_L(t)=25-3[\zeta-\sin(2\pi\zeta)/(2\pi)]": "v<sub>L</sub>(t) = 25 - 3[ζ - sin(2πζ)/(2π)]",
        r"\bar r=(1/9)\sum_{i=1}^{9}r_i": "r̄ = (1/9) Σ<sub>i=1</sub><super>9</super> r<sub>i</sub>",
        r"\max(0,\bar a_{i,2})": "max(0, ā<sub>i,2</sub>)",
        r"\max(0,-\bar j_{i,1})": "max(0, -j̄<sub>i,1</sub>)",
    }
    key = expr.strip()
    if key in special:
        return special[key]

    # Convert the limited inline-LaTeX vocabulary used by this proposal to
    # ReportLab markup.  Explicit sub/sup tags are more reliable than Unicode
    # modifier characters such as ᵢ or ¹ᐟ², which caused glyph loss in export.
    replacements = {
        r"\bar{\tau}": "τ̄", r"\bar a": "ā", r"\bar j": "j̄", r"\bar r": "r̄",
        r"\mathcal{T}": "T", r"\mathcal{I}": "I", r"\Delta": "Δ",
        r"\theta": "θ", r"\tau": "τ", r"\omega": "ω", r"\xi": "ξ",
        r"\zeta": "ζ", r"\delta": "δ", r"\pi": "π",
        r"\ldots": "…", r"\rightarrow": "→", r"\geq": "≥", r"\leq": "≤",
        r"\in": "∈", r"\forall": "∀", r"\neq": "≠", r"\pm": "±",
        r"\times": "×", r"\cdot": "·", r"\cos": "cos", r"\sin": "sin",
        r"\operatorname{round}": "round", r"\vert": "|",
        r"\max": "max", r"\min": "min", r"\int": "∫", r"\sum": "Σ", r"\prod": "Π",
    }
    text = key
    text = re.sub(r"\\dot\{([^{}]+)\}", lambda m: m.group(1) + "̇", text)
    text = re.sub(r"\\dot\s+([A-Za-z])", lambda m: m.group(1) + "̇", text)
    text = re.sub(r"\\text\{([^{}]*)\}", r"\1", text)
    text = re.sub(r"\\mathrm\{([^{}]*)\}", r"\1", text)
    for old, new in replacements.items():
        text = text.replace(old, new)
    text = text.replace(r"\,", " ").replace(r"\ ", " ")
    text = html.escape(text)
    text = re.sub(r"_\{([^{}]+)\}", r"<sub>\1</sub>", text)
    text = re.sub(r"_([A-Za-z0-9])", r"<sub>\1</sub>", text)
    text = re.sub(r"\^\{([^{}]+)\}", r"<super>\1</super>", text)
    text = re.sub(r"\^([A-Za-z0-9])", r"<super>\1</super>", text)
    text = text.replace("{", "").replace("}", "")
    return text


def format_inline(text):
    text = strip_links(text)
    tokens = []

    def hold(value):
        tokens.append(value)
        return f"@@TOKEN{len(tokens)-1}@@"

    text = re.sub(r"\$([^$]+)\$", lambda m: hold(f"<font name='Cambria'>{math_inline_markup(m.group(1))}</font>"), text)
    text = re.sub(r"\*\*([^*]+)\*\*", lambda m: hold(f"<b>{html.escape(m.group(1))}</b>"), text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", lambda m: hold(f"<i>{html.escape(m.group(1))}</i>"), text)
    text = html.escape(text)
    # Keep all group codes in a Latin academic font so H/O/A cannot be
    # substituted by CJK lookalikes or confused with the digit zero.
    text = re.sub(
        r"(?<![A-Za-z0-9])([HOA])(?![A-Za-z0-9])",
        r"<font name='TimesNRBold'>\1</font>",
        text,
    )
    # Restore outer formatting before inner tokens.  A bold span may contain
    # an inline-math placeholder, so forward restoration would leak the
    # nested marker (for example ``@@TOKEN0@@``) into the final PDF.
    for i in reversed(range(len(tokens))):
        text = text.replace(f"@@TOKEN{i}@@", tokens[i])
    return text


DISPLAY_EQUATIONS = [
    "ẋ<sub>i</sub> = v<sub>i</sub>,&nbsp;&nbsp;&nbsp; v̇<sub>i</sub> = a<sub>i</sub>,&nbsp;&nbsp;&nbsp; τ<sub>i</sub> ȧ<sub>i</sub> + a<sub>i</sub> = u<sub>i</sub>",
    "r<sub>i</sub> = x<sub>i-1</sub> - x<sub>i</sub> - L<sub>i-1</sub>,&nbsp;&nbsp;&nbsp; r<sub>i,des</sub> = d<sub>0</sub> + h v<sub>i</sub>",
    "e<sub>i</sub> = r<sub>i</sub> - d<sub>0</sub> - h v<sub>i</sub>,&nbsp;&nbsp;&nbsp; Δv<sub>i</sub> = v<sub>i-1</sub> - v<sub>i</sub>",
    "u<sub>i</sub> = k<sub>p</sub> e<sub>i</sub> + k<sub>v</sub> Δv<sub>i</sub>",
    "r<sub>i</sub><super>*</super> = d<sub>0</sub> + h v<sub>0</sub>,&nbsp;&nbsp;&nbsp; a<sub>i</sub><super>*</super> = u<sub>i</sub><super>*</super> = e<sub>i</sub><super>*</super> = 0",
    "G<sub>i</sub>(s) = V<sub>i</sub>(s) / V<sub>i-1</sub>(s) = (k<sub>v</sub>s + k<sub>p</sub>) / [τ<sub>i</sub>s<super>3</super> + s<super>2</super> + (k<sub>v</sub> + k<sub>p</sub>h)s + k<sub>p</sub>]",
    "k<sub>v</sub> + k<sub>p</sub>h &gt; τ<sub>i</sub>k<sub>p</sub>",
    "|G<sub>i</sub>(jω)| ≤ 1,&nbsp;&nbsp;&nbsp; ∀ω ≥ 0,&nbsp;&nbsp;&nbsp; i = 1, …, 9",
    "V<sub>i</sub>(s) / V<sub>0</sub>(s) = Π<sub>m=1</sub><super>i</super> G<sub>m</sub>(s)",
    "H<sub>0→9</sub>(s) = V<sub>9</sub>(s) / V<sub>0</sub>(s) = Π<sub>i=1</sub><super>9</super> G<sub>i</sub>(s)",
    "E<sub>i</sub>(s) / V<sub>i-1</sub>(s) = [1 - (1 + hs)G<sub>i</sub>(s)] / s",
    "τ̄ = (1/9) Σ<sub>m=1</sub><super>9</super> τ<super>(m)</super>",
    "<i>T</i> = {0.1000, 0.1625, 0.2250, 0.2875, 0.3500, 0.4125, 0.4750, 0.5375, 0.6000} s",
    "v<sub>i</sub>(0) = v<sub>0</sub>,&nbsp;&nbsp;&nbsp; a<sub>i</sub>(0) = 0,&nbsp;&nbsp;&nbsp; e<sub>i</sub>(0) = 0",
    "x<sub>0</sub>(0) = 0,&nbsp;&nbsp;&nbsp; x<sub>i</sub>(0) = x<sub>i-1</sub>(0) - L<sub>i-1</sub> - (d<sub>0</sub> + h v<sub>0</sub>)",
    "R<sub>i,peak</sub> = max |δv<sub>i</sub>| / max |δv<sub>i-1</sub>|,&nbsp;&nbsp;&nbsp; R<sub>i,2</sub> = (∫|δv<sub>i</sub>|<super>2</super>dt)<super>1/2</super> / (∫|δv<sub>i-1</sub>|<super>2</super>dt)<super>1/2</super>",
    "ā<sub>i,2</sub>(t) = [1/(2 s)] ∫<sub>t-2s</sub><super>t</super> a<sub>i</sub>(ξ)dξ = [v<sub>i</sub>(t) - v<sub>i</sub>(t - 2 s)]/(2 s)",
    "j̄<sub>i,1</sub>(t) = [1/(1 s)] ∫<sub>t-1s</sub><super>t</super> j<sub>i</sub>(ξ)dξ = [a<sub>i</sub>(t) - a<sub>i</sub>(t - 1 s)]/(1 s)",
    "ā<sub>i,2</sub>(t<sub>k</sub>) = [v<sub>i</sub>(t<sub>k</sub>) - v<sub>i</sub>(t<sub>k</sub> - N<sub>2</sub>Δt)] / (2.0 s)",
]


def extract_front_matter(lines):
    title = lines[0][2:].strip()
    subtitle = lines[2].strip().strip("*")
    abstract_start = lines.index("## 摘要") + 1
    keyword_index = next(i for i, line in enumerate(lines) if line.startswith("**關鍵詞：**"))
    abstract_lines = lines[abstract_start:keyword_index]
    paragraphs, current = [], []
    for line in abstract_lines:
        if not line.strip():
            if current:
                paragraphs.append(" ".join(current))
                current = []
        else:
            current.append(line.strip())
    if current:
        paragraphs.append(" ".join(current))
    keywords = lines[keyword_index].replace("**關鍵詞：**", "").strip()
    return title, subtitle, paragraphs, keywords, keyword_index + 1


ROMAN = {"I": "1", "II": "2", "III": "3", "IV": "4", "V": "5", "VI": "6", "VII": "7"}


def parse_body(lines, start_index):
    story = []
    i = start_index
    section_no = None
    table_count = 0
    equation_count = 0
    in_references = False

    def add_paragraph(text):
        if not text.strip():
            return
        if in_references:
            text = (text.replace("［", "[").replace("］", "]")
                    .replace("ISO 官方標準頁面", "ISO official standard page")
                    .replace("ISO TC 204 標準摘要", "ISO TC 204 standard summary")
                    .replace("；", "; ").replace("。", "."))
            text = re.sub(r"\[(\d+)\](?=\S)", r"[\1] ", text)
            story.append(P(format_inline(text), reference_style))
        else:
            story.append(P(format_inline(text)))

    while i < len(lines):
        line = lines[i].strip()
        if not line or line == "---":
            i += 1
            continue

        if line.startswith("## "):
            heading = line[3:].strip()
            if heading == "參考文獻":
                in_references = True
                story.append(Paragraph("參考文獻", h1))
            else:
                m = re.match(r"(I|II|III|IV|V|VI|VII)\s+(.*)", heading)
                if m:
                    section_no = ROMAN[m.group(1)]
                    in_references = False
                    if m.group(1) == "VI":
                        story.append(PageBreak())
                    story.append(H1(section_no, m.group(2)))
            i += 1
            continue

        if line.startswith("### "):
            heading = line[4:].strip()
            m = re.match(r"([A-F])\s+(.*)", heading)
            if m:
                subsection = ord(m.group(1)) - ord("A") + 1
                story.append(H2(f"{section_no}.{subsection}", m.group(2)))
            i += 1
            continue

        if line == "$$":
            i += 1
            raw = []
            while i < len(lines) and lines[i].strip() != "$$":
                raw.append(lines[i].strip())
                i += 1
            equation_count += 1
            display = DISPLAY_EQUATIONS[equation_count - 1] if equation_count <= len(DISPLAY_EQUATIONS) else html.escape(" ".join(raw))
            story.append(equation(display, equation_count))
            i += 1
            continue

        if line.startswith("|"):
            table_lines = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                table_lines.append(lines[i].strip())
                i += 1
            rows = []
            for idx, raw_row in enumerate(table_lines):
                cells = [c.strip() for c in raw_row.strip("|").split("|")]
                if idx == 1 and all(re.fullmatch(r"[-: ]+", c) for c in cells):
                    continue
                rows.append([format_inline(c) for c in cells])
            table_count += 1
            if table_count in (1, 2):
                # Reassert the group label after Markdown parsing so no font
                # fallback can drop H/O/A from the first column.
                group_rows = {
                    1: "<font name='TimesNRBold'>H</font> 同質組",
                    2: "<font name='TimesNRBold'>O</font> 前快後慢組",
                    3: "<font name='TimesNRBold'>A</font> 快慢穿插組",
                }
                for row_index, label in group_rows.items():
                    if row_index < len(rows):
                        rows[row_index][0] = label
            if table_count == 1:
                widths = [22 * mm, 86 * mm, 46 * mm]
                caption = "<b>Table 1:</b> 三種車隊配置與比較目的。"
                size = 7.9
            elif table_count == 2:
                widths = [50 * mm, 52 * mm, 52 * mm]
                caption = "<b>Table 2:</b> 三種車隊配置與兩類整定方案的實驗矩陣。"
                size = 8.4
            else:
                widths = [58 * mm, 46 * mm, 50 * mm]
                caption = "<b>Table 3:</b> 高速 ACC 操作數值的工程參考線。"
                size = 8.4
            story.append(booktabs(rows, widths, caption, size))
            if table_count == 2:
                story.append(workflow_figure())
            continue

        if re.match(r"^\d+\.\s", line):
            items = []
            while i < len(lines) and re.match(r"^\d+\.\s", lines[i].strip()):
                text = re.sub(r"^\d+\.\s*", "", lines[i].strip())
                i += 1
                continuation = []
                while i < len(lines):
                    nxt = lines[i].strip()
                    if not nxt or re.match(r"^\d+\.\s", nxt) or nxt.startswith("#") or nxt.startswith("|") or nxt == "$$" or nxt.startswith("-"):
                        break
                    continuation.append(nxt)
                    i += 1
                if continuation:
                    text += " " + " ".join(continuation)
                items.append(format_inline(text))
            story.append(numbered(items))
            continue

        if line.startswith("- "):
            items = []
            while i < len(lines) and lines[i].strip().startswith("- "):
                items.append(format_inline(lines[i].strip()[2:]))
                i += 1
            story.append(bullets(items))
            continue

        paragraph = [line]
        i += 1
        while i < len(lines):
            nxt = lines[i].strip()
            if not nxt:
                break
            if nxt.startswith("#") or nxt.startswith("|") or nxt == "$$" or nxt.startswith("- ") or re.match(r"^\d+\.\s", nxt):
                break
            paragraph.append(nxt)
            i += 1
        add_paragraph(" ".join(paragraph))
    return story, equation_count, table_count


lines = SOURCE.read_text(encoding="utf-8-sig").splitlines()
title, subtitle, abstract_paragraphs, keywords, body_start = extract_front_matter(lines)

story = [
    Spacer(1, 6.5 * mm),
    Paragraph(title, title_zh),
    Spacer(1, 2.5 * mm),
    Paragraph(subtitle, subtitle_en),
    Spacer(1, 3.5 * mm),
    Paragraph("期中研究計畫書", doc_type),
    Spacer(1, 5.5 * mm),
    author_block(),
    Spacer(1, 3.5 * mm),
    Paragraph("11 November 2026", metadata),
    Spacer(1, 4.5 * mm),
    Paragraph("摘要", abstract_head),
]
for paragraph in abstract_paragraphs:
    story.append(P(format_inline(paragraph), abstract_body))
story += [
    Spacer(1, 0.7 * mm),
    P(f"<b>關鍵詞：</b>{format_inline(keywords)}", body_noindent),
    Spacer(1, 3.0 * mm),
    Paragraph("研究設計與比較架構", h1),
    P("新版研究將車隊異質性、排列方式與參數整定分開控制，並以理論可檢查的末車排列不變性作為模擬交叉驗證。", body_noindent),
    booktabs(
        [
            ["研究層面", "主要比較", "控制問題"],
            ["車隊配置", "<font name='TimesNRBold'>H</font> 同質、<font name='TimesNRBold'>O</font> 前快後慢、<font name='TimesNRBold'>A</font> 快慢穿插", "異質性與排列如何改變中間車輛和局部間距？"],
            ["整定方法", "標稱整定 <font name='Cambria'>T<sub>N</sub></font>、覆蓋整定 <font name='Cambria'>T<sub>C</sub></font>", "共同參數在指定時間常數範圍中的收益與代價為何？"],
            ["驗證指標", "逐車／頭尾增益、間距、加速度與 jerk", "末車速度是否符合線性模型的排列不變性？"],
        ],
        [28 * mm, 58 * mm, 68 * mm],
        font_size=8.1,
    ),
    Spacer(1, 2.2 * mm),
    P("<b>研究邊界。</b>本文為期中研究計畫書；時間常數、車長、初始速度與 ISO 數值均為模型條件或工程參考，尚未形成模擬結論，也不構成實車標定、完整標準符合性判定或道路安全保證。", note_style),
    PageBreak(),
]

body_story, eq_count, table_count = parse_body(lines, body_start)
story.extend(body_story)

doc = AcademicDocTemplate(str(OUTPUT))
doc.build(story)
print(f"{OUTPUT}\npages content: equations={eq_count}, tables={table_count}")
