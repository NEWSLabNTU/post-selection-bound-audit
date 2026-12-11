from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate,
    Flowable,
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
OUTPUT = ROOT / "ACC_Midterm_Proposal_Yiming_Lu.pdf"

FONT_DIR = Path(r"C:\Windows\Fonts")
pdfmetrics.registerFont(TTFont("PMing", str(FONT_DIR / "simsun.ttc"), subfontIndex=0))
pdfmetrics.registerFont(TTFont("JhengHeiBold", str(FONT_DIR / "msjhbd.ttc"), subfontIndex=0))
pdfmetrics.registerFont(TTFont("TimesNR", str(FONT_DIR / "times.ttf")))
pdfmetrics.registerFont(TTFont("TimesNRBold", str(FONT_DIR / "timesbd.ttf")))
pdfmetrics.registerFont(TTFont("TimesNRItalic", str(FONT_DIR / "timesi.ttf")))
pdfmetrics.registerFont(TTFont("CambriaMath", str(FONT_DIR / "cambria.ttc"), subfontIndex=1))
pdfmetrics.registerFontFamily(
    "PMing", normal="PMing", bold="JhengHeiBold", italic="PMing", boldItalic="JhengHeiBold"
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
    fontName="PMing",
    fontSize=10.15,
    leading=15.1,
    alignment=TA_JUSTIFY,
    wordWrap="CJK",
    textColor=colors.black,
    firstLineIndent=2.0 * 10.15,
    spaceAfter=4.0,
    allowWidows=0,
    allowOrphans=0,
)
body_noindent = ParagraphStyle("BodyNoIndent", parent=body, firstLineIndent=0)
body_center = ParagraphStyle("BodyCenter", parent=body_noindent, alignment=TA_CENTER)
abstract_body = ParagraphStyle(
    "AbstractBody", parent=body, fontSize=9.85, leading=14.3, firstLineIndent=0, spaceAfter=3
)
h1 = ParagraphStyle(
    "H1",
    parent=body_noindent,
    fontName="JhengHeiBold",
    fontSize=14.0,
    leading=18,
    spaceBefore=8,
    spaceAfter=5,
    keepWithNext=1,
)
h2 = ParagraphStyle(
    "H2",
    parent=body_noindent,
    fontName="JhengHeiBold",
    fontSize=11.7,
    leading=15.5,
    spaceBefore=7,
    spaceAfter=3.5,
    keepWithNext=1,
)
title_zh = ParagraphStyle(
    "TitleZH", parent=body_center, fontName="JhengHeiBold", fontSize=18.5, leading=24, spaceAfter=2
)
subtitle_zh = ParagraphStyle(
    "SubtitleZH", parent=body_center, fontName="JhengHeiBold", fontSize=15.2, leading=20, spaceAfter=4
)
subtitle_en = ParagraphStyle(
    "SubtitleEN", parent=body_center, fontName="TimesNRItalic", fontSize=12.0, leading=15.5, spaceAfter=0
)
metadata = ParagraphStyle(
    "Metadata", parent=body_center, fontName="TimesNR", fontSize=10.7, leading=15, spaceAfter=0
)
metadata_cjk = ParagraphStyle(
    "MetadataCJK", parent=body_center, fontName="PMing", fontSize=10.7, leading=15, spaceAfter=0
)
abstract_head = ParagraphStyle(
    "AbstractHead", parent=body_center, fontName="JhengHeiBold", fontSize=10.8, leading=14, spaceAfter=5
)
caption_style = ParagraphStyle(
    "Caption", parent=body_center, fontName="PMing", fontSize=8.6, leading=11.5, spaceBefore=4, spaceAfter=5
)
table_cell = ParagraphStyle(
    "TableCell", parent=body_noindent, fontSize=8.8, leading=12.0, alignment=TA_LEFT, spaceAfter=0
)
table_cell_center = ParagraphStyle(
    "TableCellCenter", parent=table_cell, alignment=TA_CENTER
)
table_head = ParagraphStyle(
    "TableHead", parent=table_cell, fontName="JhengHeiBold", alignment=TA_LEFT
)
table_head_center = ParagraphStyle(
    "TableHeadCenter", parent=table_head, alignment=TA_CENTER
)
equation_style = ParagraphStyle(
    "Equation", parent=body_center, fontName="CambriaMath", fontSize=11.2, leading=15, spaceAfter=0
)
eq_no_style = ParagraphStyle(
    "EqNo", parent=body_noindent, fontName="TimesNR", fontSize=9.3, leading=15, alignment=TA_CENTER
)
reference_style = ParagraphStyle(
    "Reference", parent=body_noindent, fontName="TimesNR", fontSize=9.2, leading=12.6, leftIndent=7 * mm,
    firstLineIndent=-7 * mm, spaceAfter=4, alignment=TA_LEFT
)
note_style = ParagraphStyle(
    "Note", parent=body_noindent, fontSize=9.0, leading=12.5, leftIndent=4 * mm, rightIndent=4 * mm,
    borderWidth=0.45, borderColor=colors.Color(0.45, 0.45, 0.45), borderPadding=6, spaceBefore=4, spaceAfter=3
)


