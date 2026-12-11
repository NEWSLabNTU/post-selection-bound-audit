from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate, Frame, Image, KeepTogether, PageBreak, PageTemplate,
    Paragraph, Spacer, Table, TableStyle,
)

ROOT = Path(r"D:\Codex\2026-10-23\referenced-chatgpt-conversation-this-is-an")
PROJECT = ROOT / "work" / "f1tenth_research_journal"
FIG = PROJECT / "figures"
OUTPUT = PROJECT / "F1TENTH_Research_Journal_Yiming_Lu_2026-10-23.pdf"

pdfmetrics.registerFont(TTFont("TimesCustom", r"C:\Windows\Fonts\times.ttf"))
pdfmetrics.registerFont(TTFont("TimesCustom-Bold", r"C:\Windows\Fonts\timesbd.ttf"))
pdfmetrics.registerFont(TTFont("TimesCustom-Italic", r"C:\Windows\Fonts\timesi.ttf"))
pdfmetrics.registerFontFamily(
    "TimesCustom",
    normal="TimesCustom",
    bold="TimesCustom-Bold",
    italic="TimesCustom-Italic",
    boldItalic="TimesCustom-Bold",
)

PAGE_W, PAGE_H = A4
LEFT = RIGHT = 25 * mm
TOP = 25 * mm
BOTTOM = 24 * mm


def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("TimesCustom", 10)
    y = PAGE_H - 16.2 * mm
    canvas.drawString(LEFT, y, "F1TENTH Autonomous Vehicle")
    canvas.drawRightString(PAGE_W - RIGHT, y, "Yiming Lu")
    canvas.setLineWidth(0.45)
    canvas.line(LEFT, y - 2.2 * mm, PAGE_W - RIGHT, y - 2.2 * mm)
    canvas.setFont("TimesCustom", 9.5)
    canvas.drawCentredString(PAGE_W / 2, 12 * mm, str(doc.page))
    canvas.restoreState()


doc = BaseDocTemplate(
    str(OUTPUT), pagesize=A4,
    leftMargin=LEFT, rightMargin=RIGHT, topMargin=TOP, bottomMargin=BOTTOM,
    title="Weekly Research Journal: Cartographer-Based Real-Time Vehicle Motion Estimation",
    author="Yiming Lu",
    subject="F1TENTH Cartographer vehicle motion estimation",
)
frame = Frame(LEFT, BOTTOM, PAGE_W - LEFT - RIGHT, PAGE_H - TOP - BOTTOM, id="body")
doc.addPageTemplates(PageTemplate(id="academic", frames=[frame], onPage=header_footer))

styles = getSampleStyleSheet()
base = ParagraphStyle(
    "Body", parent=styles["BodyText"], fontName="TimesCustom", fontSize=10.6,
    leading=13.2, alignment=TA_JUSTIFY, firstLineIndent=12, spaceAfter=5.5,
    textColor=colors.black,
)
noindent = ParagraphStyle("NoIndent", parent=base, firstLineIndent=0)
title = ParagraphStyle(
    "Title", parent=base, fontName="TimesCustom-Bold", fontSize=18,
    leading=21, alignment=TA_CENTER, firstLineIndent=0, spaceAfter=4,
)
subtitle = ParagraphStyle(
    "Subtitle", parent=title, fontSize=15, leading=18, spaceAfter=18,
)
center = ParagraphStyle("Center", parent=base, alignment=TA_CENTER, firstLineIndent=0)
abstract_head = ParagraphStyle(
    "AbstractHead", parent=center, fontName="TimesCustom-Bold", spaceBefore=12, spaceAfter=6,
)
h1 = ParagraphStyle(
    "H1", parent=base, fontName="TimesCustom-Bold", fontSize=14, leading=17,
    firstLineIndent=0, spaceBefore=11, spaceAfter=6, keepWithNext=True,
)
h2 = ParagraphStyle(
    "H2", parent=base, fontName="TimesCustom-Bold", fontSize=11.6, leading=14,
    firstLineIndent=0, spaceBefore=8, spaceAfter=4, keepWithNext=True,
)
eq = ParagraphStyle(
    "Equation", parent=base, fontSize=11.2, alignment=TA_CENTER,
    firstLineIndent=0, spaceBefore=4, spaceAfter=7,
)
caption = ParagraphStyle(
    "Caption", parent=base, fontSize=9.2, leading=11.2, alignment=TA_LEFT,
    firstLineIndent=0, spaceBefore=4, spaceAfter=8,
)
table_text = ParagraphStyle(
    "TableText", parent=base, fontSize=8.7, leading=10.6, firstLineIndent=0,
    alignment=TA_LEFT, spaceAfter=0,
)
table_head = ParagraphStyle(
    "TableHead", parent=table_text, fontName="TimesCustom-Bold",
)


