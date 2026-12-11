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
    Frame,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)
from reportlab.graphics.shapes import Drawing, Line, Polygon, Rect, String


ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "F1TENTH_Research_Journal_Yiming_Lu_2026-11-13.pdf"
FONT_DIR = Path(r"C:\Windows\Fonts")

pdfmetrics.registerFont(TTFont("TimesNR", str(FONT_DIR / "times.ttf")))
pdfmetrics.registerFont(TTFont("TimesNRBold", str(FONT_DIR / "timesbd.ttf")))
pdfmetrics.registerFont(TTFont("TimesNRItalic", str(FONT_DIR / "timesi.ttf")))
pdfmetrics.registerFont(TTFont("Cambria", str(FONT_DIR / "cambria.ttc"), subfontIndex=0))
pdfmetrics.registerFontFamily(
    "TimesNR",
    normal="TimesNR",
    bold="TimesNRBold",
    italic="TimesNRItalic",
    boldItalic="TimesNRBold",
)

PAGE_W, PAGE_H = A4
LEFT = 25 * mm
RIGHT = 25 * mm
TOP = 25 * mm
BOTTOM = 24 * mm
CONTENT_W = PAGE_W - LEFT - RIGHT

styles = getSampleStyleSheet()
body = ParagraphStyle(
    "Body",
    parent=styles["BodyText"],
    fontName="TimesNR",
    fontSize=10.25,
    leading=15.1,
    alignment=TA_JUSTIFY,
    firstLineIndent=12.8,
    spaceAfter=4.2,
    textColor=colors.black,
    allowWidows=0,
    allowOrphans=0,
)
body_noindent = ParagraphStyle("BodyNoIndent", parent=body, firstLineIndent=0)
body_center = ParagraphStyle("BodyCenter", parent=body_noindent, alignment=TA_CENTER)
title = ParagraphStyle(
    "Title", parent=body_center, fontName="TimesNRBold",
    fontSize=20.5, leading=24, spaceAfter=2
)
subtitle = ParagraphStyle(
    "Subtitle", parent=body_center, fontName="TimesNRBold",
    fontSize=16.2, leading=20.2, spaceAfter=0
)
metadata = ParagraphStyle(
    "Metadata", parent=body_center, fontSize=10.7, leading=14.2, spaceAfter=0
)
abstract_head = ParagraphStyle(
    "AbstractHead", parent=body_center, fontName="TimesNRBold",
    fontSize=10.7, leading=14, spaceAfter=4
)
abstract_body = ParagraphStyle(
    "AbstractBody", parent=body, fontSize=9.75, leading=14.1,
    firstLineIndent=0, spaceAfter=3
)
h1 = ParagraphStyle(
    "H1", parent=body_noindent, fontName="TimesNRBold",
    fontSize=14.8, leading=18.2, spaceBefore=10.5, spaceAfter=5.5,
    keepWithNext=1
)
h2 = ParagraphStyle(
    "H2", parent=body_noindent, fontName="TimesNRBold",
    fontSize=11.7, leading=15, spaceBefore=7.5, spaceAfter=3.5,
    keepWithNext=1
)
caption = ParagraphStyle(
    "Caption", parent=body_center, fontSize=8.7, leading=11.2,
    spaceBefore=3.5, spaceAfter=5.5
)
table_cell = ParagraphStyle(
    "TableCell", parent=body_noindent, fontSize=8.7, leading=11.2,
    alignment=TA_LEFT, spaceAfter=0
)
table_head = ParagraphStyle(
    "TableHead", parent=table_cell, fontName="TimesNRBold"
)
small_note = ParagraphStyle(
    "SmallNote", parent=body_noindent, fontSize=8.9, leading=12,
    leftIndent=6, rightIndent=6, borderWidth=0.45, borderColor=colors.black,
    borderPadding=6, spaceBefore=4, spaceAfter=5
)


def P(text, style=body):
    return Paragraph(text, style)


def H1(number, text):
    return Paragraph(f"{number}&nbsp;&nbsp;{text}", h1)


def H2(number, text):
    return Paragraph(f"{number}&nbsp;&nbsp;{text}", h2)