def P(text, style=body):
    return Paragraph(text, style)


def H1(number, text):
    return Paragraph(f"{number}&nbsp;&nbsp;{text}", h1)


def H2(number, text):
    return Paragraph(f"{number}&nbsp;&nbsp;{text}", h2)


def Eq(text, number):
    table = Table(
        [[Paragraph(text, equation_style), Paragraph(f"({number})", eq_no_style)]],
        colWidths=[CONTENT_W - 18 * mm, 18 * mm],
        hAlign="LEFT",
    )
    table.setStyle(
        TableStyle(
            [
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("LEFTPADDING", (0, 0), (-1, -1), 0),
                ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                ("TOPPADDING", (0, 0), (-1, -1), 3),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
            ]
        )
    )
    return table


def numbered(items):
    return ListFlowable(
        [ListItem(P(item, body_noindent), leftIndent=0) for item in items],
        bulletType="1",
        start="1",
        leftIndent=17,
        bulletFontName="TimesNR",
        bulletFontSize=9.8,
        bulletOffsetY=1,
        spaceBefore=2,
        spaceAfter=3,
    )


def bullets(items):
    return ListFlowable(
        [ListItem(P(item, body_noindent), leftIndent=0) for item in items],
        bulletType="bullet",
        bulletChar="•",
        leftIndent=17,
        bulletFontName="TimesNR",
        bulletFontSize=9.8,
        bulletOffsetY=1,
        spaceBefore=2,
        spaceAfter=3,
    )


def booktabs(data, widths, caption=None, repeat_rows=1, center_header=False):
    converted = []
    for r, row in enumerate(data):
        converted.append(
            [
                Paragraph(str(value), (table_head_center if center_header else table_head) if r == 0 else table_cell)
                for value in row
            ]
        )
    t = Table(converted, colWidths=widths, repeatRows=repeat_rows, hAlign="CENTER")
    t.setStyle(
        TableStyle(
            [
                ("LINEABOVE", (0, 0), (-1, 0), 0.8, colors.black),
                ("LINEBELOW", (0, 0), (-1, 0), 0.4, colors.Color(0.35, 0.35, 0.35)),
                ("LINEBELOW", (0, -1), (-1, -1), 0.8, colors.black),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 5),
                ("RIGHTPADDING", (0, 0), (-1, -1), 5),
                ("TOPPADDING", (0, 0), (-1, -1), 3.6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 3.6),
            ]
        )
    )
    if caption:
        return KeepTogether([Paragraph(caption, caption_style), t, Spacer(1, 3)])
    return t


