"""Check the document deliverables without reading results or importing the reader."""

from hashlib import sha256
from pathlib import Path
import re
import sys


OUTPUT = Path(__file__).resolve().parents[1]
ROOT = OUTPUT.parent
BASE = ROOT / "cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md"
DEV = ROOT / "cl436_womd_reader_implementation/s12/stage/dev33"
R3 = DEV / "governing/projection_sign/SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md"


def read(path):
    return path.read_text(encoding="utf-8")


def split_table(line):
    return re.split(r"(?<!\\)\|", line)[1:-1]


def ids(text):
    return [int(i) for i in re.findall(r"^\| (\d{3}) · ", text, re.M)]


def blank_rows(text):
    return all(line.endswith("| □ |") for line in text.splitlines() if re.match(r"^\| \d{3} · ", line))


def check_receipt(path):
    body = read(path)
    receipt = read(path.with_name("CLAIMS_" + path.stem + ".txt"))
    expected = sha256(path.read_bytes()).hexdigest()
    actual = re.search(r"^draft sha256 after fill: (\w+)$", receipt, re.M).group(1)
    return (actual, receipt.splitlines()[-1]), (expected, "RESULT: PASS")


def main():
    design = OUTPUT / "DESIGN_CL436_RESULTS_TABLES.md"
    index = OUTPUT / "FIELD_INDEX_CL436.md"
    draft, rows = read(design), read(index)
    candidate = read(DEV / "womdr/joint_main.py")
    expected_rows = ids(read(BASE)) + ids(read(R3))
    actual_rows = ids(rows)
    group_titles = re.findall(r"^### ([A-I])\.", draft, re.M)
    widths = {len(split_table(line)) for line in rows.splitlines() if re.match(r"^\| \d{3} · ", line)}
    pub_locations = [
        s for s in ("joint/RESULTS.csv", "joint/READINGS.json", "joint/FORECASTS.csv",
                    "joint/THRESHOLDS.json", "joint/INTEGRITY.json")
        if s in candidate
    ]
    checks = [
        ("A1 tables", group_titles, list("ABCDEFGHI")),
        ("A2 row count and identity", (len(actual_rows), actual_rows == expected_rows), (285, True)),
        ("A2 positive complete IDs", len(set(actual_rows)) == len(actual_rows), True),
        ("A2 negative row removed", actual_rows[1:] == expected_rows, False),
        ("A2 structure", widths, {6, 9}),
        ("A3 named candidate outputs", len(pub_locations), 5),
        ("A4 blank results positive", blank_rows(rows), True),
        ("A4 blank results negative", blank_rows(rows.replace("| □ |", "| 1 |", 1)), False),
        ("A4 draft template cells", draft.count("| □ |"), 28),
        ("A5 project controls", all(k in draft for k in ("L_w≥32", "ρ", "两条入向", "空池", "CL168")), True),
        ("A6 science metadata", all(k in draft for k in ("F95", "A95", "A98", "AF", "mm", "探索", "遮蔽")), True),
        ("A7 blocker provenance", all(k in draft for k in ("D_agreement_exclusions.support", "C03", "未逐份全文")), True),
    ]
    checks.extend((f"{p.name} claims", *check_receipt(p)) for p in (design, index))
    different = 0
    for name, actual, expected in checks:
        match = actual == expected
        print(f"{name}: expected {expected!r} | observed {actual!r} | {'MATCH' if match else 'DIFFERENT'}")
        different += not match
    print(f"checks {len(checks)}, different {different}")
    return int(bool(different))


if __name__ == "__main__":
    sys.exit(main())