def booktabs(rows, widths, caption_text, font_size=8.7):
    local_cell = ParagraphStyle(
        "LocalCell", parent=table_cell, fontSize=font_size, leading=font_size * 1.3
    )
    local_head = ParagraphStyle(
        "LocalHead", parent=local_cell, fontName="TimesNRBold"
    )
    formatted = []
    for row_index, row in enumerate(rows):
        style = local_head if row_index == 0 else local_cell
        formatted.append([Paragraph(str(cell), style) for cell in row])
    table = Table(formatted, colWidths=widths, hAlign="CENTER", repeatRows=1)
    table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LINEABOVE", (0, 0), (-1, 0), 1.0, colors.black),
        ("LINEBELOW", (0, 0), (-1, 0), 0.5, colors.black),
        ("LINEBELOW", (0, -1), (-1, -1), 1.0, colors.black),
    ]))
    return [
        Paragraph(f"<b>Table {booktabs.count}:</b> {caption_text}", caption),
        table,
        Spacer(1, 4),
    ]


booktabs.count = 0


def add_table(story, rows, widths, caption_text, font_size=8.7):
    booktabs.count += 1
    story.extend(booktabs(rows, widths, caption_text, font_size))


def workflow_figure():
    width = CONTENT_W
    height = 42 * mm
    d = Drawing(width, height)
    box_w = 31 * mm
    box_h = 14 * mm
    gap = 9 * mm
    start_x = 2 * mm
    y = 14 * mm
    labels = [
        ("Mapping", "session"),
        ("Saved map", "and state"),
        ("Centerline", "generation"),
        ("Localization", "and validation"),
    ]
    for idx, (line1, line2) in enumerate(labels):
        x = start_x + idx * (box_w + gap)
        d.add(Rect(x, y, box_w, box_h, fillColor=None, strokeColor=colors.black, strokeWidth=0.7))
        d.add(String(x + box_w / 2, y + 8.2 * mm, line1, textAnchor="middle", fontName="TimesNR", fontSize=8.7))
        d.add(String(x + box_w / 2, y + 4.3 * mm, line2, textAnchor="middle", fontName="TimesNR", fontSize=8.7))
        if idx < len(labels) - 1:
            x1 = x + box_w
            x2 = x + box_w + gap - 1.5 * mm
            mid_y = y + box_h / 2
            d.add(Line(x1 + 1.5 * mm, mid_y, x2, mid_y, strokeColor=colors.black, strokeWidth=0.7))
            d.add(Polygon(
                [x2, mid_y, x2 - 2.2 * mm, mid_y + 1.2 * mm, x2 - 2.2 * mm, mid_y - 1.2 * mm],
                fillColor=colors.black,
                strokeColor=colors.black,
            ))
    return d


class JournalTemplate(BaseDocTemplate):
    def __init__(self, filename):
        super().__init__(
            filename,
            pagesize=A4,
            leftMargin=LEFT,
            rightMargin=RIGHT,
            topMargin=TOP,
            bottomMargin=BOTTOM,
            title="Centerline-Localization Synchronization and Shared-State Planning",
            author="Yiming Lu",
            subject="F1TENTH weekly research journal, 13 November 2026",
            creator="LaTeX-style academic PDF generated with ReportLab",
        )
        frame = Frame(
            LEFT, BOTTOM, CONTENT_W, PAGE_H - TOP - BOTTOM,
            leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0,
        )
        self.addPageTemplates([
            PageTemplate(id="academic", frames=[frame], onPage=self.draw_page)
        ])

    @staticmethod
    def draw_page(canvas, doc):
        canvas.saveState()
        canvas.setStrokeColor(colors.black)
        canvas.setLineWidth(0.45)
        canvas.line(LEFT, PAGE_H - 18 * mm, PAGE_W - RIGHT, PAGE_H - 18 * mm)
        canvas.setFont("TimesNR", 9.4)
        canvas.drawString(LEFT, PAGE_H - 14.7 * mm, "F1TENTH Autonomous Vehicle")
        canvas.drawRightString(PAGE_W - RIGHT, PAGE_H - 14.7 * mm, "Yiming Lu")
        canvas.setFont("TimesNR", 9.3)
        canvas.drawCentredString(PAGE_W / 2, 13 * mm, str(doc.page))
        canvas.restoreState()


story = [
    Spacer(1, 7 * mm),
    Paragraph("Weekly Research Journal", title),
    Spacer(1, 2.2 * mm),
    Paragraph("Centerline-Localization Synchronization<br/>and Shared-State Planning", subtitle),
    Spacer(1, 11 * mm),
    Paragraph("Yiming Lu", metadata),
    Spacer(1, 2.5 * mm),
    Paragraph("F1TENTH Autonomous Vehicle Project", metadata),
    Spacer(1, 5.5 * mm),
    Paragraph("13 November 2026", metadata),
    Spacer(1, 8.5 * mm),
    Paragraph("Abstract", abstract_head),
    P(
        "This week resolved the synchronization problem between the generated centerline and the "
        "localized vehicle pose. The sensor and localization chain was checked after the correction "
        "and was confirmed to operate normally. A revised map-saving workflow was also established "
        "so that the saved map, centerline, and subsequent vehicle localization are derived from the "
        "same mapping state and therefore share one coordinate frame. In parallel, initial system-"
        "level planning began for two vehicles to exchange localization and speed information. No "
        "source-code changes were made during the reporting period; the completed work consists of "
        "system verification, map-data workflow definition, and communication-interface planning. "
        "Multi-vehicle data exchange and synchronized two-vehicle testing remain future work.",
        abstract_body,
    ),
    H1("1", "Weekly contribution"),
    P(
        "The work concentrated on restoring coordinate consistency and defining a reproducible "
        "procedure for future experiments. The distinction between completed validation and "
        "forward-looking design is summarized below."
    ),
]

