from pathlib import Path
import html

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
OUTPUT = ROOT / "weekly_personal_research_journal_yiming_lu_nov20_master_map_field_preparation.pdf"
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
    fontSize=20.5, leading=24, spaceAfter=2
)
subtitle = ParagraphStyle(
    "Subtitle", parent=body_center, fontName="TimesNRBold",
    fontSize=16.0, leading=20.0, spaceAfter=0
)
metadata = ParagraphStyle(
    "Metadata", parent=body_center, fontSize=10.7, leading=14.2, spaceAfter=0
)
abstract_head = ParagraphStyle(
    "AbstractHead", parent=body_center, fontName="TimesNRBold",
    fontSize=10.7, leading=14, spaceAfter=4
)
abstract_body = ParagraphStyle(
    "AbstractBody", parent=body, fontSize=9.7, leading=13.9,
    firstLineIndent=0, spaceAfter=3
)
h1 = ParagraphStyle(
    "H1", parent=body_noindent, fontName="TimesNRBold",
    fontSize=14.7, leading=18.0, spaceBefore=9.5, spaceAfter=5.2,
    keepWithNext=1
)
h2 = ParagraphStyle(
    "H2", parent=body_noindent, fontName="TimesNRBold",
    fontSize=11.6, leading=15.0, spaceBefore=7.0, spaceAfter=3.3,
    keepWithNext=1
)
caption = ParagraphStyle(
    "Caption", parent=body_center, fontSize=8.65, leading=11.1,
    spaceBefore=3.2, spaceAfter=5.0
)
table_cell = ParagraphStyle(
    "TableCell", parent=body_noindent, fontSize=8.45, leading=10.9,
    alignment=TA_LEFT, spaceAfter=0
)
code_style = ParagraphStyle(
    "Code", parent=body_noindent, fontName="CourierNew",
    fontSize=7.8, leading=10.0, leftIndent=0, rightIndent=0,
    spaceAfter=0
)
list_style = ParagraphStyle(
    "List", parent=body_noindent, fontSize=9.45, leading=13.4,
    leftIndent=0, spaceAfter=1.6
)


def P(text, style=body):
    return Paragraph(text, style)


def H1(number, text):
    return Paragraph(f"{number}&nbsp;&nbsp;{text}", h1)


def H2(number, text):
    return Paragraph(f"{number}&nbsp;&nbsp;{text}", h2)


