from pathlib import Path
import shutil

from PIL import Image as PILImage
from PIL import ImageDraw, ImageFont
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT, TA_RIGHT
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


ROOT = Path(r"D:\Codex\2026-10-23\referenced-chatgpt-conversation-this-is-an")
WORK = ROOT / "work" / "previous_journals"
FIG = WORK / "figures"
OUT = ROOT / "outputs" / "previous_weeks"
FIG.mkdir(parents=True, exist_ok=True)
OUT.mkdir(parents=True, exist_ok=True)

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
CONTENT_W = PAGE_W - LEFT - RIGHT


def make_figures():
    regular = ImageFont.truetype(r"C:\Windows\Fonts\times.ttf", 28)
    small = ImageFont.truetype(r"C:\Windows\Fonts\times.ttf", 24)
    bold = ImageFont.truetype(r"C:\Windows\Fonts\timesbd.ttf", 30)

    def centered_text(draw, box, text, font=regular, fill="black", spacing=6):
        left, top, right, bottom = box
        bbox = draw.multiline_textbbox((0, 0), text, font=font, spacing=spacing, align="center")
        w = bbox[2] - bbox[0]
        h = bbox[3] - bbox[1]
        draw.multiline_text(((left + right - w) / 2, (top + bottom - h) / 2), text, font=font, fill=fill, spacing=spacing, align="center")

    def arrow(draw, start, end, fill="black", width=3):
        draw.line([start, end], fill=fill, width=width)
        x2, y2 = end
        x1, y1 = start
        dx, dy = x2 - x1, y2 - y1
        length = max((dx * dx + dy * dy) ** 0.5, 1)
        ux, uy = dx / length, dy / length
        px, py = -uy, ux
        tip = (x2, y2)
        back = (x2 - 18 * ux, y2 - 18 * uy)
        draw.polygon([tip, (back[0] + 8 * px, back[1] + 8 * py), (back[0] - 8 * px, back[1] - 8 * py)], fill=fill)

    def box(draw, coords, text, font=regular):
        draw.rectangle(coords, fill=(240, 240, 240), outline="black", width=3)
        centered_text(draw, coords, text, font=font)

    # 10-08: signal chain diagram.
    im = PILImage.new("RGB", (1800, 540), "white")
    draw = ImageDraw.Draw(im)
    centered_text(draw, (0, 20, 1800, 95), "Verified VESC-to-ROS 2 velocity path", font=bold)
    boxes = [
        (45, 190, 285, 375, "VESC\ncontroller"),
        (375, 190, 690, 375, "/sensors/core\nERPM at ~50 Hz"),
        (790, 170, 1180, 395, "vesc_to_odom\nconversion +\ndeadband"),
        (1280, 190, 1535, 375, "/odom\nlinear.x [m/s]"),
        (1605, 190, 1780, 375, "rqt_plot\ntrace"),
    ]
    for left, top, right, bottom, label in boxes:
        box(draw, (left, top, right, bottom), label, font=small)
    for first, second in zip(boxes, boxes[1:]):
        arrow(draw, (first[2] + 10, (first[1] + first[3]) // 2), (second[0] - 10, (second[1] + second[3]) // 2))
    im.save(FIG / "vesc_signal_chain.png", dpi=(220, 220))

    def chart_base(width=1800, height=680):
        image = PILImage.new("RGB", (width, height), "white")
        return image, ImageDraw.Draw(image)

    def plot_series(draw, plot_box, data, y_min, y_max, color, dash=None, marker="circle"):
        left, top, right, bottom = plot_box
        n = len(data)
        points = []
        for i, value in enumerate(data):
            x = left + (right - left) * i / max(n - 1, 1)
            y = bottom - (bottom - top) * (value - y_min) / (y_max - y_min)
            points.append((x, y))
        if dash:
            for p1, p2 in zip(points, points[1:]):
                steps = 12
                for step in range(0, steps, 2):
                    a = step / steps
                    b = min((step + 1) / steps, 1)
                    draw.line([(p1[0] + (p2[0] - p1[0]) * a, p1[1] + (p2[1] - p1[1]) * a), (p1[0] + (p2[0] - p1[0]) * b, p1[1] + (p2[1] - p1[1]) * b)], fill=color, width=3)
        else:
            draw.line(points, fill=color, width=4)
        for x, y in points:
            if marker == "square":
                draw.rectangle((x - 6, y - 6, x + 6, y + 6), fill="white", outline=color, width=3)
            elif marker == "triangle":
                draw.polygon([(x, y - 7), (x - 7, y + 6), (x + 7, y + 6)], fill="white", outline=color)
            else:
                draw.ellipse((x - 6, y - 6, x + 6, y + 6), fill="white", outline=color, width=3)
        return points

    def axes(draw, plot_box, y_ticks, y_min, y_max, y_label, x_label=None):
        left, top, right, bottom = plot_box
        draw.line([(left, top), (left, bottom), (right, bottom)], fill="black", width=3)
        for value in y_ticks:
            y = bottom - (bottom - top) * (value - y_min) / (y_max - y_min)
            draw.line([(left, y), (right, y)], fill=(220, 220, 220), width=2)
            label = f"{value:g}"
            bbox = draw.textbbox((0, 0), label, font=small)
            draw.text((left - 18 - (bbox[2] - bbox[0]), y - 13), label, font=small, fill="black")
        draw.text((18, (top + bottom) / 2 - 15), y_label, font=small, fill="black")
        if x_label:
            bbox = draw.textbbox((0, 0), x_label, font=small)
            draw.text(((left + right - (bbox[2] - bbox[0])) / 2, bottom + 28), x_label, font=small, fill="black")

    # 10-08: reported wheel-rotation samples and provisional conversion.
    erpm = [-7, -35, 61, -22, -62, 69, -9, -6, -10, 0]
    speed = [-value / 4614.0 for value in erpm]
    im, draw = chart_base(height=850)
    top_box = (160, 70, 1730, 360)
    bot_box = (160, 455, 1730, 745)
    axes(draw, top_box, [-60, 0, 60], -80, 80, "ERPM")
    plot_series(draw, top_box, erpm, -80, 80, "black")
    axes(draw, bot_box, [-0.01, 0, 0.01], -0.018, 0.018, "Speed", "Reported sample index")
    plot_series(draw, bot_box, speed, -0.018, 0.018, (45, 45, 45), marker="square")
    for threshold in (-0.001, 0.001):
        y = bot_box[3] - (bot_box[3] - bot_box[1]) * (threshold + 0.018) / 0.036
        for x in range(bot_box[0], bot_box[2], 28):
            draw.line([(x, y), (min(x + 14, bot_box[2]), y)], fill=(110, 110, 110), width=2)
    im.save(FIG / "vesc_reported_samples.png", dpi=(220, 220))

    # 10-15: Cartographer estimator architecture.
    im = PILImage.new("RGB", (1800, 700), "white")
    draw = ImageDraw.Draw(im)
    centered_text(draw, (0, 15, 1800, 95), "Cartographer-based planar motion estimator", font=bold)
    box(draw, (55, 145, 390, 290), "Hokuyo LiDAR\n/scan ~10 Hz", font=small)
    box(draw, (55, 410, 390, 555), "VESC IMU\n/raw ~50 Hz", font=small)
    box(draw, (540, 250, 895, 455), "Cartographer\nmap -> base_link", font=small)
    box(draw, (1030, 250, 1430, 455), "Velocity estimator\n1 s window\n0.005 m/s deadband", font=small)
    box(draw, (1570, 160, 1770, 545), "speed\nvx, vy\ndirection\nheading", font=small)
    arrow(draw, (400, 218), (530, 310))
    arrow(draw, (400, 483), (530, 395))
    arrow(draw, (905, 352), (1020, 352))
    arrow(draw, (1440, 352), (1560, 352))
    im.save(FIG / "cartographer_estimator_architecture.png", dpi=(220, 220))

    # 10-15: representative reported manual-motion values.
    speed = [0.0, 0.0184, 0.0449, 0.0734, 0.1264, 0.1859, 0.081, 0.0]
    vx = [0.0, 0.0181, 0.0438, 0.0716, 0.1235, 0.1810, 0.0780, 0.0]
    vy = [0.0, 0.0025, 0.0068, -0.0080, 0.0095, -0.0100, 0.0060, 0.0]
    im, draw = chart_base(height=690)
    plot_box = (175, 85, 1730, 555)
    axes(draw, plot_box, [0, 0.05, 0.10, 0.15, 0.20], -0.02, 0.20, "Velocity", "Representative reported sample index")
    plot_series(draw, plot_box, speed, -0.02, 0.20, "black", marker="circle")
    plot_series(draw, plot_box, vx, -0.02, 0.20, (80, 80, 80), dash=True, marker="square")
    plot_series(draw, plot_box, vy, -0.02, 0.20, (145, 145, 145), dash=True, marker="triangle")
    legend_y = 25
    draw.line([(1210, legend_y + 12), (1270, legend_y + 12)], fill="black", width=4)
    draw.text((1280, legend_y), "speed", font=small, fill="black")
    draw.line([(1410, legend_y + 12), (1470, legend_y + 12)], fill=(80, 80, 80), width=3)
    draw.text((1480, legend_y), "vx", font=small, fill="black")
    draw.line([(1560, legend_y + 12), (1620, legend_y + 12)], fill=(145, 145, 145), width=3)
    draw.text((1630, legend_y), "vy", font=small, fill="black")
    im.save(FIG / "cartographer_manual_motion.png", dpi=(220, 220))


styles = getSampleStyleSheet()
body = ParagraphStyle(
    "Body",
    parent=styles["BodyText"],
    fontName="TimesCustom",
    fontSize=10.6,
    leading=13.2,
    alignment=TA_JUSTIFY,
    firstLineIndent=12,
    spaceAfter=5.5,
    textColor=colors.black,
)
noindent = ParagraphStyle("NoIndent", parent=body, firstLineIndent=0)
title = ParagraphStyle(
    "Title", parent=body, fontName="TimesCustom-Bold", fontSize=18,
    leading=21, alignment=TA_CENTER, firstLineIndent=0, spaceAfter=4,
)
subtitle = ParagraphStyle("Subtitle", parent=title, fontSize=15, leading=18, spaceAfter=18)
center = ParagraphStyle("Center", parent=body, alignment=TA_CENTER, firstLineIndent=0)
abstract_head = ParagraphStyle(
    "AbstractHead", parent=center, fontName="TimesCustom-Bold", spaceBefore=12, spaceAfter=6,
)
h1 = ParagraphStyle(
    "H1", parent=body, fontName="TimesCustom-Bold", fontSize=14, leading=17,
    firstLineIndent=0, spaceBefore=11, spaceAfter=6, keepWithNext=True,
)
h2 = ParagraphStyle(
    "H2", parent=body, fontName="TimesCustom-Bold", fontSize=11.6, leading=14,
    firstLineIndent=0, spaceBefore=8, spaceAfter=4, keepWithNext=True,
)
eq = ParagraphStyle(
    "Equation", parent=body, fontSize=11.2, alignment=TA_CENTER,
    firstLineIndent=0, spaceBefore=4, spaceAfter=7,
)
caption = ParagraphStyle(
    "Caption", parent=body, fontSize=9.2, leading=11.2, alignment=TA_LEFT,
    firstLineIndent=0, spaceBefore=4, spaceAfter=8,
)
table_text = ParagraphStyle(
    "TableText", parent=body, fontSize=8.7, leading=10.6,
    firstLineIndent=0, alignment=TA_LEFT, spaceAfter=0,
)
table_head = ParagraphStyle("TableHead", parent=table_text, fontName="TimesCustom-Bold")
table_num = ParagraphStyle("TableNum", parent=table_text, alignment=TA_RIGHT)


def P(text, style=body):
    return Paragraph(text, style)


def section(number, text):
    return P(f"{number}&nbsp;&nbsp;{text}", h1)


def subsection(number, text):
    return P(f"{number}&nbsp;&nbsp;{text}", h2)


def booktabs(data, widths, numeric_columns=()):
    cooked = []
    for row_index, row in enumerate(data):
        cooked.append(
            [
                P(str(cell), table_head if row_index == 0 else (table_num if col_index in numeric_columns else table_text))
                for col_index, cell in enumerate(row)
            ]
        )
    table = Table(cooked, colWidths=widths, repeatRows=1, hAlign="CENTER")
    table.setStyle(
        TableStyle(
            [
                ("LINEABOVE", (0, 0), (-1, 0), 0.8, colors.black),
                ("LINEBELOW", (0, 0), (-1, 0), 0.45, colors.black),
                ("LINEBELOW", (0, -1), (-1, -1), 0.8, colors.black),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 5),
                ("RIGHTPADDING", (0, 0), (-1, -1), 5),
                ("TOPPADDING", (0, 0), (-1, -1), 3.2),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 3.2),
            ]
        )
    )
    return table


