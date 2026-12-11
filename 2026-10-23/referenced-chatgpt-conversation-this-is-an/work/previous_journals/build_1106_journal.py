from pathlib import Path
import shutil

from PIL import Image as PILImage
from PIL import ImageDraw, ImageFont
from reportlab.lib.units import mm
from reportlab.platypus import Image, PageBreak, Spacer

from build_previous_journals import (
    ROOT,
    FIG,
    P,
    abstract_head,
    booktabs,
    caption,
    center,
    h2,
    make_doc,
    section,
    subsection,
    subtitle,
    title,
)


OUT = ROOT / "outputs" / "11-5"


def centered_text(draw, box, text, font, spacing=6, fill="black"):
    left, top, right, bottom = box
    bounds = draw.multiline_textbbox((0, 0), text, font=font, spacing=spacing, align="center")
    width = bounds[2] - bounds[0]
    height = bounds[3] - bounds[1]
    draw.multiline_text(
        ((left + right - width) / 2, (top + bottom - height) / 2),
        text,
        font=font,
        fill=fill,
        spacing=spacing,
        align="center",
    )


def draw_box(draw, coords, text, font, fill=(241, 241, 241)):
    draw.rectangle(coords, fill=fill, outline="black", width=3)
    centered_text(draw, coords, text, font)


def draw_arrow(draw, start, end, fill="black", width=3):
    draw.line([start, end], fill=fill, width=width)
    x2, y2 = end
    x1, y1 = start
    dx, dy = x2 - x1, y2 - y1
    length = max((dx * dx + dy * dy) ** 0.5, 1)
    ux, uy = dx / length, dy / length
    px, py = -uy, ux
    back = (x2 - 18 * ux, y2 - 18 * uy)
    draw.polygon(
        [
            (x2, y2),
            (back[0] + 8 * px, back[1] + 8 * py),
            (back[0] - 8 * px, back[1] - 8 * py),
        ],
        fill=fill,
    )