add_table(
    story,
    [
        ["Contribution", "Result", "Scope"],
        ["Coordinate synchronization", "Centerline and localized vehicle pose were brought into the same map frame.", "Completed"],
        ["Sensor and localization check", "Required sensor inputs and localization output operated normally.", "Completed"],
        ["Map persistence workflow", "One procedure now ties the saved map, centerline, and localization state together.", "Completed"],
        ["Two-vehicle state sharing", "Required localization and speed information was identified at system level.", "Planning only"],
        ["Source-code modification", "No repository code was changed during this reporting period.", "Not applicable"],
    ],
    [41 * mm, 83 * mm, 30 * mm],
    "Evidence and scope of the 13 November results.",
    8.25,
)

story += [
    PageBreak(),
    H1("2", "Centerline and localization synchronization"),
    H2("2.1", "Problem carried over from the previous test"),
    P(
        "The previous investigation showed that a centerline can be geometrically valid while still "
        "being incompatible with the live vehicle pose. The centerline and localization output were "
        "produced from different mapping states, so their data were expressed under nominally "
        "identical <font name='Courier'>map</font> frame names but different coordinate origins. In "
        "that condition, waypoint selection does not represent the vehicle's actual position on the "
        "saved track."
    ),
    P(
        "This week addressed the mismatch at the data-source level. Rather than compensating for the "
        "error inside the controller, the map used for centerline generation and the map used for "
        "localization were made consistent. The correction preserves the geometric meaning of the "
        "centerline and avoids introducing an unverified manual translation or rotation."
    ),
    H2("2.2", "Verification principle"),
    P(
        "The corrected workflow was judged by coordinate consistency rather than by filename equality. "
        "A valid test requires the localized pose to lie in the same mapped region as the centerline "
        "and the centerline to retain its intended position relative to track boundaries. This "
        "establishes a more reliable prerequisite for later path-tracking tests."
    ),
]

add_table(
    story,
    [
        ["Check", "Required condition", "Outcome"],
        ["Map provenance", "Centerline and localization originate from one mapping state.", "Confirmed"],
        ["Coordinate frame", "Both products use the same map origin and orientation.", "Confirmed"],
        ["Geometric overlay", "Vehicle pose and centerline occupy the same mapped track region.", "Confirmed"],
        ["Controller actuation", "No new closed-loop vehicle test was claimed this week.", "Not evaluated"],
    ],
    [43 * mm, 80 * mm, 31 * mm],
    "Coordinate-consistency checks used this week.",
    8.35,
)

story += [
    H1("3", "Sensor and localization verification"),
    P(
        "After the map-frame correction, the sensor inputs required by the localization system were "
        "checked and the localization function was confirmed to operate normally. The objective was "
        "not to repeat the full quantitative characterization from earlier weeks, but to ensure that "
        "the corrected map workflow did not break the upstream sensing or pose-estimation chain."
    ),
    Spacer(1, 2),
    P(
        "<font name='Cambria'>sensor inputs  ->  localization estimate  ->  vehicle pose in the "
        "saved map  ->  centerline-relative interpretation</font>",
        body_center,
    ),
    P(
        "All four stages were available for the present single-vehicle check. Numerical accuracy "
        "relative to an external ground-truth system was not evaluated and is therefore not claimed."
    ),
    PageBreak(),
    H1("4", "Unified map-saving workflow"),
    P(
        "The new workflow treats the mapping state as a shared experimental artifact. The saved map "
        "cannot be replaced independently after the centerline has been generated, and a centerline "
        "from a different mapping session is not admitted without an explicit coordinate "
        "transformation and validation."
    ),
    workflow_figure(),
    P("<b>Figure 1:</b> Same-map workflow established for centerline generation and vehicle localization.", caption),
]