def workflow_figure():
    d = Drawing(CONTENT_W, 93)
    x0, y, w, h, gap = 6, 35, 91, 34, 16
    labels = [
        ("模型與假設", "τ, h, kₚ, kᵥ"),
        ("閉迴路極點", "局部穩定性"),
        ("頻域增益", "|G(jω)|"),
        ("多車時域模擬", "誤差與平順性"),
    ]
    for i, (a, b) in enumerate(labels):
        x = x0 + i * (w + gap)
        d.add(Rect(x, y, w, h, strokeColor=colors.black, fillColor=None, strokeWidth=0.7, rx=2, ry=2))
        d.add(String(x + w / 2, y + 20, a, textAnchor="middle", fontName="JhengHeiBold", fontSize=8.8))
        d.add(String(x + w / 2, y + 8, b, textAnchor="middle", fontName="CambriaMath", fontSize=8.5))
        if i < 3:
            x1 = x + w + 2
            x2 = x + w + gap - 3
            d.add(Line(x1, y + h / 2, x2, y + h / 2, strokeWidth=0.7))
            d.add(Polygon([x2, y + h / 2, x2 - 5, y + h / 2 + 2.5, x2 - 5, y + h / 2 - 2.5], fillColor=colors.black))
    d.add(Line(x0 + 4 * (w + gap) - gap - 8, 19, x0 + 5, 19, strokeWidth=0.55))
    d.add(Polygon([x0 + 5, 19, x0 + 10, 21.5, x0 + 10, 16.5], fillColor=colors.black))
    d.add(String(CONTENT_W / 2, 5, "統一指標比較與參數取捨", textAnchor="middle", fontName="PMing", fontSize=8.3))
    return KeepTogether(
        [d, Paragraph("<b>Figure 1:</b> 從模型假設到多車比較的分析流程。", caption_style)]
    )


class AcademicDocTemplate(BaseDocTemplate):
    def __init__(self, filename):
        super().__init__(
            filename,
            pagesize=A4,
            leftMargin=LEFT,
            rightMargin=RIGHT,
            topMargin=TOP,
            bottomMargin=BOTTOM,
            title="ACC Midterm Proposal: Time-Headway Tuning under Actuator-Lag Uncertainty",
            author="Yiming Lu",
            subject="Vehicle Dynamics and Control midterm proposal",
            creator="LaTeX-style academic PDF generated with ReportLab",
        )
        frame = Frame(
            LEFT,
            BOTTOM,
            CONTENT_W,
            PAGE_H - TOP - BOTTOM,
            leftPadding=0,
            rightPadding=0,
            topPadding=0,
            bottomPadding=0,
        )
        self.addPageTemplates([PageTemplate(id="academic", frames=[frame], onPage=self.draw_page)])

    @staticmethod
    def draw_page(canvas, doc):
        canvas.saveState()
        header_y = PAGE_H - 14.5 * mm
        canvas.setFont("TimesNR", 8.7)
        canvas.drawString(LEFT, header_y, "Vehicle Dynamics and Control")
        canvas.drawRightString(PAGE_W - RIGHT, header_y, "Yiming Lu")
        canvas.setStrokeColor(colors.Color(0.40, 0.40, 0.40))
        canvas.setLineWidth(0.35)
        canvas.line(LEFT, header_y - 2.1 * mm, PAGE_W - RIGHT, header_y - 2.1 * mm)
        canvas.setFillColor(colors.black)
        canvas.setFont("TimesNR", 8.7)
        canvas.drawCentredString(PAGE_W / 2, 12.8 * mm, str(doc.page))
        canvas.restoreState()


story = []

