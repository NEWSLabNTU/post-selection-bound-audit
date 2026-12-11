from pathlib import Path

here = Path(__file__).parent
for file, marker in (
    ("REPORT_template.md", ("@@R10@@", "@@R8@@")),
    ("build_report.py", ("@@[A-Z]+@@",)),
):
    for line in (here / file).read_text(encoding="utf-8").splitlines():
        if any(value in line for value in marker):
            print(line)
for name in (
    "REPORT_CL787_STAGE_A_20261130.md",
    "CLAIMS_REPORT_CL787_STAGE_A_20261130.txt",
):
    print(f"{name}: {(here.parent.parent / name).exists()}")