add_table(
    story,
    [
        ["Step", "Operation", "Purpose"],
        ["1", "Complete one mapping session.", "Establish the coordinate origin and track geometry."],
        ["2", "Save the mapping state and map products together.", "Preserve a traceable map version."],
        ["3", "Generate the centerline from that saved map.", "Tie waypoints to the same geometry."],
        ["4", "Localize the vehicle against the matching saved state.", "Recover pose in the centerline coordinate frame."],
        ["5", "Inspect the centerline-pose overlay before control.", "Reject mismatched data before actuation."],
    ],
    [14 * mm, 65 * mm, 75 * mm],
    "Persistence procedure for future track experiments.",
    8.2,
)

story += [
    H1("5", "Planning two-vehicle state sharing"),
    P(
        "Initial planning began for a future configuration in which two vehicles share localization "
        "and speed information. This activity has not yet produced an implemented communication node "
        "or a two-vehicle experiment. The present result is a definition of the information that must "
        "remain consistent across vehicles."
    ),
]

add_table(
    story,
    [
        ["Field", "Purpose", "Design concern"],
        ["Vehicle identifier", "Distinguish local and remote state records.", "Unique naming"],
        ["Map identifier and frame", "Confirm that both poses refer to the same saved map.", "Version consistency"],
        ["Position and heading", "Describe each vehicle in the common coordinate frame.", "Frame convention"],
        ["Longitudinal speed", "Support relative-motion and spacing analysis.", "Unit and sign convention"],
        ["Timestamp and validity", "Reject stale or incomplete remote information.", "Time synchronization"],
    ],
    [40 * mm, 79 * mm, 35 * mm],
    "Proposed shared-state record for a two-vehicle experiment.",
    8.2,
)

story += [
    P(
        "The local estimator should remain the authoritative source for each vehicle's own pose. "
        "Shared information is intended to describe the other vehicle and support later cooperative "
        "analysis; it should not silently replace the local estimate. The transport mechanism, update "
        "rate, clock synchronization method, and behavior under packet loss remain to be selected "
        "and tested."
    ),
    PageBreak(),
    H1("6", "Completed work and open work"),
]

add_table(
    story,
    [
        ["Status", "Item"],
        ["<b>Completed</b>", "Corrected the centerline-localization synchronization problem."],
        ["<b>Completed</b>", "Confirmed that the sensor and localization functions operate normally."],
        ["<b>Completed</b>", "Established a map-saving procedure that keeps the map, centerline, and vehicle pose in one coordinate system."],
        ["<b>Completed</b>", "Defined the initial data requirements for sharing localization and speed between two vehicles."],
        ["<b>Recorded</b>", "No source-code changes were made during this reporting period."],
        ["<b>Pending</b>", "Implement the inter-vehicle communication interface."],
        ["<b>Pending</b>", "Select and verify map-version, vehicle-identifier, and timestamp conventions."],
        ["<b>Pending</b>", "Measure communication delay, update stability, and packet-loss behavior."],
        ["<b>Pending</b>", "Conduct a synchronized two-vehicle localization and speed-sharing test."],
    ],
    [29 * mm, 125 * mm],
    "Project status at the end of the reporting week.",
    8.55,
)

story += [
    H1("7", "Discussion and next steps"),
    P(
        "The principal result of this week is procedural reliability. Centerline data and localization "
        "data are now treated as products of one map version rather than as interchangeable files "
        "that merely use the same frame name. This removes a known source of geometric error before "
        "future controller evaluation."
    ),
    P(
        "The next stage should preserve the validated single-vehicle pipeline while adding "
        "communication in small, independently testable steps. First, define a minimal shared-state "
        "message containing the vehicle identifier, map identifier, timestamp, pose, heading, speed, "
        "and validity state. Second, verify that both vehicles localize against the same saved map. "
        "Third, record the transmitted and received values without using them for control. Only after "
        "timing, coordinate consistency, and data freshness have been measured should the shared state "
        "be introduced into a cooperative controller or spacing experiment."
    ),
]

add_table(
    story,
    [
        ["Step", "Measurement or action", "Decision enabled"],
        ["1", "Freeze one saved map and assign a map identifier.", "Establish a common coordinate reference."],
        ["2", "Define the shared-state message and units.", "Prevent interface ambiguity."],
        ["3", "Verify each vehicle independently on the common map.", "Preserve the validated localization baseline."],
        ["4", "Log one-way state exchange without control coupling.", "Measure timing and data freshness."],
        ["5", "Compare the two vehicle records in one timeline.", "Decide whether cooperative testing is ready."],
    ],
    [14 * mm, 77 * mm, 63 * mm],
    "Recommended sequence for the next experiment.",
    8.2,
)

doc = JournalTemplate(str(OUTPUT))
doc.build(story)
print(OUTPUT)

