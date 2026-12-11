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
story += [
    Spacer(1, 7 * mm),
    P("Weekly Research Journal", title),
    P("Cartographer-Based Real-Time Vehicle Motion Estimation", subtitle),
    P("Yiming Lu", center),
    P("F1TENTH Autonomous Vehicle Project", center),
    Spacer(1, 4),
    P("23 October 2026", center),
    Spacer(1, 10),
    P("Abstract", abstract_head),
    P(
        "This week established a real-time whole-vehicle motion estimator based on the "
        "Cartographer <font name='TimesCustom'>map</font> to <font name='TimesCustom'>base_link</font> "
        "pose. Position differences provide map-frame velocity components, speed magnitude, and "
        "movement direction; Cartographer orientation provides heading; and projection onto the "
        "body axis provides signed forward speed. The complete ROS 2 output set was verified in "
        "manual and remote-controlled vehicle tests. In one representative field sequence, the "
        "reported speed ranged from 0.426 to 0.726 m/s during motion, and 13 of 15 displayed samples "
        "had a movement-direction and heading difference within +/-10 degrees. These observations "
        "demonstrate responsive and internally consistent output, but not absolute accuracy because "
        "no independent ground truth was recorded. A preliminary comparison with VESC odometry "
        "identified an opposite sign convention and similar order of magnitude. VESC calibration, "
        "timestamp synchronization, quantitative error analysis, and sensor fusion remain future work."
    ),
    section("1", "Objective and system configuration"),
    P(
        "The objective was to extend Cartographer localization into a real-time estimator of the "
        "vehicle's translational state and orientation. The platform comprised a Hokuyo 2D LiDAR, "
        "a VESC motor controller with IMU, and an F1TENTH vehicle running ROS 2 Humble. The LiDAR "
        "scan rate was approximately 10 Hz, while the VESC IMU stream was approximately 50 Hz. "
        "Cartographer maintained the map to base_link transform used by the estimator."
    ),
    P("<b>Table 1:</b> Cartographer-based real-time motion outputs.", caption),
    booktabs([
        ["Topic", "Physical quantity", "Status"],
        ["/cartographer_velocity/speed", "Speed magnitude", "Working"],
        ["/cartographer_velocity/vx", "Map-frame x-velocity", "Working"],
        ["/cartographer_velocity/vy", "Map-frame y-velocity", "Working"],
        ["/cartographer_velocity/movement_direction", "Direction of velocity vector", "Working"],
        ["/cartographer_velocity/heading", "Vehicle yaw", "Working"],
        ["/cartographer_velocity/forward_speed", "Signed longitudinal speed", "Working"],
    ], [69 * mm, 70 * mm, 22 * mm]),
]

