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
    Image,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "weekly_personal_research_journal_yiming_lu_nov27.pdf"
FIGURE = ROOT / "figures" / "first_static_scan_overlay.png"
FONT_DIR = Path(r"C:\Windows\Fonts")

pdfmetrics.registerFont(TTFont("TimesNR", str(FONT_DIR / "times.ttf")))
pdfmetrics.registerFont(TTFont("TimesNRBold", str(FONT_DIR / "timesbd.ttf")))
pdfmetrics.registerFont(TTFont("TimesNRItalic", str(FONT_DIR / "timesi.ttf")))
pdfmetrics.registerFont(TTFont("CourierNew", str(FONT_DIR / "cour.ttf")))
pdfmetrics.registerFont(TTFont("Cambria", str(FONT_DIR / "cambria.ttc"), subfontIndex=0))
pdfmetrics.registerFontFamily(
    "TimesNR", normal="TimesNR", bold="TimesNRBold",
    italic="TimesNRItalic", boldItalic="TimesNRBold",
)

PAGE_W, PAGE_H = A4
LEFT = 25 * mm
RIGHT = 25 * mm
TOP = 25 * mm
BOTTOM = 24 * mm
CONTENT_W = PAGE_W - LEFT - RIGHT

styles = getSampleStyleSheet()
body = ParagraphStyle(
    "Body", parent=styles["BodyText"], fontName="TimesNR",
    fontSize=10.15, leading=14.9, alignment=TA_JUSTIFY,
    firstLineIndent=12.8, spaceAfter=4.1, allowWidows=0, allowOrphans=0,
)
body_noindent = ParagraphStyle("BodyNoIndent", parent=body, firstLineIndent=0)
body_center = ParagraphStyle("BodyCenter", parent=body_noindent, alignment=TA_CENTER)
title = ParagraphStyle(
    "Title", parent=body_center, fontName="TimesNRBold",
    fontSize=20.5, leading=24, spaceAfter=2,
)
subtitle = ParagraphStyle(
    "Subtitle", parent=body_center, fontName="TimesNRBold",
    fontSize=16.0, leading=20.0, spaceAfter=0,
)
metadata = ParagraphStyle(
    "Metadata", parent=body_center, fontSize=10.7, leading=14.2, spaceAfter=0,
)
abstract_head = ParagraphStyle(
    "AbstractHead", parent=body_center, fontName="TimesNRBold",
    fontSize=10.7, leading=14, spaceAfter=4,
)
abstract_body = ParagraphStyle(
    "AbstractBody", parent=body, fontSize=9.65, leading=13.8,
    firstLineIndent=0, spaceAfter=3,
)
h1 = ParagraphStyle(
    "H1", parent=body_noindent, fontName="TimesNRBold",
    fontSize=14.7, leading=18.0, spaceBefore=9.5, spaceAfter=5.2,
    keepWithNext=1,
)
h2 = ParagraphStyle(
    "H2", parent=body_noindent, fontName="TimesNRBold",
    fontSize=11.6, leading=15.0, spaceBefore=7.0, spaceAfter=3.3,
    keepWithNext=1,
)
caption = ParagraphStyle(
    "Caption", parent=body_center, fontSize=8.55, leading=10.9,
    spaceBefore=3.0, spaceAfter=4.7,
)
table_cell = ParagraphStyle(
    "TableCell", parent=body_noindent, fontSize=8.35, leading=10.8,
    alignment=TA_LEFT, spaceAfter=0,
)
code_style = ParagraphStyle(
    "Code", parent=body_noindent, fontName="CourierNew",
    fontSize=7.9, leading=10.2, spaceAfter=0,
)


def P(text, style=body):
    return Paragraph(text, style)


def H1(number, text):
    return Paragraph(f"{number}&nbsp;&nbsp;{text}", h1)


def H2(number, text):
    return Paragraph(f"{number}&nbsp;&nbsp;{text}", h2)