def P(text, style=base):
    return Paragraph(text, style)


def section(number, text):
    return P(f"{number}&nbsp;&nbsp;{text}", h1)


def subsection(number, text):
    return P(f"{number}&nbsp;&nbsp;{text}", h2)


def booktabs(data, widths, aligns=None, font_size=8.7):
    cooked = []
    for r, row in enumerate(data):
        cooked.append([P(str(cell), table_head if r == 0 else table_text) for cell in row])
    table = Table(cooked, colWidths=widths, repeatRows=1, hAlign="CENTER")
    commands = [
        ("LINEABOVE", (0, 0), (-1, 0), 0.8, colors.black),
        ("LINEBELOW", (0, 0), (-1, 0), 0.45, colors.black),
        ("LINEBELOW", (0, -1), (-1, -1), 0.8, colors.black),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 3.2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.2),
    ]
    if aligns:
        for col, align in enumerate(aligns):
            commands.append(("ALIGN", (col, 0), (col, -1), align))
    table.setStyle(TableStyle(commands))
    return table


story = []

# Page 1: restrained title treatment and an evidence-first summary.
story += [
    Spacer(1, 5 * mm),
    P("Weekly Research Journal", title),
    P("Cartographer-Based Real-Time Vehicle Motion Estimation", subtitle),
    P("Yiming Lu", center),
    P("F1TENTH Autonomous Vehicle Project", center),
    Spacer(1, 3),
    P("23 October 2026", center),
    Spacer(1, 9),
    P("Abstract", abstract_head),
    P(
        "This week established a real-time whole-vehicle motion estimator based on the Cartographer "
        "map to base_link pose. Position differences provide map-frame velocity components, speed "
        "magnitude, and movement direction; Cartographer orientation provides heading; and projection "
        "onto the body axis provides signed forward speed. Manual and remote-controlled tests verified "
        "the complete ROS 2 output set. In a representative 15-sample field sequence, moving speed "
        "ranged from 0.426 to 0.726 m/s and 13 samples had a direction-heading difference within "
        "+/-10 degrees. This establishes responsive, internally consistent output, but not absolute "
        "accuracy because no independent ground truth was recorded. The VESC comparison remains "
        "preliminary: sign alignment, calibration, synchronized logging, and fusion are not complete."
    ),
    P("Weekly contribution", h1),
    P(
        "The work progressed from estimator implementation to controlled manual checks and finally to "
        "powered indoor driving. Table 1 states what the available evidence supports and avoids treating "
        "qualitative agreement as a calibrated accuracy result."
    ),
    P("<b>Table 1:</b> Evidence and scope of the week's principal results.", caption),
    booktabs([
        ["Contribution", "Evidence", "Scope"],
        ["Cartographer motion state", "Six real-time topics for velocity and orientation", "Completed"],
        ["Powered field operation", "0.426-0.726 m/s; 13/15 angular differences within +/-10 degrees", "Functional consistency"],
        ["VESC comparison", "Opposite forward sign; comparable order of magnitude", "Preliminary only"],
    ], [45 * mm, 82 * mm, 34 * mm]),
]

# Page 2: platform photograph and compact interface definition.
story += [
    PageBreak(),
    section("1", "System configuration and test platform"),
    P(
        "The F1TENTH platform combines a Hokuyo 2D LiDAR, VESC motor controller and IMU, onboard "
        "computing, and the ROS 2 Humble software stack. The measured LiDAR and IMU rates were "
        "approximately 10 Hz and 50 Hz, respectively. Cartographer maintained the map to base_link "
        "transform used by the vehicle-state estimator."
    ),
    Image(str(FIG / "field_vehicle_setup_color.jpg"), width=151 * mm, height=107.4 * mm),
    P(
        "<b>Figure 1:</b> F1TENTH platform during the indoor remote-controlled test. Original color is "
        "retained for the physical test record; the crop keeps the vehicle, sensing hardware, and track "
        "environment while removing nonessential visual detail.", caption
    ),
    P("<b>Table 2:</b> Cartographer-based real-time motion interface.", caption),
    booktabs([
        ["Topic", "Physical quantity", "Status"],
        ["/cartographer_velocity/speed", "Speed magnitude", "Working"],
        ["/cartographer_velocity/vx", "Map-frame x-velocity", "Working"],
        ["/cartographer_velocity/vy", "Map-frame y-velocity", "Working"],
        ["/cartographer_velocity/movement_direction", "Velocity-vector direction", "Working"],
        ["/cartographer_velocity/heading", "Vehicle yaw", "Working"],
        ["/cartographer_velocity/forward_speed", "Signed longitudinal speed", "Working"],
    ], [70 * mm, 69 * mm, 22 * mm]),
]

