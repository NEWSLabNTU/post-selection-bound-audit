from pathlib import Path
from pypdf import PdfReader

pdf_path = Path(__file__).with_name(
    "weekly_personal_research_journal_yiming_lu_nov20_master_map_field_preparation.pdf"
)
reader = PdfReader(pdf_path)
text = " ".join(
    " ".join((page.extract_text() or "").split())
    for page in reader.pages
)
required = [
    "/dev/ttyACM0",
    "/dev/ttyACM1",
    "approximately 10 Hz",
    "approximately 50 Hz",
    "[0.110, 0.000, 0.120]",
    "[-0.100, 0.000, 0.120]",
    "version 41",
    "0.084 to 0.092 m",
    "-0.010 to -0.003 m",
    "-0.118 m",
    "0.05 m/cell",
    "95 cells",
    "181 cells",
    "x = -1.40, y = -4.30",
    "lab_checkpoint.pbstream",
    "include_unfinished_submaps: true",
    "lab_master.pbstream",
    "lab_master.pgm",
    "lab_master.yaml",
    "include_unfinished_submaps: false",
    "not the final field master map",
    "Restart in localization mode",
    "Implement the shared VehicleState layer",
]
missing = [item for item in required if item not in text]
if len(reader.pages) != 6 or missing:
    raise SystemExit(f"Validation failed: pages={len(reader.pages)}, missing={missing}")
print(
    "PASS: 6 pages; all required measurements, paths, commands, "
    "and pending-work statements are present."
)