def header_footer(author):
    def draw(canvas, doc):
        canvas.saveState()
        canvas.setFont("TimesCustom", 10)
        y = PAGE_H - 16.2 * mm
        canvas.drawString(LEFT, y, "F1TENTH Autonomous Vehicle")
        canvas.drawRightString(PAGE_W - RIGHT, y, author)
        canvas.setLineWidth(0.45)
        canvas.line(LEFT, y - 2.2 * mm, PAGE_W - RIGHT, y - 2.2 * mm)
        canvas.setFont("TimesCustom", 9.5)
        canvas.drawCentredString(PAGE_W / 2, 12 * mm, str(doc.page))
        canvas.restoreState()
    return draw


def make_doc(path, title_text, subject):
    doc = BaseDocTemplate(
        str(path),
        pagesize=A4,
        leftMargin=LEFT,
        rightMargin=RIGHT,
        topMargin=TOP,
        bottomMargin=BOTTOM,
        title=title_text,
        author="Yiming Lu",
        subject=subject,
    )
    frame = Frame(LEFT, BOTTOM, CONTENT_W, PAGE_H - TOP - BOTTOM, id="body")
    doc.addPageTemplates(PageTemplate(id="academic", frames=[frame], onPage=header_footer("Yiming Lu")))
    return doc


