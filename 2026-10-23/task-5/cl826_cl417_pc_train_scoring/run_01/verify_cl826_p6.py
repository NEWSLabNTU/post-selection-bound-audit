"""Run the literal r2 P6 fixtures on the frozen window roster and D5 code."""

import argparse
import csv
from datetime import datetime, timedelta, timezone
import hashlib
import json
from pathlib import Path
import sys


RUN = Path(__file__).resolve().parent
T5 = RUN.parents[1]
DISPATCH = RUN.parent / "DISPATCH_CL826_PC_TRAIN_SCORING_r2.md"
CL799 = T5 / "cl799_cl417_positive_control/cl799_build_01/resume_supp01"
D5 = T5 / "cl770_cl417_eval_implementation/cl770_resume_01/b_eval/d5.py"
WINDOWS = CL799 / "selection_exports/windows.csv"
HEADERS = CL799 / "terminal_products/ledger"
PINS = {
    DISPATCH: "ba10e59f72015ecb765a5c70b81ee67c94578e091c6daecba211971bd4f07469",
    D5: "acaa60645b0fdd740daf49e351d5a66aacf7c1a4cc370f110eecc2d569e78268",
    WINDOWS: "6de96732d762231529439c25d2c31cde2eb6efc346da99f69db1d867190f8479",
    HEADERS / "cache/HEADER.json": "3ff7fc0a8d82b3ee5bed7b241f95db471c82d79ab3746382e89a21d953420581",
    HEADERS / "M_X/ledger/HEADER.json": "de2eb9143ae3ec4d893e00fbdce6f88374fa25bc416c574be881c7c5082043b1",
    HEADERS / "M_Y/ledger/HEADER.json": "18becf5375a630aecf131354ef256589844b127e8a95bc0c672e7d4ffdc65b11",
}
CHECKPOINTS = {
    "M_X": "f152b9e28de74018e1db3a1776eba1aa372a335eeaef5ef9d16b4cfe624ce24d",
    "M_Y": "c1a4580d1781a5002ea88ce34504c4a08a479b4c0ba6aecf78e0c61790bfd1e3",
}
COVERAGE = {"X": [19, 57, 6270], "Y": [20, 69, 6670]}
METADATA = ("window_id", "block", "vehicle_day", "recording_id")
CASES = (
    ("both_positive", "both_positive", ("M_X", "M_Y"), "PASS"),
    ("arms_swapped", "both_positive", ("M_Y", "M_X"), "FAIL"),
    ("plus3_minus1", "plus3_minus1", ("M_X", "M_Y"), "FAIL"),
    ("four_X_days", "four_X_days", ("M_X", "M_Y"), "FAIL"),
)


def log(event, **values):
    print(event, json.dumps(values, sort_keys=True, ensure_ascii=False), flush=True)


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def pin_inputs(plan, expected_plan):
    for path, expected in {**PINS, plan: expected_plan}.items():
        observed = sha(path)
        log("PIN", path=str(path), observed=observed, expected=expected)
        require(observed == expected, f"digest mismatch: {path}")


def bind_roster():
    with WINDOWS.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    roster = {}
    recording_days = {}
    for row in rows:
        day = row["vehicle_day"]
        block = row["block"]
        recording = row["recording_id"]
        require(block in COVERAGE and roster.setdefault(day, block) == block, f"day assigned twice: {day}")
        require(recording_days.setdefault(recording, day) == day, f"recording assigned twice: {recording}")
    count = {}
    for block in COVERAGE:
        selected = [row for row in rows if row["block"] == block]
        count[block] = [len({row[key] for row in selected}) for key in METADATA[2:]]
        count[block].append(len(selected))
    log("ROSTER", observed=count, expected=COVERAGE, windows=len(rows), unique=len({r["window_id"] for r in rows}))
    require(count == COVERAGE and len(rows) == len({row["window_id"] for row in rows}) == 12940, "roster differs")
    return rows, roster


