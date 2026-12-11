"""Read-only scientific checks. Run with Python 3.9+ from any directory."""

import hashlib
import json
import re
import sys
from decimal import Decimal
from fractions import Fraction
from math import ceil, floor
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
PROJECT = Path("cl486_projection_sign_v0_4")
CL474 = Path("cl474_projection_sign_deletion_minade6")
WOMDR = Path("cl436_womd_reader_implementation/code/womdr")
ADDENDUM = PROJECT / "ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_8_CANDIDATE.md"
SPEC = Path("cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md")
RESULTS = CL474 / "RESULTS_CL474.json"
FILES = {
    "cl474_core.py": CL474 / "code/cl474_core.py",
    "cl474_run.py": CL474 / "code/cl474_run.py",
    "report.py": CL474 / "code/report.py",
    "cl240_core.py": Path("cl240_placebo_truth_and_round2/code/cl240_core.py"),
    SPEC.name: SPEC,
    "HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md":
        Path("cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md"),
    "Wayformer plan v1.0":
        Path("cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md"),
    RESULTS.name: RESULTS,
    "DISPATCH_CHECK_DISCIPLINE_v1.md": PROJECT / "DISPATCH_CHECK_DISCIPLINE_v1.md",
}
SOURCES = {**FILES, "womdr/seed_main.py": WOMDR / "seed_main.py",
           "womdr/item12.py": WOMDR / "item12.py"}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")


def input_gate():
    dispatch = PROJECT / "DISPATCH_CODEX_SCIENTIFIC_CHECK_v0_8.md"
    expected = "c42ab1d1ce5b0eb03b9cab34464abaa709e5d2f9ce67eb95f46ab883f54d4778"
    if digest(ROOT / dispatch) != expected:
        sys.exit("STOP: dispatch digest mismatch")
    rows = re.findall(r"^- `([^`]+)`: `([a-f0-9]{64})`", read(dispatch), re.M)
    if len(rows) != 6:
        sys.exit("STOP: incomplete dispatch input register")
    for name, expected in rows:
        actual = digest(ROOT / name.replace("\\", "/"))
        print(f"{name}: {actual}")
        if actual != expected:
            sys.exit(f"STOP: expected {expected}")


def check_hashes(doc):
    seen = []
    ok = True
    for line in doc.splitlines():
        for expected in re.findall(r"\b[a-fA-F0-9]{64}\b", line):
            names = [name for name in FILES if name in line]
            if len(names) != 1:
                print("UNRESOLVED hash reference:", line)
                ok = False
                continue
            name, = names
            seen.append(name)
            path = FILES[name]
            actual = digest(ROOT / path)
            print(f"{'PASS' if actual == expected else 'MISMATCH'} {path.as_posix()} {actual}")
            if actual != expected:
                print("  registered:", expected)
                ok = False
    return ok and sorted(seen) == sorted(FILES)


def print_lines(path, start, end):
    lines = read(path).splitlines()
    if not 1 <= start <= end <= len(lines):
        raise ValueError(f"Missing lines {start}-{end} in {path}")
    for n in range(start, end + 1):
        print(f"{n:3} | {lines[n-1]}")


def check_citations(doc):
    for name, ranges in re.findall(r"`([^\s`]+):([\d, –-]+)`", doc):
        print(f"{name}:{ranges}")
        for span in ranges.split(","):
            bounds = [int(n) for n in re.split("[-–]", span.strip())]
            print_lines(SOURCES[name], bounds[0], bounds[-1])
    row, line = re.search(r"row (\d+) and line (\d+)", doc).groups()
    print(f"{SPEC.name}, line {line}")
    print_lines(SPEC, int(line), int(line))
    row_number, = [i for i, s in enumerate(read(SPEC).splitlines(), 1)
                   if s.startswith(f"| {row} ·")]
    print(f"{SPEC.name}, row {row}")
    print_lines(SPEC, row_number, row_number)


def check_intervals(doc):
    declaration = next(s for s in doc.splitlines() if s.startswith("- L lies in "))
    intervals = re.findall(r"\[(\d+\.\d{4}), (\d+\.\d{4})\]", declaration)
    results = json.loads(read(RESULTS), parse_float=Decimal)
    seeds = sorted(results["seeds"])
    if len(intervals) != len(seeds) or len(seeds) != 3:
        raise ValueError("Seed/interval inventory mismatch")
    ok = True
    for seed, (lower, upper) in zip(seeds, intervals):
        group = results["seeds"][seed]["metrics"]["min6"]["delete"]["sign"]["1"]["all"]
        n = group["actions"]
        h, m = group["action"]["hit"], group["action"]["majority"]
        hits, majority = round(n * h), round(n * m)
        print(f"{seed}: N={n} h={h} M={m} H={hits} B0={majority}")
        values = []
        for gains in (majority, n - majority):
            value = Fraction(hits - gains, n - gains)
            print(f"  P={gains}: ({hits}-{gains})/({n}-{gains}) = {value} = {float(value):.10f}")
            values.append(value)
        rounded = (Fraction(floor(10000 * min(values)), 10000),
                   Fraction(ceil(10000 * max(values)), 10000))
        printed = (Fraction(lower), Fraction(upper))
        contains = all(printed[0] <= v <= printed[1] for v in values)
        print(f"  [{lower}, {upper}] contains both: {contains}; exact outward rounding: {printed == rounded}")
        ok = ok and contains and printed == rounded
    print("seed_mean.min6.delete.magnitude_motion =", results["seed_mean"]["min6"]["delete"]["magnitude_motion"])
    return ok


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    print("Script SHA-256:", digest(Path(__file__)), flush=True)
    input_gate()
    document = read(ADDENDUM)
    hashes_ok = check_hashes(document)
    check_citations(document)
    intervals_ok = check_intervals(document)
    sys.exit(0 if hashes_ok and intervals_ok else 1)