def title_block(subtitle_text, date_text):
    return [
        Spacer(1, 5 * mm),
        P("Weekly Research Journal", title),
        P(subtitle_text, subtitle),
        P("Yiming Lu", center),
        P("F1TENTH Autonomous Vehicle Project", center),
        Spacer(1, 3),
        P(date_text, center),
        Spacer(1, 9),
        P("Abstract", abstract_head),
    ]


def build_1008():
    week = OUT / "10-08"
    week.mkdir(parents=True, exist_ok=True)
    week_fig = week / "figures"
    week_fig.mkdir(parents=True, exist_ok=True)
    for name in ("vesc_signal_chain.png", "vesc_reported_samples.png"):
        shutil.copy2(FIG / name, week_fig / name)
    path = week / "F1TENTH_Research_Journal_Yiming_Lu_2026-10-08.pdf"
    doc = make_doc(path, "Motor-Based Vehicle Velocity Estimation Using VESC and ROS 2", "F1TENTH VESC speed estimation")
    story = title_block("Motor-Based Vehicle Velocity Estimation Using VESC and ROS 2", "8 October 2026")
    story += [
        P(
            "This week established a complete VESC-to-ROS 2 path for monitoring motor-based vehicle "
            "velocity. The VESC controller was identified on /dev/ttyACM1, connected with firmware "
            "version 6.6, and published /sensors/core at approximately 50 Hz. Motor ERPM was converted "
            "to /odom longitudinal velocity using the provisional gain 4614.0. A 0.05 m/s deadband "
            "initially suppressed all manual wheel-rotation samples; reducing it to 0.001 m/s allowed "
            "non-zero low-speed output and real-time rqt_plot visualization. The result verifies data "
            "transport and low-speed observability, but it is not an absolute vehicle-speed calibration."
        ),
        section("1", "Weekly contribution"),
        P(
            "The work combined hardware identification, ROS 2 interface verification, source-level "
            "diagnosis, and a controlled low-speed test. Table 1 states the demonstrated outcome and "
            "the limitation that remains."
        ),
        P("<b>Table 1:</b> Evidence and scope of the 8 October results.", caption),
        booktabs(
            [
                ["Contribution", "Evidence", "Scope"],
                ["VESC telemetry", "Firmware 6.6; /sensors/core at approximately 50 Hz", "Completed"],
                ["ROS 2 velocity path", "ERPM converted to /odom and displayed in rqt_plot", "Completed"],
                ["Low-speed visibility", "Deadband changed from 0.05 to 0.001 m/s", "Functional test"],
                ["Absolute speed", "No measured-distance reference; gain 4614.0 provisional", "Not calibrated"],
            ],
            [42 * mm, 83 * mm, 36 * mm],
        ),
        PageBreak(),
        section("2", "System configuration and data path"),
        P(
            "USB enumeration showed the Hokuyo LiDAR at /dev/ttyACM0 and the STMicroelectronics "
            "VESC interface at /dev/ttyACM1. Using stable device identity was important because the "
            "numeric ttyACM assignment changed after power cycling. Once the VESC driver used the "
            "correct port, the controller reported firmware version 6.6 and entered its operating state."
        ),
        Image(str(FIG / "vesc_signal_chain.png"), width=155 * mm, height=47.5 * mm),
        P(
            "<b>Figure 1:</b> Verified motor-speed data path from the VESC controller to the ROS 2 "
            "odometry topic and real-time plotting interface.", caption
        ),
        P("<b>Table 2:</b> Verified interfaces and parameters.", caption),
        booktabs(
            [
                ["Item", "Observed value", "Interpretation"],
                ["VESC USB device", "/dev/ttyACM1", "Correct controller port after restart"],
                ["Firmware", "6.6", "Driver initialization completed"],
                ["Telemetry rate", "approximately 50 Hz", "Stable /sensors/core publication"],
                ["Conversion gain", "4614.0 ERPM per m/s", "Provisional, not calibrated"],
                ["Final test deadband", "0.001 m/s", "Allows manual low-speed observation"],
            ],
            [43 * mm, 45 * mm, 73 * mm],
        ),
        subsection("2.1", "Motor-based velocity conversion"),
        P(
            "The odometry node converts electrical motor speed to a signed longitudinal estimate. "
            "With zero offset, the implemented relation is"
        ),
        P("v<sub>VESC</sub> = -ERPM / 4614.0.&nbsp;&nbsp;&nbsp; (1)", eq),
        P(
            "This is an encoder-based motion proxy. It can respond quickly, but it does not directly "
            "measure the vehicle's displacement relative to the ground and can therefore differ from "
            "actual speed during wheel slip, unloaded wheel rotation, or external pushing."
        ),
        PageBreak(),
        section("3", "Low-speed diagnosis and validation"),
        subsection("3.1", "Deadband failure mechanism"),
        P(
            "Manual rotation produced reported ERPM magnitudes up to 69. Equation (1) maps 69 ERPM "
            "to approximately 0.0150 m/s. The original 0.05 m/s deadband corresponds to about 231 "
            "ERPM, so every manual sample was deliberately forced to zero. The absence of /odom "
            "motion was therefore a filter effect rather than a serial-communication failure."
        ),
        P("ERPM<sub>threshold</sub> = 0.05 x 4614 = 230.7 ERPM.&nbsp;&nbsp;&nbsp; (2)", eq),
        Image(str(FIG / "vesc_reported_samples.png"), width=151 * mm, height=56.6 * mm),
        P(
            "<b>Figure 2:</b> Reported manual wheel-rotation ERPM samples and their provisional "
            "velocity conversion. The dashed lines mark the final +/-0.001 m/s test deadband. "
            "Sample index is used because a synchronized time record was not retained.", caption
        ),
        P("<b>Table 3:</b> Selected reported ERPM values and provisional conversion.", caption),
        booktabs(
            [
                ["ERPM", "Converted speed [m/s]", "Original 0.05 m/s deadband"],
                ["-35", "+0.0076", "Suppressed"],
                ["61", "-0.0132", "Suppressed"],
                ["-62", "+0.0134", "Suppressed"],
                ["69", "-0.0150", "Suppressed"],
            ],
            [32 * mm, 56 * mm, 73 * mm],
            numeric_columns=(0, 1),
        ),
        subsection("3.2", "Observed result"),
        P(
            "After changing the deadband to 0.001 m/s and rebuilding vesc_ackermann, /odom displayed "
            "non-zero values during wheel rotation and returned to zero when rotation stopped. The "
            "same signal appeared in rqt_plot. This validates the software path and its real-time "
            "response at low speed. It does not validate the physical scale of Equation (1)."
        ),
        PageBreak(),
        section("4", "Completed work and open work"),
        P("<b>Table 4:</b> Project status at the end of the reporting week.", caption),
        booktabs(
            [
                ["Status", "Item"],
                ["<b>Completed</b>", "Identified Hokuyo and VESC serial devices after power cycling."],
                ["<b>Completed</b>", "Verified VESC firmware 6.6 and approximately 50 Hz telemetry."],
                ["<b>Completed</b>", "Published motor-based longitudinal velocity on /odom."],
                ["<b>Completed</b>", "Resolved low-speed suppression by changing the deadband to 0.001 m/s."],
                ["<b>Completed</b>", "Displayed the velocity signal in real time with rqt_plot."],
                ["<b>Pending</b>", "Calibrate speed_to_erpm_gain against measured distance and time."],
                ["<b>Pending</b>", "Quantify bias, repeatability, delay, and sign convention."],
                ["<b>Pending</b>", "Compare motor-based speed with whole-vehicle Cartographer motion."],
            ],
            [31 * mm, 130 * mm],
        ),
        section("5", "Discussion and next experiment"),
        P(
            "The central achievement is a reliable path from VESC motor telemetry to a visible ROS 2 "
            "velocity estimate. The deadband analysis also demonstrates why a valid sensor stream can "
            "produce an apparently constant zero at the application level. The remaining limitation "
            "is measurement validity: motor ERPM is not an independent observation of whole-vehicle "
            "ground speed, and the conversion gain is still a nominal value."
        ),
        P(
            "The next stage should obtain Cartographer position and yaw, differentiate position to "
            "estimate map-frame vx, vy, speed, and movement direction, and compare that result with "
            "VESC odometry. A measured-distance run is required before reporting speed error or treating "
            "4614.0 as calibrated."
        ),
        P("Planned validation sequence", h2),
        booktabs(
            [
                ["Step", "Measurement", "Decision enabled"],
                ["1", "Measured distance and elapsed time", "Calibrate ERPM-to-speed scale"],
                ["2", "Repeated forward and reverse runs", "Check sign and repeatability"],
                ["3", "Cartographer pose-derived velocity", "Compare motor and body motion"],
                ["4", "Synchronized residuals", "Assess later sensor fusion"],
            ],
            [16 * mm, 74 * mm, 71 * mm],
        ),
    ]
    doc.build(story)
    return path