def check_arm_headers(order, cache_header):
    expected_cache = hashlib.sha256(
        json.dumps(cache_header, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    ).hexdigest()
    observed_checkpoints = {}
    for expected_arm, file_arm in zip(CHECKPOINTS, order):
        path = HEADERS / file_arm / "ledger/HEADER.json"
        header = json.loads(path.read_bytes())
        checkpoint = header["model"]["checkpoint_sha256"]
        observed_checkpoints[expected_arm] = checkpoint
        require(header["split"] == "train" and header["cache_header_sha256"] == expected_cache,
                f"ledger cache or split differs: {file_arm}")
        require(header["tools_sha256"] == cache_header["tools_sha256"], f"ledger tools differ: {file_arm}")
        if checkpoint != CHECKPOINTS[expected_arm]:
            return False, observed_checkpoints
    return True, observed_checkpoints


def check_local_inputs():
    cache = json.loads((HEADERS / "cache/HEADER.json").read_bytes())
    require(cache["split"] == "train" and cache["window_list_sha256"] == PINS[WINDOWS], "cache split or roster differs")
    for observed_order, expected in [(("M_X", "M_Y"), True), (("M_Y", "M_X"), False)]:
        matches, checkpoints = check_arm_headers(observed_order, cache)
        log("P1_LOCAL_HEADER", order=observed_order, observed=matches, expected=expected,
            observed_checkpoints=checkpoints, expected_checkpoints=CHECKPOINTS)
        require(matches == expected, "P1 local header and checkpoint check differs")
    log("P2_ROUTE_REFERENCE", expected=cache["h5_sha256"], source=str(HEADERS / "cache/HEADER.json"))


def write_input(path, name, roster_rows, x_days):
    with path.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=[*METADATA, "M_X_J_mm", "M_Y_J_mm"])
        writer.writeheader()
        for row in roster_rows:
            block = row["block"]
            left, right = (34.0, 32.0) if block == "X" else (32.0, 34.0)
            if name == "plus3_minus1":
                left, right = (35.0 if block == "X" else 33.0), 32.0
            if name == "four_X_days" and block == "X" and row["vehicle_day"] not in x_days:
                left, right = None, None
            writer.writerow({**{key: row[key] for key in METADATA}, "M_X_J_mm": left, "M_Y_J_mm": right})


def read_input(path, roster_rows):
    models = {arm: {} for arm in CHECKPOINTS}
    with path.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    require(len(rows) == len(roster_rows), "P6 input window count differs")
    for row, bound in zip(rows, roster_rows):
        require(all(row[key] == bound[key] for key in METADATA), "P6 input window identity differs")
        for arm, model in models.items():
            value = row[f"{arm}_J_mm"]
            model[row["window_id"]] = {"J": float(value) if value else None,
                                       "vehicle_day": row["vehicle_day"], "recording": row["recording_id"]}
    return models


def r5_verdict(intervals):
    band = intervals["e"]
    lower = band["lower"] if band["usable"] else None
    ex, ey = intervals["e_X"]["point"], intervals["e_Y"]["point"]
    checks = {
        "band_usable": band["usable"],
        "band_lower_positive": lower > 0 if lower is not None else None,
        "e_X_positive": ex is not None and ex > 0,
        "e_Y_positive": ey is not None and ey > 0,
    }
    return ("PASS" if all(checks.values()) else "FAIL"), checks


def assess(d5, left, right, roster, case, expected):
    tables, counts = d5.daily_tables(left, right, roster, "J")
    intervals = {name: d5.band(tables, d5.CONTRASTS[name]) for name in ("e_X", "e_Y", "e")}
    observed, checks = r5_verdict(intervals)
    day_values = {block: sorted(set(table.values())) for block, table in zip(d5.BLOCKS, tables)}
    result = dict(case=case, observed=observed, expected=expected, matched=observed == expected,
                  intervals=intervals, counts=counts, checks=checks, signed_unique_values=day_values)
    log("P6_CASE", **result)
    return dict(result, signed_daily_tables=dict(zip(d5.BLOCKS, tables)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", type=Path, required=True)
    parser.add_argument("--plan-sha256", required=True)
    args = parser.parse_args()
    pin_inputs(args.plan, args.plan_sha256)
    sys.path.insert(0, str(D5.parent))
    import d5
    require(Path(d5.__file__).resolve() == D5.resolve(), "loaded D5 path differs")
    stamp = datetime.now(timezone(timedelta(hours=8))).isoformat(timespec="seconds")
    log("START", taipei=stamp, python=sys.version.split()[0], numpy=d5.np.__version__)
    check_local_inputs()
    rows, roster = bind_roster()
    x_days = sorted(day for day, block in roster.items() if block == "X")[:4]
    out = RUN / "records/p6"
    out.mkdir()
    files = {}
    for name in dict.fromkeys(fixture for _, fixture, _, _ in CASES):
        path = out / f"{name}_raw_J.csv"
        write_input(path, name, rows, x_days)
        files[name] = path
        log("P6_INPUT", fixture=name, path=str(path), windows=len(rows), sha256=sha(path))
    results = []
    for case, fixture, order, expected in CASES:
        arms = read_input(files[fixture], rows)
        outcome = assess(d5, arms[order[0]], arms[order[1]], roster, case, expected)
        results.append(dict(outcome, order=order, input_file=files[fixture].name))
    failures = [row["case"] for row in results if not row["matched"]]
    payload = dict(status="P6_STOP" if failures else "P6_PASS", mismatches=failures,
                   four_days=x_days, started_taipei=stamp, cases=results)
    with (out / "p6_results.json").open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(payload, stream, indent=2, sort_keys=True, allow_nan=False)
        stream.write("\n")
    log(payload["status"], observed="FAIL" if failures else "PASS", expected="PASS",
        mismatches=failures, training_labels_opened=0, dev_assets_opened=0)
    return 2 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