# Page 3: method, manual validation, and a compact analytical figure.
story += [
    PageBreak(),
    section("2", "Estimation method"),
    subsection("2.1", "Velocity, movement direction, and heading"),
    P(
        "For two Cartographer poses (x<sub>1</sub>, y<sub>1</sub>, t<sub>1</sub>) and "
        "(x<sub>2</sub>, y<sub>2</sub>, t<sub>2</sub>), map-frame velocity is estimated by finite differences:"
    ),
    P("v<sub>x</sub> = (x<sub>2</sub> - x<sub>1</sub>)/(t<sub>2</sub> - t<sub>1</sub>),&nbsp;&nbsp;&nbsp; v<sub>y</sub> = (y<sub>2</sub> - y<sub>1</sub>)/(t<sub>2</sub> - t<sub>1</sub>).&nbsp;&nbsp;&nbsp; (1)", eq),
    P("v = sqrt(v<sub>x</sub><super>2</super> + v<sub>y</sub><super>2</super>),&nbsp;&nbsp;&nbsp; phi = atan2(v<sub>y</sub>, v<sub>x</sub>).&nbsp;&nbsp;&nbsp; (2)", eq),
    P(
        "Cartographer yaw supplies heading theta. Movement direction phi and body heading theta are "
        "therefore distinct quantities; their wrapped difference is a useful forward-motion diagnostic, "
        "but need not vanish during reverse motion, slip, or lateral repositioning."
    ),
    subsection("2.2", "Filtering and signed forward speed"),
    P(
        "A one-second averaging window and 0.005 m/s deadband suppress localization jitter while "
        "retaining slow motion. The earlier 0.025 m/s threshold removed a genuine 0.0184 m/s case. "
        "Signed longitudinal speed is obtained by projection onto the body axis:"
    ),
    P("v<sub>forward</sub> = v<sub>x</sub> cos(theta) + v<sub>y</sub> sin(theta).&nbsp;&nbsp;&nbsp; (3)", eq),
    section("3", "Experimental validation"),
    subsection("3.1", "Manual and remote-controlled tests"),
    P(
        "Manual translation produced speed changes from rest through 0.0449, 0.0734, 0.1264, and "
        "0.1859 m/s, and signed forward speed reached approximately +0.29 and -0.33 m/s. The subsequent "
        "remote-controlled test exercised simultaneous translation and turning. Figure 2 summarizes "
        "15 consecutive displayed field samples; the final 0.047 m/s point represents deceleration or "
        "near-stop behavior and is excluded from the moving-speed range."
    ),
    Image(str(FIG / "representative_field_metrics.png"), width=151 * mm, height=52.1 * mm),
    P(
        "<b>Figure 2:</b> Representative field-test metrics transcribed from the recorded terminal output. "
        "The direction-heading difference is within +/-10 degrees for 13 of 15 displayed samples. This "
        "is an internal consistency check, not an external accuracy measurement.", caption
    ),
]

# Page 4: traceable evidence, numerical sample, and the preliminary VESC comparison.
story += [
    PageBreak(),
    subsection("3.2", "Field-test record and interpretation"),
    Image(str(FIG / "field_test_velocity.png"), width=155 * mm, height=74.2 * mm),
    P(
        "<b>Figure 3:</b> Grayscale record of the real-time Cartographer velocity-node output during "
        "remote-controlled driving. The terminal image is retained as evidence; Table 3 provides the "
        "legible quantitative summary.", caption
    ),
    P("<b>Table 3:</b> Selected samples from the remote-controlled field test.", caption),
    booktabs([
        ["Speed", "v<sub>x</sub>", "v<sub>y</sub>", "Movement dir.", "Heading", "Difference"],
        ["0.564", "-0.534", "-0.182", "-161.23", "-154.57", "-6.66"],
        ["0.609", "-0.280", "-0.541", "-117.37", "-108.26", "-9.11"],
        ["0.726", "0.233", "-0.687", "-71.23", "-62.36", "-8.87"],
        ["0.630", "0.494", "-0.391", "-38.39", "-37.63", "-0.76"],
        ["0.467", "0.353", "-0.306", "-40.86", "-39.02", "-1.84"],
    ], [25 * mm, 20 * mm, 20 * mm, 34 * mm, 28 * mm, 30 * mm], ["RIGHT"] * 6),
    section("4", "Preliminary comparison with VESC odometry"),
    P(
        "VESC odometry uses motor ERPM with the provisional gain 4614.0. In a forward-only test, VESC "
        "reported approximately -0.158 to -0.295 m/s while Cartographer forward speed was positive. "
        "The present configuration therefore has opposite forward signs. Comparable magnitude is only "
        "qualitative evidence because the streams were not recorded as a timestamp-aligned dataset."
    ),
    P("<b>Table 4:</b> Current interpretation of the VESC-Cartographer comparison.", caption),
    booktabs([
        ["Aspect", "Observation", "Conclusion"],
        ["Basis", "Whole-vehicle displacement versus motor ERPM", "Complementary measurements"],
        ["Sign", "Cartographer positive; VESC negative", "Alignment required"],
        ["Magnitude", "Both are a few tenths of a metre per second", "Not a gain calibration"],
        ["Timing", "No synchronized recorded dataset", "No residual statistics yet"],
    ], [30 * mm, 69 * mm, 62 * mm]),
]