story += [
    PageBreak(),
    section("2", "Estimation method"),
    subsection("2.1", "Velocity from Cartographer position"),
    P(
        "For two pose samples (x<sub>1</sub>, y<sub>1</sub>, t<sub>1</sub>) and "
        "(x<sub>2</sub>, y<sub>2</sub>, t<sub>2</sub>), the map-frame velocity is estimated by "
        "finite differences:"
    ),
    P("v<sub>x</sub> = (x<sub>2</sub> - x<sub>1</sub>)/(t<sub>2</sub> - t<sub>1</sub>),&nbsp;&nbsp;&nbsp; v<sub>y</sub> = (y<sub>2</sub> - y<sub>1</sub>)/(t<sub>2</sub> - t<sub>1</sub>).&nbsp;&nbsp;&nbsp; (1)", eq),
    P("v = sqrt(v<sub>x</sub><super>2</super> + v<sub>y</sub><super>2</super>),&nbsp;&nbsp;&nbsp; phi = atan2(v<sub>y</sub>, v<sub>x</sub>).&nbsp;&nbsp;&nbsp; (2)", eq),
    P(
        "The heading theta is obtained from the yaw of the Cartographer orientation. Thus, phi "
        "describes where the vehicle is moving, whereas theta describes where the body is facing. "
        "Their wrapped difference is a useful consistency diagnostic during ordinary forward motion, "
        "but it need not vanish during reverse motion, slip, or manual lateral displacement."
    ),
    subsection("2.2", "Filtering and signed forward speed"),
    P(
        "Differentiating pose amplifies localization noise. Stationary tests initially produced "
        "apparent speeds of approximately 0.01-0.02 m/s. A one-second averaging window and a "
        "0.005 m/s deadband were retained. The earlier 0.025 m/s deadband suppressed genuine slow "
        "motion, including a measured case near 0.0184 m/s."
    ),
    P("v<sub>forward</sub> = v<sub>x</sub> cos(theta) + v<sub>y</sub> sin(theta).&nbsp;&nbsp;&nbsp; (3)", eq),
    P(
        "Manual forward/reverse tests produced values up to approximately +0.29 m/s and down to "
        "-0.33 m/s, confirming that the sign changes with the direction of travel."
    ),
    section("3", "Experimental validation"),
    subsection("3.1", "Manual motion test"),
    P(
        "During manual translation, the estimated speed rose during motion and returned to zero "
        "after the vehicle stopped. Representative values were 0.0449, 0.0734, 0.1264, and "
        "0.1859 m/s. Predominantly straight motion produced |v<sub>x</sub>| up to approximately "
        "0.18 m/s, while |v<sub>y</sub>| generally remained near 0.01 m/s. This test verified the "
        "response of all six published quantities before powered field operation."
    ),
    subsection("3.2", "Remote-controlled field test"),
    P(
        "The vehicle was driven under remote control while the estimator logged synchronized values "
        "in a single process output. Figure 1 reproduces 15 consecutive displayed samples from the "
        "field-test screenshot. The final 0.047 m/s sample corresponds to deceleration or near-stop "
        "behavior and is excluded from the stated moving-speed range."
    ),
]

metric_img = Image(str(FIG / "representative_field_metrics.png"), width=160 * mm, height=55.2 * mm)
story += [
    PageBreak(),
    metric_img,
    P(
        "<b>Figure 1:</b> Representative remote-controlled field-test metrics transcribed from the "
        "recorded terminal output. Speed varies with the maneuver; the direction-heading difference "
        "remains within +/-10 degrees for 13 of the 15 displayed samples. This is a consistency check, "
        "not an external accuracy measurement.", caption
    ),
    P("<b>Table 2:</b> Selected samples from the remote-controlled field test.", caption),
    booktabs([
        ["Speed", "v<sub>x</sub>", "v<sub>y</sub>", "Movement dir.", "Heading", "Difference"],
        ["0.564", "-0.534", "-0.182", "-161.23", "-154.57", "-6.66"],
        ["0.609", "-0.280", "-0.541", "-117.37", "-108.26", "-9.11"],
        ["0.726", "0.233", "-0.687", "-71.23", "-62.36", "-8.87"],
        ["0.630", "0.494", "-0.391", "-38.39", "-37.63", "-0.76"],
        ["0.467", "0.353", "-0.306", "-40.86", "-39.02", "-1.84"],
    ], [25 * mm, 20 * mm, 20 * mm, 34 * mm, 28 * mm, 30 * mm], ["RIGHT"] * 6),
]