story += [
    Spacer(1, 7 * mm),
    Paragraph("考慮執行器響應差異的自適應巡航控制", title_zh),
    Paragraph("車頭時距、車隊穩定性與控制平順性的權衡", subtitle_zh),
    Spacer(1, 2 * mm),
    Paragraph("Time-Headway Tuning for Adaptive Cruise Control", subtitle_en),
    Paragraph("under Actuator-Lag Uncertainty", subtitle_en),
    Spacer(1, 7 * mm),
    Paragraph("陸一銘", metadata_cjk),
    Spacer(1, 1.5 * mm),
    Paragraph("Department of Mechanical Engineering, National Taiwan University", metadata),
    Spacer(1, 4.5 * mm),
    Paragraph("10 November 2026", metadata),
    Spacer(1, 5.5 * mm),
    Paragraph("摘要", abstract_head),
    P(
        "自適應巡航控制（Adaptive Cruise Control, ACC）透過調節車輛縱向加速度維持期望車距。"
        "然而，車輛動力系統與制動系統的響應並非瞬時完成，不同車輛及運行狀態下的響應速度亦可能存在差異。"
        "按照單一標稱模型設計的控制器，可能在車輛響應變慢時出現跟蹤性能下降，甚至使速度擾動沿車隊放大。",
        abstract_body,
    ),
    P(
        "本專題擬採用固定車頭時距策略，建立包含一階執行器滯後的縱向跟馳模型，比較標稱參數整定與考慮響應差異的整定方案。"
        "研究將結合閉迴路穩定性分析、頻域擾動傳播分析及多車時域模擬，考察車頭時距、執行器時間常數與控制增益之間的關係，"
        "並評估穩定性改善所需付出的間距與舒適性代價。預期形成一套範圍明確、可重現的 ACC 參數比較流程。",
        abstract_body,
    ),
    Spacer(1, 1 * mm),
    P("<b>關鍵詞：</b>自適應巡航控制；車輛縱向動力學；執行器滯後；車頭時距；串列穩定性。", body_noindent),
    Spacer(1, 3.5 * mm),
    Paragraph("研究設計與可重現性", h1),
    P("本研究將模型假設、參數搜尋範圍與最終比較工況分開記錄，避免在看到測試表現後重新選擇有利條件。核心比較如下。"),
    booktabs(
        [
            ["研究層面", "主要比較", "控制問題"],
            ["車輛響應", "標稱時間常數與 τ = 0.1–0.6 s", "原控制器對響應變慢的敏感程度為何？"],
            ["參數整定", "標稱整定與範圍整定", "穩定性改善是否需要更大的車頭時距？"],
            ["車隊表現", "頻域增益與九車跟隨時域模擬", "擾動是否沿車隊放大，代價是否反映於間距與平順性？"],
        ],
        [27 * mm, 56 * mm, 71 * mm],
    ),
    Spacer(1, 3 * mm),
    P("<b>研究邊界。</b>本文件為期中研究提案。所有數值均為擬定的模擬條件，尚未形成實驗結論，也不代表特定實車的辨識結果。", note_style),
    PageBreak(),
]

story += [
    H1("1", "研究背景與問題定義"),
    H2("1.1", "背景與動機"),
    P(
        "ACC 通常根據本車與前車之間的距離和相對速度產生期望加速度。固定車頭時距策略使期望車距隨車速增加，"
        "有利於在不同速度下協調車輛跟馳行為。然而，單輛車能夠穩定跟蹤前車，並不表示整個車隊中的擾動不會放大。"
        "如果領航車的一次減速導致後方車輛產生更大的速度波動，就可能增加頻繁加減速和車距縮小的風險。"
    ),
    P(
        "現有研究已討論 ACC 的串列穩定性、執行器動態及參數設計問題 [1]–[3]。因此，本專題不以提出全新的 ACC 演算法為目標，"
        "而是圍繞一個可檢驗的工程問題展開：在保持控制結構簡單的前提下，考慮執行器響應差異進行整定，能否改善車隊對速度擾動的傳播表現？"
        "若能改善，需要付出多少車頭時距與控制平順性的代價？"
    ),
    P("本題與車輛縱向動力學、加速度控制、固定車頭時距 ACC 和串列穩定性直接相關，可透過模型推導、頻域分析與數值模擬完成。"),
    H2("1.2", "研究問題與目標"),
    P("本專題擬回答三項問題：", body_noindent),
    numbered(
        [
            "當執行器響應時間偏離標稱值時，原有 ACC 參數的閉迴路穩定性與擾動傳播特性如何變化？",
            "增大車頭時距能否減輕響應變慢造成的擾動放大？它與控制增益之間存在怎樣的配合關係？",
            "與僅針對標稱車輛整定的方案相比，考慮一定響應範圍的整定方案，在車距誤差、加速度與加加速度方面有何收益與代價？",
        ]
    ),
    P("研究目標是建立可解釋的參數影響關係，並在統一條件下比較兩類整定方案。若考慮響應差異的方案未表現出優勢，也將保留並報告該結果。"),
    H1("2", "系統模型與控制結構"),
    H2("2.1", "縱向跟馳模型"),
    P(
        "考慮由一輛領航車與若干輛跟隨車組成的單車道車隊。車輛不換道，每輛跟隨車僅使用自身狀態和直接前車資訊。"
        "對第 <i>i</i> 輛跟隨車，分別以 <i>x</i>ᵢ、<i>v</i>ᵢ、<i>a</i>ᵢ 與 <i>u</i>ᵢ 表示縱向位置、速度、實際加速度與期望加速度。車輛動態採用"
    ),
    Eq("ẋᵢ = vᵢ", 1),
    Eq("v̇ᵢ = aᵢ", 2),
    Eq("τᵢ ȧᵢ + aᵢ = uᵢ", 3),
    P(
        "其中，τᵢ &gt; 0 為執行器時間常數；τᵢ 越大，表示實際加速度跟隨指令越慢。式 (3) 描述等效的一階響應滯後，"
        "不將其與純通訊延遲或控制取樣週期混為一談。"
    ),
    P("本研究首先考察同質車隊，即一次模擬內所有跟隨車採用相同的 τ，再透過改變 τ 模擬不同車輛響應條件。異質車隊不納入本次最小研究範圍。"),
]