# Page 5: explicit completion boundary and next experiment.
story += [
    PageBreak(),
    section("5", "Completed work and open work"),
    P(
        "Table 5 separates demonstrated results from planned work. The Cartographer estimator is "
        "operational; VESC calibration, synchronization, and fusion are not complete."
    ),
    P("<b>Table 5:</b> Project status at the end of the reporting week.", caption),
    booktabs([
        ["Status", "Item"],
        ["<b>Completed</b>", "Real-time speed, v<sub>x</sub>, v<sub>y</sub>, movement direction, heading, and signed forward speed."],
        ["<b>Completed</b>", "One-second averaging window and 0.005 m/s low-speed deadband."],
        ["<b>Completed</b>", "Manual forward/reverse validation and powered remote-controlled test."],
        ["<b>Completed</b>", "Identification of the VESC/Cartographer forward-sign mismatch."],
        ["<b>Pending</b>", "Timestamp-aligned logging of ERPM, VESC speed, Cartographer speed, and ground truth."],
        ["<b>Pending</b>", "Calibration of speed_to_erpm_gain and quantitative residual metrics."],
        ["<b>Pending</b>", "Sensor-fusion implementation and validation."],
        ["<b>Pending</b>", "Absolute-accuracy testing against an independent reference."],
    ], [30 * mm, 131 * mm]),
    section("6", "Discussion and next experiment"),
    P(
        "The principal result is a practical whole-vehicle motion-state interface derived from "
        "Cartographer rather than motor rotation. The powered test shows responsive output and broad "
        "agreement between motion direction and heading. The evidence establishes functionality and "
        "real-time consistency, but not absolute measurement accuracy."
    ),
    P(
        "The next experiment should record all signals with ROS timestamps while the vehicle traverses "
        "a measured distance in controlled forward and reverse runs. After sign alignment, a regression "
        "between raw ERPM and independently measured longitudinal speed can replace the provisional "
        "gain. Delay, scale, bias, and uncertainty should be quantified before any VESC-Cartographer "
        "fusion is implemented."
    ),
    P("Planned validation sequence", h2),
    booktabs([
        ["Step", "Measurement", "Decision enabled"],
        ["1", "Synchronized ERPM, VESC speed, Cartographer speed", "Estimate delay and sign"],
        ["2", "Measured distance and elapsed time", "Calibrate scale and bias"],
        ["3", "Repeated forward/reverse runs", "Quantify uncertainty"],
        ["4", "Residuals under turns and slip", "Assess fusion feasibility"],
    ], [16 * mm, 77 * mm, 68 * mm]),
]

# Page 6: supporting transform evidence and a compact reproducibility record.
story += [
    PageBreak(),
    section("Appendix A", "Supplementary transform evidence"),
    P(
        "Figure 4 records the continuously updated map to base_link translation and orientation used "
        "by the estimator. The displayed samples are nearly stationary and therefore show only small "
        "variation; they demonstrate transform availability rather than motion accuracy."
    ),
    Image(str(FIG / "field_test_tf.png"), width=155 * mm, height=85.6 * mm),
    P(
        "<b>Figure 4:</b> Grayscale Cartographer transform output showing translation, quaternion "
        "orientation, roll-pitch-yaw values, and the homogeneous transform matrix.", caption
    ),
    P("<b>Table 6:</b> Reproducibility record for the reported configuration.", caption),
    booktabs([
        ["Parameter", "Value", "Interpretation"],
        ["LiDAR rate", "approximately 10 Hz", "Cartographer range input"],
        ["IMU rate", "approximately 50 Hz", "Orientation/motion input"],
        ["Averaging window", "1.0 s", "Reduces differentiated-pose noise"],
        ["Speed deadband", "0.005 m/s", "Retains verified slow motion"],
        ["VESC gain", "4614.0", "Provisional; not calibrated"],
        ["Ground truth", "Not recorded", "Absolute accuracy not established"],
    ], [40 * mm, 42 * mm, 79 * mm]),
]

doc.build(story)
print(OUTPUT)