def build_1015():
    week = OUT / "10-15"
    week.mkdir(parents=True, exist_ok=True)
    week_fig = week / "figures"
    week_fig.mkdir(parents=True, exist_ok=True)
    for name in ("cartographer_estimator_architecture.png", "cartographer_manual_motion.png"):
        shutil.copy2(FIG / name, week_fig / name)
    path = week / "F1TENTH_Research_Journal_Yiming_Lu_2026-10-15.pdf"
    doc = make_doc(path, "Cartographer-Based Real-Time Vehicle Motion Estimation", "F1TENTH Cartographer motion estimation")
    story = title_block("Cartographer-Based Real-Time Vehicle Motion Estimation", "15 October 2026")
    story += [
        P(
            "This week implemented and validated a Cartographer-based ROS 2 estimator for whole-vehicle "
            "planar motion. The node reads the map-to-base_link transform and publishes speed, map-frame "
            "vx and vy, movement direction, and vehicle heading. Sensor rates were approximately 10 Hz "
            "for LiDAR and 50 Hz for IMU. Filter tuning moved from a 0.025 m/s deadband, which suppressed "
            "a genuine 0.0184 m/s motion, to a one-second window with a 0.005 m/s deadband. Manual motion "
            "tests produced speed responses up to approximately 0.1859 m/s. VESC comparison, gain "
            "calibration, synchronized logging, signed forward speed, powered remote-control testing, "
            "and sensor fusion were not completed in this reporting week."
        ),
        section("1", "Weekly contribution"),
        P(
            "The work advanced from sensor and transform verification to a reusable real-time motion "
            "interface. Table 1 distinguishes the implemented estimator from later comparison and "
            "fusion tasks."
        ),
        P("<b>Table 1:</b> Evidence and scope of the 15 October results.", caption),
        booktabs(
            [
                ["Contribution", "Evidence", "Scope"],
                ["Cartographer pose", "Continuously updated map-to-base_link transform", "Completed"],
                ["Motion-state node", "Five ROS 2 topics for velocity and orientation", "Completed"],
                ["Manual validation", "Slow and faster translations up to about 0.1859 m/s", "Functional test"],
                ["VESC comparison/fusion", "Proposed as the next experiment", "Not completed"],
            ],
            [43 * mm, 82 * mm, 36 * mm],
        ),
        PageBreak(),
        section("2", "System configuration and estimator interface"),
        P(
            "After the vehicle was powered on, USB identity was verified before launching the sensor "
            "stack. Hokuyo LiDAR data were available at approximately 10 Hz and the VESC IMU stream at "
            "approximately 50 Hz. Static base_link-to-laser and base_link-to-imu transforms were "
            "present. Cartographer then provided the map-to-base_link pose used by the estimator."
        ),
        Image(str(FIG / "cartographer_estimator_architecture.png"), width=155 * mm, height=63.0 * mm),
        P(
            "<b>Figure 1:</b> Cartographer-based motion-estimation architecture completed during the "
            "week. All outputs shown at right were verified in ROS 2.", caption
        ),
        P("<b>Table 2:</b> Real-time Cartographer motion interface on 15 October.", caption),
        booktabs(
            [
                ["Topic", "Physical quantity", "Status"],
                ["/cartographer_velocity/speed", "Speed magnitude", "Working"],
                ["/cartographer_velocity/vx", "Map-frame x velocity", "Working"],
                ["/cartographer_velocity/vy", "Map-frame y velocity", "Working"],
                ["/cartographer_velocity/movement_direction", "Direction of velocity vector", "Working"],
                ["/cartographer_velocity/heading", "Vehicle yaw from Cartographer", "Working"],
            ],
            [70 * mm, 69 * mm, 22 * mm],
        ),
        P(
            "The later /cartographer_velocity/forward_speed topic is intentionally absent from Table 2: "
            "the signed body-axis projection was added after this reporting period and is not claimed "
            "as a 15 October result."
        ),
        PageBreak(),
        section("3", "Estimation method and filter tuning"),
        subsection("3.1", "Velocity and direction from pose differences"),
        P(
            "For two Cartographer samples (x<sub>1</sub>, y<sub>1</sub>, t<sub>1</sub>) and "
            "(x<sub>2</sub>, y<sub>2</sub>, t<sub>2</sub>), map-frame velocity is estimated by finite "
            "differences:"
        ),
        P(
            "v<sub>x</sub> = (x<sub>2</sub> - x<sub>1</sub>)/(t<sub>2</sub> - t<sub>1</sub>),&nbsp;&nbsp;&nbsp; "
            "v<sub>y</sub> = (y<sub>2</sub> - y<sub>1</sub>)/(t<sub>2</sub> - t<sub>1</sub>).&nbsp;&nbsp;&nbsp; (1)",
            eq,
        ),
        P(
            "v = sqrt(v<sub>x</sub><super>2</super> + v<sub>y</sub><super>2</super>),&nbsp;&nbsp;&nbsp; "
            "phi = atan2(v<sub>y</sub>, v<sub>x</sub>).&nbsp;&nbsp;&nbsp; (2)",
            eq,
        ),
        P(
            "The Cartographer yaw provides heading theta. Movement direction phi describes the velocity "
            "vector in the map frame, whereas heading theta describes body orientation. The quantities "
            "are related during ordinary rolling but are not definitionally identical."
        ),
        subsection("3.2", "Noise and deadband selection"),
        P(
            "Stationary localization jitter initially appeared as speeds of roughly 0.010 to 0.020 m/s. "
            "A temporary 0.025 m/s deadband removed these spikes, but a direct transform check showed a "
            "real displacement of about 0.459 m over 25 s, or 0.0184 m/s. Because 0.0184 is below 0.025, "
            "that threshold also erased genuine slow motion. The retained configuration used a one-second "
            "window and a 0.005 m/s deadband."
        ),
        P("v = 0.459 m / 25 s = 0.0184 m/s.&nbsp;&nbsp;&nbsp; (3)", eq),
        P("<b>Table 3:</b> Filter evolution during the week.", caption),
        booktabs(
            [
                ["Configuration", "Observed effect", "Decision"],
                ["0.5 s; 0.010 m/s", "Stationary spikes remained", "Reject"],
                ["0.5 s; 0.025 m/s", "Stationary zero, but 0.0184 m/s suppressed", "Reject"],
                ["1.0 s; 0.005 m/s", "Retained slow motion with additional averaging", "Adopt"],
            ],
            [44 * mm, 78 * mm, 39 * mm],
        ),
        PageBreak(),
        section("4", "Manual experimental validation"),
        P(
            "Manual translation was used to test the estimator before powered operation. Speed increased "
            "during motion and returned to zero after stopping. Reported values included 0.0449, 0.0734, "
            "0.1264, and 0.1859 m/s. Predominantly straight motion produced a much larger vx component "
            "than vy. The plotted sample order is representative rather than a synchronized time axis."
        ),
        Image(str(FIG / "cartographer_manual_motion.png"), width=151 * mm, height=56.6 * mm),
        P(
            "<b>Figure 2:</b> Representative reported manual-motion values. The plot demonstrates "
            "component response and return to rest; it is not a ground-truth speed trace.", caption
        ),
        P("<b>Table 4:</b> Interpretation of the manual validation evidence.", caption),
        booktabs(
            [
                ["Observation", "Supported conclusion", "Not supported"],
                ["Speed rose and returned to zero", "Node responds to translation and stopping", "Absolute accuracy"],
                ["vx dominated during straight motion", "Map-frame decomposition is physically plausible", "Wheel-slip estimate"],
                ["Heading remained available", "Orientation output is integrated with velocity topics", "Calibrated yaw error"],
                ["Topics updated in real time", "Interface is operational", "Synchronized VESC residuals"],
            ],
            [45 * mm, 78 * mm, 38 * mm],
        ),
        section("5", "Limitations"),
        P(
            "The manual tests do not provide independent distance-time ground truth. The velocity samples "
            "therefore demonstrate functionality and qualitative consistency only. The unusual roll values "
            "seen in one transform sequence also motivate a later review of frame orientation, although yaw "
            "remained sufficiently stable for the planar test."
        ),
        PageBreak(),
        section("6", "Completed work and next steps"),
        P("<b>Table 5:</b> Project status at the end of the reporting week.", caption),
        booktabs(
            [
                ["Status", "Item"],
                ["<b>Completed</b>", "Verified LiDAR, IMU, static transforms, and Cartographer pose."],
                ["<b>Completed</b>", "Published speed, vx, vy, movement direction, and heading."],
                ["<b>Completed</b>", "Adopted a one-second window and 0.005 m/s deadband."],
                ["<b>Completed</b>", "Validated real-time response by manual translation and stopping."],
                ["<b>Pending</b>", "Implement signed body-axis forward speed."],
                ["<b>Pending</b>", "Conduct powered remote-controlled field testing."],
                ["<b>Pending</b>", "Record timestamp-aligned Cartographer and VESC streams."],
                ["<b>Pending</b>", "Calibrate VESC gain and evaluate fusion only after residual analysis."],
            ],
            [31 * mm, 130 * mm],
        ),
        section("7", "Discussion and next experiment"),
        P(
            "The main result is an operational whole-vehicle motion estimator derived from Cartographer "
            "pose rather than motor rotation. The sequence of filter tests also shows why stationary-noise "
            "suppression must be balanced against slow-motion sensitivity. The final one-second window "
            "and 0.005 m/s deadband represent an experimentally motivated compromise for this platform."
        ),
        P(
            "The next experiment should add signed forward-speed projection, drive the vehicle under "
            "remote control, and log Cartographer and VESC outputs with shared ROS timestamps. VESC sign "
            "and scale should then be calibrated using measured distance and time. Sensor fusion remains a "
            "future design decision, not a completed result of this week."
        ),
        P("Planned validation sequence", h2),
        booktabs(
            [
                ["Step", "Measurement", "Decision enabled"],
                ["1", "Signed forward-speed projection", "Separate forward and reverse motion"],
                ["2", "Powered field run", "Test estimator under actual driving"],
                ["3", "Synchronized VESC and Cartographer log", "Estimate sign, delay, and residuals"],
                ["4", "Measured-distance ground truth", "Calibrate scale before fusion"],
            ],
            [16 * mm, 78 * mm, 67 * mm],
        ),
    ]
    doc.build(story)
    return path


if __name__ == "__main__":
    make_figures()
    outputs = [build_1008(), build_1015()]
    for output in outputs:
        print(output)