story += [
    H2("2.2", "固定車頭時距與控制律"),
    P("第 <i>i</i> 輛跟隨車的淨車距和期望淨車距分別定義為"),
    Eq("rᵢ = xᵢ₋₁ − xᵢ − Lᵢ₋₁", 4),
    Eq("rᵢ,des = d₀ + h vᵢ", 5),
    P("其中，Lᵢ₋₁ 為前車長度，d₀ 為靜止間距，h 為車頭時距。定義車距誤差 eᵢ 與相對速度 Δvᵢ："),
    Eq("eᵢ = rᵢ − rᵢ,des", 6),
    Eq("Δvᵢ = vᵢ₋₁ − vᵢ", 7),
    P("採用車距誤差與相對速度回授產生期望加速度："),
    Eq("uᵢ = kₚ eᵢ + kᵥ Δvᵢ,    kₚ &gt; 0,  kᵥ &gt; 0", 8),
    P("這一控制結構與公開 ACC 設計文獻 [1] 相對應，便於分析、比較與重現。"),
    H2("2.3", "擾動傳播模型"),
    P("在同質車輛、平衡點附近線性化，且沒有額外純延遲和執行器飽和的條件下，相鄰車輛速度擾動的傳遞函數為"),
    Eq("G(s) = (kᵥs + kₚ) / [τs³ + s² + (kᵥ + kₚh)s + kₚ]", 9),
    P(
        "研究將先檢查閉迴路極點是否位於左半平面，再分析不同頻率下的擾動增益。對此線性模型，"
        "採用 |G(jω)| ≤ 1 作為相鄰車輛速度擾動不放大的判據。"
    ),
    P(
        "局部閉迴路穩定與串列穩定將分別報告。有限頻率網格與有限車輛數的模擬只能支持所考察範圍內的判斷；"
        "若未獲得連續參數範圍的解析保證，不將結果表述為對所有工況成立的嚴格證明。"
    ),
    workflow_figure(),
    H1("3", "參數整定與比較方法"),
    H2("3.1", "兩類整定方案"),
    P("兩類方案使用相同控制結構和候選參數範圍：", body_noindent),
    bullets(
        [
            "<b>標稱整定：</b>只依據標稱執行器時間常數 τ₀ 選擇 h、kₚ 與 kᵥ。",
            "<b>考慮響應差異的整定：</b>對預先給定的 τ 區間考察同一組參數，優先選擇在所考察範圍內均滿足穩定性要求的方案。",
        ]
    ),
    booktabs(
        [
            ["項目", "標稱整定", "考慮響應差異的整定"],
            ["設計模型", "τ = τ₀", "τ ∈ [0.1, 0.6] s"],
            ["控制結構", "式 (8)", "與標稱方案相同"],
            ["首要篩選", "標稱極點與標稱頻域增益", "全部考察 τ 的極點與頻域增益"],
            ["次要排序", "較小 h、較低跟蹤誤差與控制作用", "較小 h、較低最壞情況誤差與控制作用"],
            ["最終測試", "統一未見工況", "與標稱方案完全相同的未見工況"],
        ],
        [31 * mm, 56 * mm, 67 * mm],
        "<b>Table 1:</b> 兩類整定方案的比較原則。",
    ),
]