def add_table(story, rows, widths, caption_text, font_size=8.35):
    add_table.count += 1
    local_cell = ParagraphStyle(
        f"Cell{add_table.count}", parent=table_cell,
        fontSize=font_size, leading=font_size * 1.31,
    )
    local_head = ParagraphStyle(
        f"Head{add_table.count}", parent=local_cell, fontName="TimesNRBold"
    )
    formatted = []
    for row_idx, row in enumerate(rows):
        style = local_head if row_idx == 0 else local_cell
        formatted.append([Paragraph(str(cell), style) for cell in row])
    table = Table(formatted, colWidths=widths, repeatRows=1, hAlign="CENTER")
    table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3.7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.7),
        ("LINEABOVE", (0, 0), (-1, 0), 1.0, colors.black),
        ("LINEBELOW", (0, 0), (-1, 0), 0.45, colors.black),
        ("LINEBELOW", (0, -1), (-1, -1), 1.0, colors.black),
    ]))
    story.extend([
        Paragraph(f"<b>Table {add_table.count}:</b> {caption_text}", caption),
        table,
        Spacer(1, 3.5),
    ])


add_table.count = 0


def code_block(lines):
    paragraph = Paragraph("<br/>".join(lines), code_style)
    table = Table([[paragraph]], colWidths=[CONTENT_W - 8 * mm], hAlign="CENTER")
    table.setStyle(TableStyle([
        ("BOX", (0, 0), (-1, -1), 0.55, colors.black),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    return table


class JournalTemplate(BaseDocTemplate):
    def __init__(self, filename):
        super().__init__(
            filename, pagesize=A4, leftMargin=LEFT, rightMargin=RIGHT,
            topMargin=TOP, bottomMargin=BOTTOM,
            title="Master-Map Relocalization and Field Validation",
            author="Yiming Lu",
            subject="F1TENTH weekly research journal, 27 November 2026",
            creator="LaTeX-style academic PDF generated with ReportLab",
        )
        frame = Frame(
            LEFT, BOTTOM, CONTENT_W, PAGE_H - TOP - BOTTOM,
            leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0,
        )
        self.addPageTemplates([PageTemplate(id="academic", frames=[frame], onPage=self.draw_page)])

    @staticmethod
    def draw_page(canvas, doc):
        canvas.saveState()
        canvas.setLineWidth(0.45)
        canvas.line(LEFT, PAGE_H - 18*mm, PAGE_W - RIGHT, PAGE_H - 18*mm)
        canvas.setFont("TimesNR", 9.4)
        canvas.drawString(LEFT, PAGE_H - 14.7*mm, "F1TENTH Autonomous Vehicle")
        canvas.drawRightString(PAGE_W - RIGHT, PAGE_H - 14.7*mm, "Yiming Lu")
        canvas.setFont("TimesNR", 9.3)
        canvas.drawCentredString(PAGE_W/2, 13*mm, str(doc.page))
        canvas.restoreState()


story = [
    Spacer(1, 7*mm),
    Paragraph("Weekly Research Journal", title),
    Spacer(1, 2.2*mm),
    Paragraph("Master-Map Relocalization<br/>and Field Validation", subtitle),
    Spacer(1, 11*mm),
    Paragraph("Yiming Lu", metadata),
    Spacer(1, 2.5*mm),
    Paragraph("F1TENTH Autonomous Vehicle Project", metadata),
    Spacer(1, 5.5*mm),
    Paragraph("27 November 2026", metadata),
    Spacer(1, 8.2*mm),
    Paragraph("Abstract", abstract_head),
    P(
        "This week validated frozen-map loading and offline initialization for Cartographer-based "
        "relocalization, then examined whether the previously saved map remained suitable for the "
        "current field layout. The saved state loaded as frozen trajectory 0 with 1,011 historical "
        "nodes, no active trajectory, and a 239 x 240 occupancy grid at 0.05 m/cell. Six synthetic "
        "conditions were repeated twice. After expressing ground truth in the correct map frame, "
        "the original three cases ended with planar errors of 8.2, 7.5, and 15.0 mm. These synthetic "
        "results do not establish physical localization accuracy. At the field, a 14.26 s static "
        "LiDAR record contained 143 scans; 42.49% of persistent endpoints lay in regions unknown to "
        "the older map, and two candidate poses remained 2.85 m apart. Sensor streams and initial "
        "submap creation were observed, but the experiment was interrupted by remote-input access "
        "failure. A versioned master-map strategy was therefore adopted for each field session. A "
        "complete new map, independent pose reference, real-data relocalization, and two-vehicle "
        "validation remain pending.",
        abstract_body,
    ),
    H1("1", "Weekly contribution"),
]

add_table(
    story,
    [
        ["Contribution", "Evidence", "Scope"],
        ["Frozen-map loading", "Trajectory 0 frozen; 1,011 historical nodes; no active trajectory.", "Completed"],
        ["Offline initialization", "Reference pose, quaternion, and IMU extrinsic included; four unit tests passed.", "Completed"],
        ["Synthetic localization", "Six conditions repeated twice; final-window statistics archived.", "Completed in simulation"],
        ["Static field record", "14.26 s, 143 scans, and two static TF messages.", "Completed"],
        ["Field relocalization", "Old map ambiguous and no independent pose reference available.", "Not validated"],
        ["New field map", "Mapping initialized, but full coverage and final save not completed.", "Pending"],
        ["Two-vehicle deployment", "Shared-map strategy revised; no two-car test completed.", "Planning"],
    ],
    [39*mm, 84*mm, 31*mm],
    "Evidence and scope of the 27 November results.",
    7.95,
)

story += [
    PageBreak(),
    H1("2", "Frozen-map initialization"),
    P(
        "The mapping and localization configurations were separated. Loading the saved state with "
        "<font name='CourierNew'>load_frozen_state = true</font> and disabling automatic creation "
        "of a default trajectory left the historical trajectory available as a fixed reference. "
        "The test returned trajectory 0 in <font name='CourierNew'>FROZEN</font> state, with no "
        "<font name='CourierNew'>ACTIVE</font> trajectory."
    ),
]

add_table(
    story,
    [
        ["Item", "Observed value", "Interpretation"],
        ["Frozen trajectory", "trajectory 0", "Historical reference loaded"],
        ["Historical nodes", "1,011", "Prior mapping data available"],
        ["Active trajectory", "none", "No new origin created automatically"],
        ["Occupancy grid", "239 x 240 cells", "Saved map available"],
        ["Resolution", "0.05 m/cell", "Expected map scale"],
    ],
    [52*mm, 54*mm, 48*mm],
    "Read-only frozen-map verification.",
    8.25,
)

story += [
    code_block([
        "$ ros2 node list",
        "$ ros2 topic echo /map --field info --once",
        "load_frozen_state = true",
        "start_trajectory_with_default_topics = false",
    ]),
    H1("3", "Reference pose and offline transform"),
    P(
        "The historical first node was not exactly at the occupancy-map origin: x = 0.079296 m and "
        "y = 0.086504 m. Its full quaternion and the IMU mounting offset were included in the "
        "rigid-transform calculation rather than assuming that the first node coincided with the "
        "origin. Four unit tests verified the conversion across multiple headings and a rotated "
        "sensor extrinsic."
    ),
]

add_table(
    story,
    [
        ["Check", "Method", "Result"],
        ["Reference translation", "Used historical first-node x and y.", "Included"],
        ["Reference orientation", "Used full quaternion.", "Included"],
        ["Sensor mounting", "Applied IMU extrinsic transform.", "Included"],
        ["Heading variation", "Tested multiple headings.", "Passed"],
        ["Rotated extrinsic", "Tested a rotated sensor mount.", "Passed"],
    ],
    [45*mm, 75*mm, 34*mm],
    "Initialization checks and validated scope.",
    8.25,
)

story += [
    PageBreak(),
    H1("4", "Synthetic localization experiment"),
    P(
        "Six test conditions were repeated twice in an isolated ROS environment. The first valid "
        "transform and the final five-second observation window were evaluated separately using a "
        "ground-truth frame consistent with the estimated map pose."
    ),
]

add_table(
    story,
    [
        ["Condition", "Initial XY / yaw", "Final XY / |yaw|", "XY P95"],
        ["Correct seed", "0 mm / 0 deg", "11.5 mm / 0.895 deg", "12.0 mm"],
        ["Old-world seed", "100 mm / 0 deg", "11.5 mm / 0.895 deg", "12.0 mm"],
        ["Offset seed", "500 mm / 10 deg", "11.44 mm / 0.889 deg", "12.1 mm"],
        ["IMU gravity perturbation", "0.87 mm / 0 deg", "16.2 mm / 0.901 deg", "17.5 mm"],
        ["Nonzero reference", "approximately 0 mm / 0 deg", "6.87 mm / 0.368 deg", "6.87 mm"],
        ["Optimization and cross-trajectory constraints disabled", "0 mm / 0 deg", "8.84 mm / 0.063 deg", "8.29 mm"],
    ],
    [44*mm, 32*mm, 47*mm, 31*mm],
    "Repeated synthetic localization results.",
    7.55,
)

story += [
    P(
        "Values are rounded from the repeated reports. P95 refers to the final five-second window. "
        "The table describes synthetic consistency, not physical localization accuracy.",
        body_noindent,
    ),
    H2("4.1", "Coordinate-frame discrepancy"),
    P(
        "The initial comparison showed approximately 0.11 m of position error. The primary cause "
        "was the 0.10 m difference between the synthetic world origin and the map origin at the "
        "initial IMU. Re-expressing ground truth in the map frame reduced the original three final "
        "errors to 8.2, 7.5, and 15.0 mm. The mapping trajectory had a mean planar residual of "
        "4.39 mm."
    ),
    H2("4.2", "Additional findings and reproducibility"),
    P(
        "A nonzero planar reference pose was verified end to end. A 0.12 m height change was traced "
        "to the two-dimensional pose-graph update of "
        "<font name='CourierNew'>map -> odom</font>, not to a reversed mounting offset. Height, "
        "roll, and pitch remain outside the validated planar claim."
    ),
    P(
        "All 12 reports, 25,354 TF records, synthetic inputs, and test documentation were archived. "
        "Four initialization tests and six sensor-diagnostic tests passed. Workspace-wide checks "
        "also reported four skipped tests and eleven lint failures; therefore the full workspace "
        "is not clean."
    ),
    PageBreak(),
    H1("5", "Field experiment"),
    H2("5.1", "Static measurement and old-map comparison"),
    P(
        "At the field on 26 November, the track layout differed from the previous session. A static "
        "LiDAR recording was collected to evaluate whether the older map remained suitable."
    ),
]

add_table(
    story,
    [
        ["Measurement", "Observed result"],
        ["Static recording", "14.26 s; 143 scans; two static TF messages"],
        ["LiDAR frequency", "9.961 Hz; no estimated missing samples"],
        ["Distance stability", "median standard deviation 3.53 mm"],
        ["Old-map unknown region", "232 of 546 persistent endpoints (42.49%)"],
        ["Matching ambiguity", "two candidates 2.85 m apart; cost difference 7.36 mm"],
    ],
    [53*mm, 101*mm],
    "Static field measurement and map-comparison evidence.",
    8.15,
)

figure = Image(str(FIGURE))
figure.drawHeight = 90 * mm
figure.drawWidth = 90 * mm
figure.hAlign = "CENTER"
story += [
    figure,
    P(
        "<b>Figure 1:</b> Actual first-point scan overlay on the previous map. Colored markers "
        "reproduce the original measurement categories: green points are near old walls, purple "
        "points indicate rays crossing old occupied regions, and the blue triangle is a fitted "
        "LiDAR origin rather than independent ground truth.",
        caption,
    ),
    P(
        "Some boundaries overlap, but the continuous mismatch and multiple candidate poses prevent "
        "a reliable accuracy claim. No independent pose reference or synchronized IMU record was "
        "available for this measurement."
    ),
    PageBreak(),
    H1("6", "Field readiness and remaining limitations"),
    H2("6.1", "Sensor and mapping status"),
    P(
        "The Hokuyo and IMU streams were eventually observed at approximately 9.96 Hz and 49.998 Hz. "
        "IMU intervals were 19-22 ms, with a standard deviation of 0.21 ms over 305 messages. "
        "Cartographer created the first submap (0, 0), confirming initialization of mapping, but "
        "full-field coverage was not demonstrated."
    ),
]

add_table(
    story,
    [
        ["Item", "Evidence", "Scope"],
        ["Hokuyo stream", "approximately 9.96 Hz", "Available"],
        ["IMU stream", "approximately 49.998 Hz", "Available"],
        ["IMU timing", "19-22 ms; standard deviation 0.21 ms; n = 305", "Stable sample interval"],
        ["Cartographer", "submap (0, 0) created", "Initialization only"],
        ["Full field map", "complete coverage not demonstrated", "Pending"],
    ],
    [48*mm, 69*mm, 37*mm],
    "Field readiness status.",
    8.15,
)

story += [
    P(
        "The installed VESC driver was verified to contain SI conversions for acceleration and "
        "angular velocity. Historical May data had acceleration magnitude near 1.024, suggesting "
        "older non-SI data; the present live acceleration magnitude has not yet been independently "
        "verified."
    ),
    H2("6.2", "Remote-input interruption"),
    P(
        "The field experiment was interrupted because the remote-control application detected zero "
        "joysticks. The MSI GC30 was visible to Ubuntu, but SDL received "
        "<font name='CourierNew'>EACCES</font> when accessing the event device from the SSH session. "
        "This isolates the interruption to input-device access rather than Cartographer. "
        "Authorization and physical operation remain the responsibility of the laboratory "
        "supervisor. No successful resolution or completed new map is reported."
    ),
    H1("7", "Revised shared-map strategy"),
    P(
        "The project will use a versioned master map for each field session rather than assuming "
        "that one map remains valid after weekly changes to the track layout. Both vehicles must "
        "share the same map identity and coordinate origin within a session. This prevents geometry "
        "changes from being misclassified as localization error."
    ),
]

add_table(
    story,
    [
        ["Status", "Item"],
        ["<b>Completed</b>", "Frozen-map loading and offline initialization."],
        ["<b>Completed</b>", "Twelve synthetic reports and the first static LiDAR field record."],
        ["<b>Completed</b>", "Versioned shared-map strategy for each field session."],
        ["<b>Pending</b>", "Complete a new field map for the current track geometry."],
        ["<b>Pending</b>", "Obtain an independent position and heading reference."],
        ["<b>Pending</b>", "Validate localization with synchronized real sensor data."],
        ["<b>Pending</b>", "Demonstrate shared-frame consistency with two vehicles."],
    ],
    [31*mm, 123*mm],
    "Research status at the end of the reporting week.",
    8.25,
)

story += [
    PageBreak(),
    H1("8", "Next experiment and acceptance criteria"),
    P(
        "The next experiment should obtain a complete, independently checked map for the current "
        "field setup, then evaluate saved static sensor records against independently measured "
        "positions and headings in an isolated environment."
    ),
]

add_table(
    story,
    [
        ["Step", "Requirement", "Decision enabled"],
        ["1", "Create and inspect a complete map for the current field layout.", "Establish valid geometry"],
        ["2", "Record synchronized LiDAR, IMU, TF, and independent pose reference.", "Provide comparable data"],
        ["3", "Use at least three independent trials.", "Check repeatability"],
        ["4", "Evaluate the final five-second window separately.", "Match synthetic protocol"],
        ["5", "Report planar position and yaw P95.", "Quantify real-data accuracy"],
        ["6", "Compare against proposed limits of 0.10 m and 5 deg.", "Determine readiness"],
    ],
    [14*mm, 100*mm, 40*mm],
    "Proposed real-data validation protocol.",
    8.15,
)

story += [
    P(
        "The proposed P95 limits have not yet been demonstrated on real data. Longer-term work "
        "includes reviewing shared-frame state consistency and distinguishing local motion estimates "
        "from global pose corrections. The present week establishes a reproducible offline "
        "foundation, not a completed two-car deployment."
    ),
    H1("9", "Summary"),
    P(
        "Frozen-state loading, reference-frame conversion, and repeated synthetic localization were "
        "validated. The first static field measurement showed that the older map no longer provides "
        "a unique, trustworthy reference for the changed track layout. Sensor streams and mapping "
        "initialization were observed, but remote-input access prevented completion of a new field "
        "map. Future validation therefore depends on a versioned master map, an independent pose "
        "reference, and synchronized real sensor records."
    ),
]

doc = JournalTemplate(str(OUTPUT))
doc.build(story)
print(OUTPUT)