story += [
    section("3.3", "Field-test evidence and interpretation"),
    P(
        "The changing signs and magnitudes of v<sub>x</sub> and v<sub>y</sub> follow the turning "
        "maneuver, while heading evolves continuously. The close agreement of heading and movement "
        "direction at many samples is physically plausible for forward rolling, although two displayed "
        "samples differ by about 15 degrees. These larger differences may reflect turning dynamics, "
        "localization noise, timing, or small lateral motion; the present evidence is insufficient to "
        "separate these causes."
    ),
    Image(str(FIG / "field_test_velocity.png"), width=160 * mm, height=76.6 * mm),
    P(
        "<b>Figure 2:</b> Grayscale record of the real-time Cartographer velocity-node output during "
        "remote-controlled driving. The image is retained as experimental evidence; Table 2 provides "
        "the legible quantitative summary.", caption
    ),
    section("4", "Preliminary comparison with VESC odometry"),
    P(
        "VESC odometry estimates speed from motor electrical rotation using the provisional conversion "
        "speed_to_erpm_gain = 4614.0. In a forward-only manual test, VESC values were negative, "
        "approximately -0.158 to -0.295 m/s, whereas Cartographer signed forward speed was positive "
        "for forward motion. The two systems therefore use opposite sign conventions in the present "
        "configuration. Their magnitudes are of similar order, but this alone is not a calibration "
        "result because the streams were not recorded with a shared synchronized dataset and neither "
        "was compared against independent ground truth."
    ),
    P("<b>Table 3:</b> Interpretation of the preliminary VESC-Cartographer comparison.", caption),
    booktabs([
        ["Aspect", "Observation this week", "Interpretation"],
        ["Measurement basis", "Cartographer uses whole-vehicle displacement; VESC uses motor ERPM.", "The estimates are complementary and can diverge under wheel slip."],
        ["Forward sign", "Cartographer positive; VESC negative.", "Apply documented sign alignment before numerical comparison."],
        ["Magnitude", "Both reached a few tenths of a metre per second.", "Qualitative agreement only; it does not validate gain 4614.0."],
        ["Timing", "Viewed together, but not recorded as a timestamp-aligned dataset.", "No samplewise residual or calibrated gain can yet be reported."],
    ], [34 * mm, 64 * mm, 63 * mm]),
]

story += [
    section("5", "Completed work and open work"),
    P(
        "Table 4 separates demonstrated results from planned work. This distinction is central: the "
        "Cartographer-based estimator is operational, while VESC calibration and fusion are not yet completed."
    ),
    P("<b>Table 4:</b> Project status at the end of the reporting week.", caption),
    booktabs([
        ["Status", "Item"],
        ["<b>Completed</b>", "Real-time publication of speed, v<sub>x</sub>, v<sub>y</sub>, movement direction, heading, and signed forward speed from Cartographer pose."],
        ["<b>Completed</b>", "Low-speed noise treatment using a one-second window and 0.005 m/s deadband."],
        ["<b>Completed</b>", "Manual forward/reverse validation and remote-controlled field demonstration."],
        ["<b>Completed</b>", "Identification of the VESC/Cartographer forward-sign mismatch."],
        ["<b>Pending</b>", "Timestamp-aligned logging of raw ERPM, VESC speed, Cartographer forward speed, and ground-truth distance/time."],
        ["<b>Pending</b>", "Calibration of speed_to_erpm_gain and quantitative error metrics."],
        ["<b>Pending</b>", "Sensor-fusion design and validation; no fused estimator has been implemented."],
        ["<b>Pending</b>", "Absolute-accuracy testing against an independent reference."],
    ], [30 * mm, 131 * mm]),
    section("6", "Discussion and next steps"),
    P(
        "The week's principal result is a practical whole-vehicle motion-state interface derived from "
        "Cartographer rather than motor rotation. The field test shows that the estimator remains "
        "responsive during powered driving and that motion direction broadly tracks vehicle heading. "
        "The evidence is strong enough to establish functionality and real-time consistency, but not "
        "measurement accuracy."
    ),
    P(
        "The next experiment should record all candidate signals with ROS timestamps while the vehicle "
        "traverses a measured distance under controlled forward and reverse runs. After aligning the "
        "VESC sign convention, a regression between raw ERPM and independently measured longitudinal "
        "speed can replace the provisional gain. Only after delay, scale, bias, and uncertainty are "
        "characterized should VESC and Cartographer be fused. A likely division of roles is rapid "
        "short-term VESC response with Cartographer providing environmentally referenced motion and "
        "drift correction."
    ),
    section("Appendix A", "Supplementary transform evidence"),
    P(
        "Figure 3 records the continuously updated map to base_link translation and orientation used "
        "by the estimator. The three displayed samples are nearly stationary and therefore show the "
        "expected small variation; they are evidence of transform availability rather than a "
        "motion-accuracy test."
    ),
    Image(str(FIG / "field_test_tf.png"), width=160 * mm, height=88.4 * mm),
    P(
        "<b>Figure 3:</b> Grayscale Cartographer transform output showing translation, quaternion "
        "orientation, roll-pitch-yaw values, and the homogeneous transform matrix.", caption
    ),
]

doc.build(story)
print(OUTPUT)