story += [
    H2("3.2", "候選篩選與決策順序"),
    P("整定時先剔除閉迴路不穩定，或在所考察頻率中出現擾動放大的候選；在剩餘候選中優先選擇較小的 h，再比較車距跟蹤誤差與控制平順性。這一順序將在結果比較前固定："),
    numbered(
        [
            "建立共同的 (h, kₚ, kᵥ) 候選網格；",
            "對設計所包含的每一個 τ 計算閉迴路極點；",
            "在固定頻率網格上計算 max |G(jω)|；",
            "對通過篩選的候選執行整定工況；",
            "依序比較 h、最壞情況車距誤差與加速度／加加速度；",
            "以未參與整定的工況完成最終比較。",
        ]
    ),
    P("若不存在滿足條件的候選，將如實報告，不在看到最終測試結果後臨時縮小響應範圍。"),
    H1("4", "模擬實驗設計"),
    P("研究擬採用 Python 或 MATLAB 建立包含一輛領航車與九輛跟隨車的模擬模型。所有方案使用相同車輛數量、初始速度、初始平衡間距及領航車軌跡。"),
    H2("4.1", "參數條件"),
    P(
        "擬以 τ₀ = 0.3 s 作為標稱條件，在 τ = 0.1–0.6 s 範圍內研究響應變化，並考察 h = 0.6–2.4 s 的車頭時距。"
        "這些數值是本專題擬定的模擬條件，不代表特定實車的參數辨識結果。"
    ),
    booktabs(
        [
            ["項目", "擬定值／範圍", "用途與說明"],
            ["車隊規模", "1 輛領航車 + 9 輛跟隨車", "檢查有限車隊中的擾動傳播"],
            ["標稱時間常數 τ₀", "0.3 s", "標稱整定的設計點"],
            ["時間常數 τ", "0.1–0.6 s", "模擬執行器響應差異"],
            ["車頭時距 h", "0.6–2.4 s", "研究穩定性與交通效率取捨"],
            ["增益 kₚ, kᵥ", "統一候選範圍", "兩類整定使用相同搜尋集合"],
            ["頻率網格", "結果比較前固定", "頻域篩選與正弦工況相互核對"],
        ],
        [38 * mm, 43 * mm, 73 * mm],
        "<b>Table 2:</b> 初始模擬條件與固定方式。",
    ),
    P("最終參數範圍、頻率網格與整定工況將在結果比較前記錄固定，避免根據測試表現反覆選擇有利條件。"),
    H2("4.2", "測試工況"),
    numbered(
        [
            "<b>小幅正弦速度擾動。</b>使用多個頻率，觀察速度波動是否沿車隊放大，並與頻域分析對應。",
            "<b>平滑減速與再加速。</b>領航車完成減速、保持和恢復過程，比較跟車誤差、間距變化及恢復過程。",
            "<b>響應失配。</b>保持控制參數不變，改變實際 τ，比較兩種整定方案的表現。",
        ]
    ),
    P("整定工況與最終比較工況將採用不同的擾動頻率或幅值，並加入未直接用於整定的中間 τ 值，以檢查結果是否僅適用於少數設計點。"),
]