def make_figures():
    FIG.mkdir(parents=True, exist_ok=True)
    regular = ImageFont.truetype(r"C:\Windows\Fonts\times.ttf", 26)
    small = ImageFont.truetype(r"C:\Windows\Fonts\times.ttf", 22)
    tiny = ImageFont.truetype(r"C:\Windows\Fonts\times.ttf", 19)
    bold = ImageFont.truetype(r"C:\Windows\Fonts\timesbd.ttf", 30)

    # Full safe-debug data path.
    image = PILImage.new("RGB", (1800, 760), "white")
    draw = ImageDraw.Draw(image)
    centered_text(draw, (0, 10, 1800, 90), "Safe centerline-debugging data path", bold)

    draw_box(draw, (40, 135, 330, 270), "Hokuyo LiDAR\n/scan ~9.97 Hz", small)
    draw_box(draw, (40, 365, 330, 500), "VESC IMU\n/raw ~49.99 Hz", small)
    draw_box(draw, (455, 225, 790, 420), "Cartographer\nmap -> base_link", small)
    draw_box(draw, (925, 120, 1250, 275), "Saved map\nPGM/YAML", small)
    draw_box(draw, (925, 380, 1250, 535), "Centerline CSV\n500 waypoints", small)
    draw_box(draw, (1390, 240, 1740, 430), "Pure Pursuit\n/debug_ackermann_cmd", small)

    draw_arrow(draw, (340, 205), (445, 285))
    draw_arrow(draw, (340, 430), (445, 365))
    draw_arrow(draw, (800, 322), (1380, 322))
    draw_arrow(draw, (1085, 285), (1085, 370))
    draw_arrow(draw, (1260, 457), (1380, 375))
    centered_text(draw, (305, 570, 1495, 720), "Motor actuation disabled during debugging; control output remapped to a debug topic", regular)
    image.save(FIG / "centerline_debug_data_path_1106.png", dpi=(220, 220))

    # Map-coordinate mismatch plot.
    image = PILImage.new("RGB", (1500, 980), "white")
    draw = ImageDraw.Draw(image)
    centered_text(draw, (0, 5, 1500, 80), "Live-map bounds and incompatible old centerline", bold)
    plot = (180, 110, 1370, 825)
    x_min, x_max = -5.0, 6.0
    y_min, y_max = -6.5, 10.5

    def xy(x, y):
        px = plot[0] + (x - x_min) / (x_max - x_min) * (plot[2] - plot[0])
        py = plot[3] - (y - y_min) / (y_max - y_min) * (plot[3] - plot[1])
        return px, py

    draw.rectangle(plot, outline="black", width=3)
    for x in range(-4, 7, 2):
        px, _ = xy(x, 0)
        draw.line([(px, plot[1]), (px, plot[3])], fill=(225, 225, 225), width=2)
        draw.text((px - 12, plot[3] + 12), str(x), font=tiny, fill="black")
    for y in range(-6, 11, 2):
        _, py = xy(0, y)
        draw.line([(plot[0], py), (plot[2], py)], fill=(225, 225, 225), width=2)
        draw.text((plot[0] - 48, py - 12), str(y), font=tiny, fill="black")

    live_a = xy(-1.75, -4.55)
    live_b = xy(3.85, 4.75)
    draw.rectangle((live_a[0], live_b[1], live_b[0], live_a[1]), outline="black", width=5)
    draw.text((live_a[0] + 12, live_b[1] + 10), "Live Cartographer map", font=small, fill="black")

    vehicle = xy(0.09, -0.01)
    target = xy(3.13, 8.71)
    old_start = xy(2.95, 9.01)
    draw.ellipse((vehicle[0] - 10, vehicle[1] - 10, vehicle[0] + 10, vehicle[1] + 10), fill="black")
    draw.text((vehicle[0] + 15, vehicle[1] + 8), "vehicle (0.09, -0.01)", font=small, fill="black")
    draw_arrow(draw, vehicle, target, fill=(85, 85, 85), width=4)
    draw.rectangle((target[0] - 10, target[1] - 10, target[0] + 10, target[1] + 10), outline="black", width=4)
    draw.text((target[0] + 15, target[1] - 40), "Pure Pursuit target (3.13, 8.71)", font=small, fill="black")
    draw.polygon([(old_start[0], old_start[1] - 12), (old_start[0] - 12, old_start[1] + 10), (old_start[0] + 12, old_start[1] + 10)], outline="black", fill="white")
    draw.text((old_start[0] - 330, old_start[1] - 65), "old centerline start (2.95, 9.01)", font=small, fill="black")
    draw.text((680, 910), "x [m]", font=small, fill="black")
    draw.text((40, 450), "y [m]", font=small, fill="black")
    image.save(FIG / "map_coordinate_mismatch_1106.png", dpi=(220, 220))

    # Same-session workflow.
    image = PILImage.new("RGB", (1800, 620), "white")
    draw = ImageDraw.Draw(image)
    centered_text(draw, (0, 10, 1800, 90), "Required same-session map and centerline workflow", bold)
    boxes = [
        (30, 205, 315, 385, "Closed-track\nmapping run"),
        (385, 205, 690, 385, "Finish trajectory\nwrite new PBStream"),
        (760, 205, 1060, 385, "Convert same PBStream\nto PGM/YAML"),
        (1130, 205, 1435, 385, "Generate centerline\ntrack-specific CSV"),
        (1505, 205, 1780, 385, "Localize with same state\nand test safely"),
    ]
    for left, top, right, bottom, text in boxes:
        draw_box(draw, (left, top, right, bottom), text, small)
    for first, second in zip(boxes, boxes[1:]):
        draw_arrow(draw, (first[2] + 10, 295), (second[0] - 10, 295))
    centered_text(draw, (220, 440, 1580, 580), "All localization and planning products share one map origin and coordinate system", regular)
    image.save(FIG / "same_session_map_workflow_1106.png", dpi=(220, 220))


def title_block():
    return [
        Spacer(1, 5 * mm),
        P("Weekly Research Journal", title),
        P("Centerline Debugging and Map Coordinate Alignment", subtitle),
        P("Yiming Lu", center),
        P("F1TENTH Autonomous Vehicle Project", center),
        Spacer(1, 3),
        P("6 November 2026", center),
        Spacer(1, 9),
        P("Abstract", abstract_head),
    ]