def add_table(story, rows, widths, caption_text, font_size=8.45):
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
        ("TOPPADDING", (0, 0), (-1, -1), 3.8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.8),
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
    paragraph = Paragraph("<br/>".join(html.escape(line) for line in lines), code_style)
    table = Table([[paragraph]], colWidths=[CONTENT_W - 8 * mm], hAlign="CENTER")
    table.setStyle(TableStyle([
        ("BOX", (0, 0), (-1, -1), 0.55, colors.black),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    return table


def numbered(items):
    return ListFlowable(
        [ListItem(Paragraph(item, list_style), leftIndent=12) for item in items],
        bulletType="1", start="1", leftIndent=18, bulletFontName="TimesNR",
        bulletFontSize=9.4, bulletOffsetY=1.2, spaceBefore=1.5, spaceAfter=4,
    )


def architecture_figure():
    d = Drawing(CONTENT_W, 72 * mm)
    box_w = 37 * mm
    box_h = 13 * mm
    y_top = 49 * mm
    x0 = 10 * mm
    gap = 15 * mm
    top_labels = [("Current car", "LiDAR + IMU"), ("Cartographer", "mapping"), ("Master files", "PBStream / PGM / YAML")]
    for idx, (line1, line2) in enumerate(top_labels):
        x = x0 + idx * (box_w + gap)
        d.add(Rect(x, y_top, box_w, box_h, fillColor=None, strokeColor=colors.black, strokeWidth=0.7))
        d.add(String(x + box_w/2, y_top + 7.9*mm, line1, textAnchor="middle", fontName="TimesNR", fontSize=8.5))
        d.add(String(x + box_w/2, y_top + 4.1*mm, line2, textAnchor="middle", fontName="TimesNR", fontSize=8.5))
        if idx < 2:
            x1 = x + box_w + 2*mm
            x2 = x0 + (idx+1)*(box_w+gap) - 2*mm
            ym = y_top + box_h/2
            d.add(Line(x1, ym, x2, ym, strokeWidth=0.7))
            d.add(Polygon([x2,ym,x2-2.2*mm,ym+1.1*mm,x2-2.2*mm,ym-1.1*mm], fillColor=colors.black))
    bottom_y = 8 * mm
    left_x = 15 * mm
    center_x = 64 * mm
    right_x = 113 * mm
    for x, line1, line2 in [
        (left_x, "Car A", "localization"),
        (left_x, "Car B", "localization"),
    ]:
        pass
    d.add(Rect(left_x, bottom_y + 15*mm, box_w, box_h, fillColor=None, strokeWidth=0.7))
    d.add(String(left_x+box_w/2, bottom_y+22.9*mm, "Car A", textAnchor="middle", fontName="TimesNR", fontSize=8.5))
    d.add(String(left_x+box_w/2, bottom_y+19.1*mm, "localization", textAnchor="middle", fontName="TimesNR", fontSize=8.5))
    d.add(Rect(left_x, bottom_y, box_w, box_h, fillColor=None, strokeWidth=0.7))
    d.add(String(left_x+box_w/2, bottom_y+7.9*mm, "Car B", textAnchor="middle", fontName="TimesNR", fontSize=8.5))
    d.add(String(left_x+box_w/2, bottom_y+4.1*mm, "localization", textAnchor="middle", fontName="TimesNR", fontSize=8.5))
    d.add(Rect(center_x, bottom_y+7.5*mm, box_w, box_h, fillColor=None, strokeWidth=0.7))
    d.add(String(center_x+box_w/2, bottom_y+15.4*mm, "Same global", textAnchor="middle", fontName="TimesNR", fontSize=8.5))
    d.add(String(center_x+box_w/2, bottom_y+11.6*mm, "master map", textAnchor="middle", fontName="TimesNR", fontSize=8.5))
    d.add(Rect(right_x, bottom_y+7.5*mm, box_w, box_h, fillColor=None, strokeWidth=0.7))
    d.add(String(right_x+box_w/2, bottom_y+15.4*mm, "Shared", textAnchor="middle", fontName="TimesNR", fontSize=8.5))
    d.add(String(right_x+box_w/2, bottom_y+11.6*mm, "two-car state", textAnchor="middle", fontName="TimesNR", fontSize=8.5))
    for start_y in [bottom_y+21.5*mm, bottom_y+6.5*mm]:
        d.add(Line(left_x+box_w, start_y, center_x, bottom_y+14*mm, strokeWidth=0.7))
    d.add(Line(center_x+box_w, bottom_y+14*mm, right_x, bottom_y+14*mm, strokeWidth=0.7))
    d.add(Polygon([right_x,bottom_y+14*mm,right_x-2.2*mm,bottom_y+15.1*mm,right_x-2.2*mm,bottom_y+12.9*mm], fillColor=colors.black))
    return d


class JournalTemplate(BaseDocTemplate):
    def __init__(self, filename):
        super().__init__(
            filename, pagesize=A4, leftMargin=LEFT, rightMargin=RIGHT,
            topMargin=TOP, bottomMargin=BOTTOM,
            title="Master-Map Preparation and Field Mapping Validation",
            author="Yiming Lu",
            subject="F1TENTH weekly research journal, 20 November 2026",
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
    Paragraph("Master-Map Preparation<br/>and Field Mapping Validation", subtitle),
    Spacer(1, 11*mm),
    Paragraph("Yiming Lu", metadata),
    Spacer(1, 2.5*mm),
    Paragraph("F1TENTH Autonomous Vehicle Project", metadata),
    Spacer(1, 5.5*mm),
    Paragraph("20 November 2026", metadata),
    Spacer(1, 8.2*mm),
    Paragraph("Abstract", abstract_head),
    P(
        "This week moved the two-vehicle localization project from architecture planning into "
        "master-map preparation. The current F1TENTH vehicle was verified from USB device detection "
        "through LiDAR and IMU publication, static sensor transforms, Cartographer trajectory "
        "creation, live <font name='CourierNew'>map</font> to <font name='CourierNew'>base_link</font>, "
        "and occupancy-grid output. LiDAR and IMU operated at approximately 10 Hz and 50 Hz, "
        "respectively. A test occupancy map confirmed that the complete mapping pipeline was "
        "operational, but it is not the final field master map. A field-safe checkpoint and final-save "
        "procedure was defined for <font name='CourierNew'>lab_master.pbstream</font>, "
        "<font name='CourierNew'>lab_master.pgm</font>, and "
        "<font name='CourierNew'>lab_master.yaml</font>. The final field mapping run, "
        "localization-only restart, second-vehicle deployment, and shared "
        "<font name='CourierNew'>VehicleState</font> layer remain pending.",
        abstract_body,
    ),
    H1("1", "Weekly contribution"),
    P(
        "The work focused on validating the prerequisite chain for creation of one master "
        "Cartographer map that can later provide a common global frame for two vehicles."
    ),
]

add_table(
    story,
    [
        ["Contribution", "Evidence", "Scope"],
        ["Hardware readiness", "LiDAR and VESC detected; required ROS 2 nodes launched.", "Completed"],
        ["Sensor publication", "LiDAR approximately 10 Hz; IMU approximately 50 Hz.", "Completed"],
        ["Cartographer chain", "Sensor subscriptions, trajectory, submap, services, and live pose available.", "Completed"],
        ["Occupancy-grid test", "0.05 m resolution test map generated.", "Pipeline validation"],
        ["Final master map", "Clean field run and final files not yet collected.", "Pending"],
        ["Two-vehicle localization", "Common-map architecture defined; second vehicle not yet tested.", "Planning"],
    ],
    [39*mm, 84*mm, 31*mm],
    "Evidence and scope of the 20 November results.",
    8.05,
)

story += [
    PageBreak(),
    H1("2", "Master-map strategy"),
    P(
        "The two-car design was simplified by selecting one vehicle to construct a high-quality "
        "reference map first. Both vehicles will later localize inside the same saved Cartographer "
        "map instead of independently defining different global origins. The fixed PBStream becomes "
        "the authoritative source for the common <font name='CourierNew'>map</font> frame."
    ),
    architecture_figure(),
    P("<b>Figure 1:</b> One saved master map provides a common global reference for both vehicles.", caption),
    H1("3", "Pre-mapping hardware verification"),
    P(
        "The device and bringup checks were completed before interpreting Cartographer behavior. "
        "The Hokuyo LiDAR was recognized as <font name='CourierNew'>/dev/ttyACM0</font>. After power "
        "and USB verification, the VESC was recognized as <font name='CourierNew'>/dev/ttyACM1</font>. "
        "The robot bringup launched the four required nodes."
    ),
]

add_table(
    story,
    [
        ["Check", "Observed result", "Interpretation"],
        ["Hokuyo serial device", "<font name='CourierNew'>/dev/ttyACM0</font>", "LiDAR detected"],
        ["VESC serial device", "<font name='CourierNew'>/dev/ttyACM1</font>", "VESC detected"],
        ["LiDAR publication", "approximately 10 Hz", "Scan stream available"],
        ["IMU publication", "approximately 50 Hz", "Inertial stream available"],
        ["Bringup nodes", "<font name='CourierNew'>/urg_node</font>, <font name='CourierNew'>/vesc_driver_node</font>, sensor TF nodes", "Sensor chain active"],
    ],
    [42*mm, 72*mm, 40*mm],
    "Pre-mapping hardware and sensor checks.",
    8.15,
)

story += [
    code_block([
        "$ ls -l /dev/serial/by-id/",
        "$ ros2 node list",
        "$ ros2 topic hz /scan",
        "$ ros2 topic hz /sensors/imu/raw",
    ]),
    PageBreak(),
    H1("4", "Transform and Cartographer validation"),
    H2("4.1", "Static sensor transforms"),
    P(
        "The sensor mounting transforms were checked before mapping. Both rotations were "
        "approximately identity, while the translations matched the current mounting geometry."
    ),
]

add_table(
    story,
    [
        ["Transform", "Translation (m)", "Rotation"],
        ["<font name='CourierNew'>base_link -> laser</font>", "[0.110, 0.000, 0.120]", "RPY approximately [0, 0, 0]"],
        ["<font name='CourierNew'>base_link -> imu</font>", "[-0.100, 0.000, 0.120]", "RPY approximately [0, 0, 0]"],
    ],
    [46*mm, 69*mm, 39*mm],
    "Verified static transforms relative to base_link.",
    8.4,
)

story += [
    H2("4.2", "Cartographer inputs and state services"),
    P(
        "Cartographer subscribed to both required sensor streams and exposed the state-management "
        "services needed for map saving. Trajectory 0 was created, submap 0 was updating, and one "
        "observation reported submap version 41 with "
        "<font name='CourierNew'>is_frozen: false</font>."
    ),
]

add_table(
    story,
    [
        ["Item", "Evidence", "Status"],
        ["LiDAR input", "<font name='CourierNew'>/scan</font> subscriber present", "Confirmed"],
        ["IMU input", "<font name='CourierNew'>/sensors/imu/raw</font> subscriber present", "Confirmed"],
        ["Trajectory service", "<font name='CourierNew'>/finish_trajectory</font> present", "Confirmed"],
        ["State service", "<font name='CourierNew'>/write_state</font> present", "Confirmed"],
        ["Active submap", "trajectory 0, submap 0, version 41, not frozen", "Updating"],
    ],
    [43*mm, 80*mm, 31*mm],
    "Cartographer readiness checks.",
    8.25,
)

story += [
    H2("4.3", "Live vehicle pose"),
    P(
        "The dynamic transform <font name='CourierNew'>map -> base_link</font> was available. While "
        "the vehicle was stationary, x varied approximately from 0.084 to 0.092 m, y from -0.010 to "
        "-0.003 m, and z remained near -0.118 m. Yaw stayed close to 0 deg. These small stationary "
        "fluctuations are consistent with scan matching and sensor noise; they confirm availability "
        "of the pose output but do not constitute external ground-truth accuracy validation."
    ),
    code_block([
        "$ ros2 node info /cartographer_node",
        "$ ros2 topic echo /submap_list --once",
        "$ ros2 service call /get_trajectory_states",
        "  cartographer_ros_msgs/srv/GetTrajectoryStates",
    ]),
    PageBreak(),
    H1("5", "Map generation and field preparation"),
    H2("5.1", "Occupancy-grid verification"),
    P(
        "The Cartographer occupancy-grid output was verified through "
        "<font name='CourierNew'>/map</font>. A test map was generated successfully with 0.05 m "
        "resolution, width 95 cells, height 181 cells, and origin approximately (-1.40, -4.30). "
        "This laboratory product validates the pipeline only and must not be reused as the final "
        "field master map."
    ),
]

add_table(
    story,
    [
        ["Quantity", "Observed value", "Interpretation"],
        ["Resolution", "0.05 m/cell", "Required output scale available"],
        ["Width", "95 cells", "Test-map extent"],
        ["Height", "181 cells", "Test-map extent"],
        ["Origin", "x = -1.40, y = -4.30", "Test-session coordinate origin"],
        ["Role", "Laboratory pipeline test", "Not the final master map"],
    ],
    [46*mm, 49*mm, 59*mm],
    "Observed occupancy-grid metadata.",
    8.25,
)

story += [
    H2("5.2", "RViz and terminal-only fallback"),
    P(
        "RViz was used once to inspect the map and LaserScan overlay. Because RViz may not always be "
        "available at the field, a terminal-only fallback was also defined. During mapping, "
        "<font name='CourierNew'>/submap_list</font> and "
        "<font name='CourierNew'>map -> base_link</font> can be monitored, and unfinished checkpoints "
        "may be written with <font name='CourierNew'>include_unfinished_submaps: true</font>."
    ),
    code_block([
        "$ ros2 service call /write_state \\",
        "  cartographer_ros_msgs/srv/WriteState \\",
        "  \"{filename: '/home/chanky/lab_checkpoint.pbstream',",
        "    include_unfinished_submaps: true}\"",
    ]),
    H2("5.3", "Planned field mapping procedure"),
    numbered([
        "Start a fresh Cartographer session at the test site so laboratory data are excluded.",
        "Move the vehicle manually and slowly through all important regions while keeping the LiDAR exposed to stable fixed geometry.",
        "Revisit observed areas and return near the start where possible to support loop closure.",
        "Do not run Pure Pursuit or autonomous driving during map creation.",
        "After coverage is complete, verify the trajectory ID, finish the trajectory, and write the final state.",
    ]),
    PageBreak(),
    H1("6", "Results and master-map save workflow"),
    P(
        "The current vehicle demonstrated the complete prerequisite chain for master-map creation: "
        "USB detection, driver launch, LiDAR and IMU publication, static transforms, Cartographer "
        "subscriptions, trajectory and submap creation, live vehicle pose, and occupancy-map "
        "publication. It is therefore technically capable of creating the PBStream/PGM/YAML set "
        "required for the future shared-map architecture."
    ),
]

add_table(
    story,
    [
        ["Artifact", "Role", "Current status"],
        ["<font name='CourierNew'>/home/chanky/lab_master.pbstream</font>", "Authoritative Cartographer state", "Pending field run"],
        ["<font name='CourierNew'>/home/chanky/lab_master.pgm</font>", "Occupancy-grid image", "Pending conversion"],
        ["<font name='CourierNew'>/home/chanky/lab_master.yaml</font>", "Map metadata and origin", "Pending conversion"],
    ],
    [61*mm, 63*mm, 30*mm],
    "Target master-map artifacts.",
    7.85,
)

story += [
    P(
        "The master-map origin does not need to be manually chosen by both cars. Once the final "
        "PBStream is fixed, that Cartographer map frame becomes the common reference. RViz is useful "
        "for identifying doubled walls or distortion, but saving Cartographer state does not depend "
        "on RViz."
    ),
    H2("6.1", "Final save sequence"),
    code_block([
        "$ ros2 service call /get_trajectory_states \\",
        "  cartographer_ros_msgs/srv/GetTrajectoryStates",
        "$ ros2 service call /finish_trajectory \\",
        "  cartographer_ros_msgs/srv/FinishTrajectory \\",
        "  \"{trajectory_id: 0}\"",
        "$ ros2 service call /write_state \\",
        "  cartographer_ros_msgs/srv/WriteState \\",
        "  \"{filename: '/home/chanky/lab_master.pbstream',",
        "    include_unfinished_submaps: false}\"",
    ]),
]

add_table(
    story,
    [
        ["Status", "Item"],
        ["<b>Completed</b>", "Verified the complete sensing, transform, Cartographer, live-pose, and occupancy-grid chain."],
        ["<b>Completed</b>", "Defined field checkpoint and final-save procedures."],
        ["<b>Completed</b>", "Established one-master-map architecture for the future two-car system."],
        ["<b>Pending</b>", "Create a clean field master map from a fresh trajectory."],
        ["<b>Pending</b>", "Convert the exact PBStream to PGM/YAML and inspect map quality."],
        ["<b>Pending</b>", "Restart in localization mode and recover pose in the saved map."],
        ["<b>Pending</b>", "Deploy the same master-map package to the second vehicle."],
        ["<b>Pending</b>", "Implement the shared VehicleState layer."],
    ],
    [30*mm, 124*mm],
    "Completed work and remaining validation.",
    8.35,
)

story += [
    PageBreak(),
    H1("7", "Acceptance criteria and next steps"),
    P(
        "The next milestone is a complete field mapping and restart validation. The master map "
        "should be accepted only if all conditions below are satisfied."
    ),
]

add_table(
    story,
    [
        ["Step", "Criterion", "Decision"],
        ["1", "LiDAR remains near 10 Hz and IMU near 50 Hz.", "Sensor readiness"],
        ["2", "<font name='CourierNew'>map -> base_link</font> remains available over the route.", "Pose continuity"],
        ["3", "Submaps update without an unexpected trajectory reset.", "Mapping stability"],
        ["4", "Saved PBStream converts successfully to PGM/YAML.", "Artifact integrity"],
        ["5", "Map covers every region required by both vehicles.", "Spatial completeness"],
        ["6", "No duplicated walls, discontinuities, large distortion, or incorrect loop closure.", "Map quality"],
        ["7", "A fresh localization session returns the vehicle consistently to the saved map.", "Reusability"],
    ],
    [14*mm, 102*mm, 38*mm],
    "Planned master-map acceptance criteria.",
    8.1,
)

story += [
    P(
        "After the localization-only restart succeeds, the same master-map package can be prepared "
        "for the second vehicle. The shared state interface should then publish x, y, yaw, velocity, "
        "timestamp, and uncertainty in the common global frame, even if the two vehicles use "
        "different internal speed-estimation methods."
    ),
    H1("8", "Summary"),
    P(
        "This week moved the two-car localization project from architecture planning into master-map "
        "preparation. The current F1TENTH vehicle was verified from the hardware layer through "
        "Cartographer and occupancy-map output, and a field-safe save/checkpoint workflow was "
        "established. The preliminary laboratory map is evidence that the pipeline works, not the "
        "final shared reference. The next milestone is to create and validate the final "
        "<font name='CourierNew'>lab_master.pbstream</font>/PGM/YAML set at the actual site and then "
        "demonstrate stable localization against it after a fresh restart."
    ),
]

doc = JournalTemplate(str(OUTPUT))
doc.build(story)
print(OUTPUT)