story += [
    H2("4.3", "評價指標"),
    booktabs(
        [
            ["指標", "解釋"],
            ["速度擾動峰值與 L₂ 放大比", "衡量擾動是否沿相鄰車輛或整個車隊放大"],
            ["車距誤差均方根值", "衡量固定車頭時距目標的跟蹤表現"],
            ["最小淨車距", "僅衡量所設工況下的間距表現，不等同一般道路安全保證"],
            ["加速度峰值與均方根值", "衡量控制作用與縱向動態幅度"],
            ["加加速度峰值與均方根值", "比較控制平順性，不替代完整人體舒適性評估"],
            ["車頭時距及對應期望間距", "顯示穩定性改善所付出的交通間距代價"],
        ],
        [56 * mm, 98 * mm],
        "<b>Table 3:</b> 性能指標及其解釋邊界。",
    ),
    H1("5", "預期成果、研究範圍與實施安排"),
    H2("5.1", "預期成果"),
    P("本專題預計形成：", body_noindent),
    numbered(
        [
            "含執行器滯後的 ACC 跟馳模型及相鄰車輛擾動傳遞函數；",
            "車頭時距、執行器時間常數與穩定性的參數關係圖；",
            "兩類整定方案在統一工況下的結果表；",
            "車隊速度、車距誤差、加速度與加加速度曲線；",
            "可重複運行的模擬程式與參數說明。",
        ]
    ),
    P(
        "研究希望說明車輛響應變化如何影響 ACC 車隊表現，並展示穩定性、間距與控制平順性之間的取捨。"
        "以上均為預期成果，尚未形成實驗結論。若考慮響應差異的方案在所設範圍內沒有優勢，也將如實報告。"
    ),
    H2("5.2", "研究範圍與限制"),
    P(
        "為控制工作量，本專題不包含通訊網路、複雜輪胎模型、換道、實車試驗或全工況安全證明。"
        "研究結果的適用範圍限於所採用的模型、參數條件與擾動工況。"
    ),
    booktabs(
        [
            ["本次納入", "本次暫不納入"],
            ["一階等效執行器滯後", "純通訊延遲與網路丟包"],
            ["同質車隊與時間常數掃描", "異質車隊與車輛辨識誤差"],
            ["線性頻域分析與有限車隊模擬", "換道、複雜輪胎模型與強非線性工況"],
            ["間距與平順性相對比較", "實車驗證及一般道路安全保證"],
        ],
        [77 * mm, 77 * mm],
        "<b>Table 4:</b> 納入與暫不納入的研究內容。",
    ),
    H2("5.3", "實施安排"),
    numbered(
        [
            "整理課程模型與相關文獻，確定符號、假設與參數範圍；",
            "推導傳遞函數，完成單車與多車模擬模型；",
            "完成兩類參數整定與統一測試；",
            "彙整圖表、討論適用範圍，完成期末報告與口頭展示。",
        ]
    ),
    Paragraph("參考文獻", h1),
    P(
        '[1]&nbsp;&nbsp;K. Lee and C. Lee, “String Stability Analysis and Design Guidelines for PD Controllers in Adaptive Cruise Control Systems,” '
        '<i>Sensors</i>, vol. 25, no. 11, Art. no. 3518, 2025. doi: 10.3390/s25113518.',
        reference_style,
    ),
    P(
        '[2]&nbsp;&nbsp;L. Xiao and F. Gao, “Practical String Stability of Platoon of Adaptive Cruise Control Vehicles,” '
        '<i>IEEE Transactions on Intelligent Transportation Systems</i>, vol. 12, no. 4, pp. 1184–1194, 2011. doi: 10.1109/TITS.2011.2143407.',
        reference_style,
    ),
    P(
        '[3]&nbsp;&nbsp;G. Gunter et al., “Are Commercially Implemented Adaptive Cruise Control Systems String Stable?” '
        '<i>IEEE Transactions on Intelligent Transportation Systems</i>, vol. 22, no. 11, pp. 6992–7003, 2021. doi: 10.1109/TITS.2020.3000682.',
        reference_style,
    ),
    Paragraph("附錄 A&nbsp;&nbsp;主要符號與復現記錄", h1),
    booktabs(
        [
            ["符號", "定義", "單位"],
            ["xᵢ, vᵢ, aᵢ", "第 i 輛車的位置、速度與實際加速度", "m, m/s, m/s²"],
            ["uᵢ", "期望加速度指令", "m/s²"],
            ["τᵢ", "一階執行器時間常數", "s"],
            ["rᵢ, eᵢ", "淨車距與車距誤差", "m"],
            ["d₀, h", "靜止間距與車頭時距", "m, s"],
            ["kₚ, kᵥ", "車距誤差與相對速度回授增益", "依式 (8)"],
        ],
        [35 * mm, 88 * mm, 31 * mm],
        "<b>Table A1:</b> 主要符號、定義與單位。",
    ),
    P(
        "為確保最終比較可重現，結果報告將一併保存參數搜尋範圍、頻率網格、領航車軌跡、積分步長、初始條件、程式版本與完整輸出表。"
        "圖表只從固定的輸出資料生成，不以手動挑選的單次曲線替代統一比較。"
    ),
]


doc = AcademicDocTemplate(str(OUTPUT))
doc.build(story)
print(OUTPUT)
