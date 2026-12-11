from pathlib import Path
import shutil

from PIL import Image as PILImage
from PIL import ImageDraw, ImageFont
from reportlab.lib.units import mm
from reportlab.platypus import Image, PageBreak, Spacer

from build_previous_journals import (
    FIG,
    OUT,
    P,
    abstract_head,
    booktabs,
    caption,
    center,
    eq,
    h2,
    make_doc,
    section,
    subsection,
    subtitle,
    title,
)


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


def centered_text(draw, box, text, font, spacing=6):
    left, top, right, bottom = box
    bounds = draw.multiline_textbbox((0, 0), text, font=font, spacing=spacing, align="center")
    width = bounds[2] - bounds[0]
    height = bounds[3] - bounds[1]
    draw.multiline_text(
        ((left + right - width) / 2, (top + bottom - height) / 2),
        text,
        font=font,
        fill="black",
        spacing=spacing,
        align="center",
    )


def draw_box(draw, coords, text, font):
    draw.rectangle(coords, fill=(240, 240, 240), outline="black", width=3)
    centered_text(draw, coords, text, font)


def make_figures():
    FIG.mkdir(parents=True, exist_ok=True)
    regular = ImageFont.truetype(r"C:\Windows\Fonts\times.ttf", 26)
    small = ImageFont.truetype(r"C:\Windows\Fonts\times.ttf", 23)
    bold = ImageFont.truetype(r"C:\Windows\Fonts\timesbd.ttf", 30)

    # System architecture.
    image = PILImage.new("RGB", (1800, 720), "white")
    draw = ImageDraw.Draw(image)
    centered_text(draw, (0, 15, 1800, 95), "LiDAR-IMU Cartographer data path", bold)

    draw_box(draw, (45, 145, 370, 295), "Hokuyo LiDAR\n/scan ~10 Hz\nframe: laser", small)
    draw_box(draw, (45, 430, 370, 580), "VESC IMU\n/sensors/imu/raw ~50 Hz\nframe: imu", small)
    draw_box(draw, (515, 235, 850, 495), "TF tree\nbase_link -> laser\nbase_link -> imu", small)
    draw_box(draw, (1010, 235, 1365, 495), "Cartographer\ntracking frame: imu\npublished frame: base_link", small)
    draw_box(draw, (1515, 150, 1765, 320), "map -> base_link\ncontinuous pose", small)
    draw_box(draw, (1515, 410, 1765, 580), "/map\n1.000 Hz", small)

    draw_arrow(draw, (380, 220), (505, 305))
    draw_arrow(draw, (380, 505), (505, 430))
    draw_arrow(draw, (860, 365), (1000, 365))
    draw_arrow(draw, (1375, 320), (1505, 235))
    draw_arrow(draw, (1375, 410), (1505, 495))
    image.save(FIG / "cartographer_imu_pipeline_1001.png", dpi=(220, 220))

    # Troubleshooting sequence.
    image = PILImage.new("RGB", (1800, 640), "white")
    draw = ImageDraw.Draw(image)
    centered_text(draw, (0, 15, 1800, 90), "LiDAR publishing-rate fault isolation", bold)
    boxes = [
        (35, 220, 320, 410, "Abnormal /scan\n~0.06-0.17 Hz\ngaps to 24.432 s"),
        (390, 220, 680, 410, "Topic inspection\npublisher count = 2"),
        (750, 200, 1070, 430, "Node/process check\ntwo /urg_node entries\ntwo driver processes"),
        (1140, 220, 1435, 410, "Stop manually\nlaunched driver"),
        (1505, 220, 1770, 410, "Recovered /scan\n~10.00 Hz\nstable"),
    ]
    for left, top, right, bottom, label in boxes:
        draw_box(draw, (left, top, right, bottom), label, small)
    for first, second in zip(boxes, boxes[1:]):
        draw_arrow(draw, (first[2] + 10, (first[1] + first[3]) // 2), (second[0] - 10, (second[1] + second[3]) // 2))
    centered_text(
        draw,
        (200, 500, 1600, 610),
        "Diagnosis: process configuration conflict, not LiDAR hardware failure",
        regular,
    )
    image.save(FIG / "lidar_duplicate_diagnosis_1001.png", dpi=(220, 220))


def title_block():
    return [
        Spacer(1, 5 * mm),
        P("Weekly Research Journal", title),
        P("ROS 2 Cartographer IMU Integration and Sensor Validation", subtitle),
        P("Yiming Lu", center),
        P("F1TENTH Autonomous Vehicle Project", center),
        Spacer(1, 3),
        P("1 October 2026", center),
        Spacer(1, 9),
        P("Abstract", abstract_head),
    ]


def build():
    make_figures()
    week = OUT / "10-01"
    week.mkdir(parents=True, exist_ok=True)
    week_fig = week / "figures"
    week_fig.mkdir(parents=True, exist_ok=True)
    for name in ("cartographer_imu_pipeline_1001.png", "lidar_duplicate_diagnosis_1001.png"):
        shutil.copy2(FIG / name, week_fig / name)

    output = week / "F1TENTH_Research_Journal_Yiming_Lu_2026-10-01.pdf"
    doc = make_doc(
        output,
        "ROS 2 Cartographer IMU Integration and Sensor Validation",
        "F1TENTH Cartographer LiDAR-IMU integration",
    )

    story = title_block()
    story += [
        P(
            "This week integrated the VESC IMU into the ROS 2 Cartographer pipeline, activated the "
            "required base_link-to-imu transform, and verified simultaneous LiDAR and IMU operation. "
            "The IMU published at approximately 50 Hz. An initially intermittent LiDAR stream of "
            "approximately 0.06-0.17 Hz, including gaps up to 24.432 s, was traced to two Hokuyo driver "
            "processes accessing the same sensor. Removing the duplicate restored /scan to approximately "
            "10 Hz. Cartographer then subscribed to both sensors, produced a continuously updating "
            "map-to-base_link transform, and published /map at 1.000 Hz. This establishes the basic "
            "LiDAR-IMU SLAM data path; RViz alignment, controlled-motion validation, speed estimation, "
            "and quantitative LiDAR-only versus LiDAR-IMU comparison remain pending."
        ),
        section("1", "Weekly contribution"),
        P(
            "The main contribution was not merely launching Cartographer, but isolating two independent "
            "configuration faults and documenting a reproducible sensor-to-SLAM interface. Table 1 "
            "separates verified results from measurements that were not yet performed."
        ),
        P("<b>Table 1:</b> Evidence and scope of the 1 October results.", caption),
        booktabs(
            [
                ["Contribution", "Evidence", "Scope"],
                ["IMU integration", "Active TF and approximately 50 Hz IMU stream", "Completed"],
                ["LiDAR fault isolation", "Duplicate driver removed; /scan restored to approximately 10 Hz", "Completed"],
                ["Cartographer pipeline", "Dual subscription, map-to-base_link pose, /map at 1 Hz", "Completed"],
                ["Motion and accuracy", "No controlled motion or external ground truth", "Not validated"],
            ],
            [43 * mm, 82 * mm, 36 * mm],
        ),
        PageBreak(),
        section("2", "System configuration and data flow"),
        P(
            "The F1TENTH platform used ROS 2 Humble, a Hokuyo 2D LiDAR, and the IMU exposed by the "
            "VESC driver. Static transforms linked both sensor frames to base_link. Cartographer used "
            "imu as the tracking frame while publishing the vehicle pose through base_link."
        ),
        Image(str(FIG / "cartographer_imu_pipeline_1001.png"), width=155 * mm, height=62 * mm),
        P(
            "<b>Figure 1:</b> Verified LiDAR-IMU Cartographer data path. The sensor and map rates are "
            "measured observations; the transform arrows show the configured frame relationships.",
            caption,
        ),
        P("<b>Table 2:</b> Verified interfaces and configuration.", caption),
        booktabs(
            [
                ["Interface", "Observed/configured value", "Purpose"],
                ["/scan", "LaserScan; frame laser; approximately 10 Hz", "Cartographer range input"],
                ["/sensors/imu/raw", "Imu; frame imu; approximately 50 Hz", "Cartographer inertial input"],
                ["base_link -> imu", "Static transform enabled", "Connect IMU to vehicle frame"],
                ["tracking_frame", "imu", "Cartographer tracking frame"],
                ["published_frame", "base_link", "Vehicle pose output frame"],
                ["/map", "Occupancy grid; 1.000 Hz", "SLAM map output"],
            ],
            [48 * mm, 65 * mm, 48 * mm],
        ),
        subsection("2.1", "Cartographer configuration changes"),
        P(
            "The Cartographer Lua configuration retained published_frame = base_link, changed "
            "tracking_frame to imu, and enabled TRAJECTORY_BUILDER_2D.use_imu_data. The launch file "
            "remapped scan to /scan and imu to /sensors/imu/raw. The robot bringup launch description "
            "was also corrected so the already-defined base_link-to-imu static transform was actually "
            "started."
        ),
        PageBreak(),
        section("3", "Fault isolation and experimental validation"),
        subsection("3.1", "Duplicate Hokuyo driver diagnosis"),
        P(
            "The first LiDAR test was extremely slow and intermittent. Topic inspection reported two "
            "publishers, the ROS graph contained two nodes named /urg_node, and the operating system "
            "showed two urg_node_driver processes. One process had been started manually and the other "
            "by robot.launch.py. Stopping the manual instance restored the expected rate without any "
            "hardware change."
        ),
        Image(str(FIG / "lidar_duplicate_diagnosis_1001.png"), width=155 * mm, height=53.6 * mm),
        P(
            "<b>Figure 2:</b> Evidence-based diagnostic sequence for the abnormal LiDAR rate. The "
            "recovered value shows that the failure originated in duplicated ROS processes rather than "
            "the physical sensor.",
            caption,
        ),
        P("<b>Table 3:</b> Sensor and SLAM output measurements.", caption),
        booktabs(
            [
                ["Measurement/condition", "Observed result", "Interpretation"],
                ["VESC IMU", "49.993, 50.001, 49.999 Hz", "Stable"],
                ["LiDAR with duplicate driver", "approximately 0.06-0.17 Hz; gap to 24.432 s", "Abnormal"],
                ["LiDAR after duplicate removed", "10.002, 10.005, 10.003 Hz", "Stable"],
                ["LiDAR interval after recovery", "approximately 0.095-0.105 s", "Consistent with 10 Hz"],
                ["/map occupancy grid", "1.000 Hz", "Stable"],
            ],
            [58 * mm, 61 * mm, 42 * mm],
        ),
        subsection("3.2", "Cartographer output verification"),
        P(
            "Node inspection confirmed Cartographer subscriptions to both /scan and /sensors/imu/raw. "
            "After startup, map-to-base_link became available and updated continuously. The /map topic "
            "was present at 1.000 Hz. These observations verify communication and transform availability, "
            "not trajectory accuracy or the quantitative benefit of the IMU."
        ),
        PageBreak(),
        section("4", "Completed work and open work"),
        P("<b>Table 4:</b> Project status at the end of the reporting week.", caption),
        booktabs(
            [
                ["Status", "Item"],
                ["<b>Completed</b>", "Enabled the base_link-to-imu static transform in the active launch description."],
                ["<b>Completed</b>", "Verified stable IMU publication at approximately 50 Hz."],
                ["<b>Completed</b>", "Identified and removed the duplicate Hokuyo driver process."],
                ["<b>Completed</b>", "Restored /scan to approximately 10 Hz without changing hardware."],
                ["<b>Completed</b>", "Configured Cartographer to use IMU data and verified both subscriptions."],
                ["<b>Completed</b>", "Observed continuous map-to-base_link output and /map at 1 Hz."],
                ["<b>Pending</b>", "Complete RViz map, LaserScan, and TF alignment checks."],
                ["<b>Pending</b>", "Perform controlled translation and rotation tests."],
                ["<b>Pending</b>", "Measure stationary drift and compare LiDAR-only with LiDAR-IMU operation."],
                ["<b>Pending</b>", "Implement and validate a real-time vehicle-speed source."],
            ],
            [31 * mm, 130 * mm],
        ),
        section("5", "Discussion and next experiment"),
        P(
            "The key engineering result is a stable multi-sensor SLAM input path. The LiDAR incident "
            "demonstrates that severe topic-rate degradation can arise from duplicated driver processes, "
            "while the TF incident shows that defining a transform node in source code is insufficient "
            "unless it is included in the returned launch description. Both faults were resolved through "
            "ROS graph and process-level evidence."
        ),
        P(
            "The next experiment should move the vehicle through controlled translations and rotations "
            "while recording Cartographer pose, map alignment, and IMU yaw behavior. A stationary segment "
            "should quantify pose drift. Only after those checks should LiDAR-only and LiDAR-IMU runs be "
            "compared, followed by a separate, calibrated investigation of vehicle speed."
        ),
        P("Planned validation sequence", h2),
        booktabs(
            [
                ["Step", "Measurement", "Decision enabled"],
                ["1", "RViz map, scan, and TF alignment", "Verify geometric consistency"],
                ["2", "Stationary pose record", "Measure drift and jitter"],
                ["3", "Controlled translation and rotation", "Validate pose and yaw response"],
                ["4", "LiDAR-only versus LiDAR-IMU repeat", "Assess IMU contribution"],
                ["5", "Independent speed reference", "Begin calibrated velocity work"],
            ],
            [16 * mm, 77 * mm, 68 * mm],
        ),
    ]

    doc.build(story)
    print(output)
    return output


if __name__ == "__main__":
    build()