def build():
    make_figures()
    OUT.mkdir(parents=True, exist_ok=True)
    out_fig = OUT / "figures"
    out_fig.mkdir(parents=True, exist_ok=True)
    for name in (
        "centerline_debug_data_path_1106.png",
        "map_coordinate_mismatch_1106.png",
        "same_session_map_workflow_1106.png",
    ):
        shutil.copy2(FIG / name, out_fig / name)

    output = OUT / "F1TENTH_Research_Journal_Yiming_Lu_2026-11-06.pdf"
    doc = make_doc(
        output,
        "Centerline Debugging and Map Coordinate Alignment",
        "F1TENTH Cartographer centerline and Pure Pursuit debugging",
    )

    story = title_block()
    story += [
        P(
            "This week recovered the centerline-generation and localization pipeline, identified why "
            "the previous real-car centerline did not align with the vehicle pose, and validated a "
            "repeatable map-saving procedure. A NumPy 2.2.6 and OpenCV ABI conflict was bypassed without "
            "modifying the global environment, after which the generator produced 500 valid waypoints. "
            "The VESC driver was found commented out of the active launch description; restoring it "
            "returned IMU publication to approximately 49.99 Hz, preserved LiDAR at approximately "
            "9.97 Hz, and restored Cartographer map-to-base_link. Pure Pursuit then ran, but selected a "
            "target outside the live map and saturated steering because the old centerline and live "
            "localization used different map origins. A same-session PBStream-to-map workflow was "
            "validated. Closed-track remapping and supervised real-car Pure Pursuit validation remain "
            "pending."
        ),
        section("1", "Weekly contribution"),
        P(
            "The investigation was staged from the first failing component toward downstream control. "
            "Motor actuation remained disabled and the Ackermann command was remapped to a debug topic. "
            "Table 1 distinguishes recovered software functions from the remaining closed-track test."
        ),
        P("<b>Table 1:</b> Evidence and scope of the 6 November results.", caption),
        booktabs(
            [
                ["Contribution", "Evidence", "Scope"],
                ["Centerline generator", "Compatibility workaround; 500 points and 501 CSV lines", "Completed"],
                ["Localization chain", "IMU 49.99 Hz, LiDAR 9.97 Hz, map-to-base_link restored", "Completed"],
                ["Root-cause analysis", "Old centerline outside live-map coordinate range", "Completed"],
                ["Final vehicle validation", "Same-session closed-track products not yet collected", "Pending"],
            ],
            [43 * mm, 82 * mm, 36 * mm],
        ),
        PageBreak(),
        section("2", "Debugging strategy and centerline recovery"),
        P(
            "The generator, waypoint file, Pure Pursuit input, Cartographer transform, and sensor inputs "
            "were checked in that order. This isolated each blocking condition before interpreting "
            "downstream behavior."
        ),
        Image(str(FIG / "centerline_debug_data_path_1106.png"), width=155 * mm, height=65.4 * mm),
        P(
            "<b>Figure 1:</b> Safe debugging path. Pure Pursuit used the restored vehicle pose and the "
            "saved-map centerline, but its output was redirected to /debug_ackermann_cmd.", caption
        ),
        subsection("2.1", "NumPy and OpenCV compatibility"),
        P(
            "The centerline node failed at import cv2 because user-site NumPy 2.2.6 was incompatible "
            "with the ABI used by the system OpenCV installation. The errors were _ARRAY_API not found "
            "and numpy.core.multiarray failed to import. Rather than downgrading NumPy globally and "
            "risking the Open3D/ZED environment, user-site packages were disabled only for this command. "
            "The system pair, NumPy 1.21.5 and OpenCV 4.5.4, imported successfully."
        ),
        P("<b>Table 2:</b> Centerline-generator recovery evidence.", caption),
        booktabs(
            [
                ["Check", "Observed result", "Conclusion"],
                ["Default Python environment", "NumPy 2.2.6; OpenCV import failure", "ABI mismatch"],
                ["PYTHONNOUSERSITE=1", "NumPy 1.21.5; OpenCV 4.5.4", "Compatible system pair"],
                ["Generator output", "500 numeric waypoints; 501 CSV lines", "Generation completed"],
                ["Pure Pursuit load", "Loaded all 500 waypoints", "CSV path and format valid"],
            ],
            [48 * mm, 66 * mm, 47 * mm],
        ),
        PageBreak(),
        section("3", "Restoring sensors and localization"),
        subsection("3.1", "Missing IMU publisher"),
        P(
            "Cartographer subscribed to /sensors/imu/raw, but the topic had zero publishers even though "
            "the VESC device was present at /dev/ttyACM1. Inspection showed that the VESC node was "
            "defined in robot.launch.py but commented out of the returned LaunchDescription. Enabling "
            "the node and rebuilding my_robot_bringup restored the publisher."
        ),
        P("<b>Table 3:</b> Localization-chain recovery measurements.", caption),
        booktabs(
            [
                ["Stage", "Evidence", "Interpretation"],
                ["Before launch fix", "IMU publisher count 0; Cartographer subscription count 1", "Input absent"],
                ["After launch fix", "VESC firmware 6.6 connected", "Driver operating"],
                ["IMU stream", "approximately 49.99 Hz", "Recovered"],
                ["LiDAR stream", "approximately 9.97 Hz", "Stable"],
                ["Cartographer pose", "Translation [0.095, -0.002, -0.115]", "map-to-base_link available"],
                ["Cartographer RPY", "[0.972, -2.613, -0.194] degrees", "Orientation available"],
            ],
            [43 * mm, 73 * mm, 45 * mm],
        ),
        subsection("3.2", "Pure Pursuit entered the control loop"),
        P(
            "With both sensors available, Cartographer created a valid trajectory and Pure Pursuit "
            "entered its normal loop. This confirmed that the chain from sensors to vehicle pose to "
            "waypoint processing was operational. The resulting command was still withheld from the "
            "vehicle because its target selection was physically implausible."
        ),
        P("<b>Table 4:</b> Safe-debug Pure Pursuit snapshot.", caption),
        booktabs(
            [
                ["Quantity", "Observed value", "Immediate interpretation"],
                ["Vehicle pose", "(0.09, -0.01), yaw 0.00", "Near live-map origin"],
                ["Target", "index 15 at (3.13, 8.71)", "Unrealistically distant"],
                ["Steering", "0.450", "Saturated at configured limit"],
                ["Speed command", "0.70", "Debug output only; not actuated"],
            ],
            [40 * mm, 52 * mm, 69 * mm],
        ),
        PageBreak(),
        section("4", "Map-coordinate mismatch"),
        P(
            "The live Cartographer map covered approximately x = -1.75 to 3.85 m and y = -4.55 to "
            "4.75 m. The old centerline began near (2.95, 9.01), outside this live-map range. Thus, two "
            "datasets named map were not geometrically interchangeable: their coordinate origins came "
            "from different mapping sessions."
        ),
        Image(str(FIG / "map_coordinate_mismatch_1106.png"), width=126 * mm, height=82.3 * mm),
        P(
            "<b>Figure 2:</b> Coordinate evidence for the Pure Pursuit failure. The vehicle lies inside "
            "the live map, while the old centerline start and selected target lie beyond its y-extent. "
            "This explains the distant target and saturated steering.", caption
        ),
        P("<b>Table 5:</b> Map and PBStream cross-check.", caption),
        booktabs(
            [
                ["Source", "Origin [m]", "Image size", "Assessment"],
                ["22 Oct my_map.pgm", "(-3.73, -4.84)", "317 x 433", "Original centerline map"],
                ["my_map.pbstream conversion", "(-4.40, -6.03)", "188 x 194", "Does not reproduce map"],
                ["map.pbstream conversion", "(-2.35, -2.10)", "145 x 157", "Does not reproduce map"],
                ["New laboratory map", "(-2.05, -4.55)", "119 x 195", "Valid save; not a closed track"],
            ],
            [47 * mm, 37 * mm, 30 * mm, 47 * mm],
        ),
        PageBreak(),
        section("5", "Validated same-session map workflow"),
        P(
            "The active trajectory was finished, written to track_20261105.pbstream, and converted from "
            "that exact state into PGM/YAML at 0.05 m resolution. This validates the persistence "
            "procedure needed to keep localization and planning in one coordinate system."
        ),
        Image(str(FIG / "same_session_map_workflow_1106.png"), width=155 * mm, height=53.4 * mm),
        P(
            "<b>Figure 3:</b> Required workflow for the next closed-track test. Reusing a map or waypoint "
            "file from another mapping session is excluded by construction.", caption
        ),
        P("<b>Table 6:</b> Reproducibility record for the validated save sequence.", caption),
        booktabs(
            [
                ["Operation", "Artifact or setting", "Status"],
                ["Finish trajectory", "trajectory_id = 0", "Validated"],
                ["Write state", "track_20261105.pbstream", "Validated"],
                ["Convert state", "PGM/YAML from the same PBStream", "Validated"],
                ["Map resolution", "0.05 m", "Recorded"],
                ["Laboratory centerline", "Extraction failed because environment was not a closed loop", "Expected limitation"],
            ],
            [43 * mm, 82 * mm, 36 * mm],
        ),
        subsection("5.1", "Interpretation"),
        P(
            "The laboratory centerline extraction failure is not a new software defect: the algorithm "
            "expects a closed race-track geometry. The save-and-convert chain is nevertheless useful "
            "evidence because it confirms that a future track-specific PBStream, map, and centerline can "
            "be generated from one session."
        ),
        PageBreak(),
        section("6", "Completed work and open work"),
        P("<b>Table 7:</b> Project status at the end of the reporting week.", caption),
        booktabs(
            [
                ["Status", "Item"],
                ["<b>Completed</b>", "Reproduced and bypassed the NumPy/OpenCV compatibility failure."],
                ["<b>Completed</b>", "Generated and loaded 500 centerline waypoints from the old map."],
                ["<b>Completed</b>", "Restored VESC IMU, LiDAR, and Cartographer map-to-base_link."],
                ["<b>Completed</b>", "Identified map-origin mismatch as the centerline-alignment cause."],
                ["<b>Completed</b>", "Validated finish_trajectory, write_state, and PBStream conversion."],
                ["<b>Pending</b>", "Create a same-session closed-track PBStream, PGM/YAML, and centerline."],
                ["<b>Pending</b>", "Localize using the matching saved state."],
                ["<b>Pending</b>", "Verify nearby targets and non-saturated steering in debug mode."],
                ["<b>Pending</b>", "Perform supervised real-car Pure Pursuit validation."],
            ],
            [31 * mm, 130 * mm],
        ),
        section("7", "Discussion and next experiment"),
        P(
            "The main software failures are resolved, but the old centerline is not valid for the live "
            "localization state. The important result is therefore both corrective and procedural: map "
            "origin is part of the experimental state, and matching filenames or frame names do not prove "
            "coordinate compatibility."
        ),
        P(
            "The next experiment should perform one closed-track mapping run, save the PBStream and "
            "PGM/YAML from that session, generate a track-specific centerline, and localize against the "
            "same state. Pure Pursuit should first remain on /debug_ackermann_cmd until target points stay "
            "near the vehicle around the full loop and steering no longer saturates. Only then should "
            "supervised actuation resume."
        ),
        P("Closed-track validation sequence", h2),
        booktabs(
            [
                ["Step", "Measurement", "Decision enabled"],
                ["1", "Verify LiDAR, IMU, and map-to-base_link", "Confirm localization readiness"],
                ["2", "Save same-session PBStream and PGM/YAML", "Lock coordinate origin"],
                ["3", "Generate track-specific 500-point centerline", "Create compatible waypoints"],
                ["4", "Run Pure Pursuit on debug command topic", "Check targets and steering"],
                ["5", "Supervised low-speed vehicle test", "Complete real-car validation"],
            ],
            [16 * mm, 78 * mm, 67 * mm],
        ),
    ]

    doc.build(story)
    print(output)
    return output


if __name__ == "__main__":
    build()
