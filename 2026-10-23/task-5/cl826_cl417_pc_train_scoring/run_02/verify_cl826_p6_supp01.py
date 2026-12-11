"""Rehearse revised CL826 P6 using synthetic J on the fixed window roster."""

import argparse
import csv
import difflib
import importlib.util
import json
import math
from pathlib import Path
import statistics
import sys


RUN = Path(__file__).resolve().parent
T5 = RUN.parents[1]
PREVIOUS = RUN.parent / "run_01/verify_cl826_p6.py"
ORIGINAL_D5 = T5 / "cl770_cl417_eval_implementation/cl770_resume_01/b_eval/d5.py"
SUPPLEMENT = RUN.parent / "SUPPLEMENT_01_CL826_P6_INPUT.md"
D5_SHA = "acaa60645b0fdd740daf49e351d5a66aacf7c1a4cc370f110eecc2d569e78268"
SHA_PREVIOUS = "dd4254b2dbdf231866248324a4e3622f85830a3bcdcb6c136456519913fe48f4"
SHA_SUPPLEMENT = "5af52e838845d10bc12ba75a2c16420533db274f4405a7c17c3e53599ee9c5c9"
CORRECT = (
    ("both_positive", "both_positive", ("M_X", "M_Y"), (2, 2), "PASS"),
    ("arms_swapped", "both_positive", ("M_Y", "M_X"), (-2, -2), "FAIL"),
    ("plus3_minus1", "plus3_minus1", ("M_X", "M_Y"), (3, -1), "FAIL"),
    ("four_X_days", "four_X_days", ("M_X", "M_Y"), None, "FAIL"),
)
FAULT = (
    ("plus3_minus1", "plus3_minus1", ("M_X", "M_Y"), (3, 1), "PASS"),
    ("both_positive", "both_positive", ("M_X", "M_Y"), (2, -2), "FAIL"),
)
SOURCE_Y_SIGN = b'float(-mean if block == "Y" else mean)'
FAULT_Y_SIGN = b'float(mean)'


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def pin(path, expected):
    from hashlib import sha256

    actual = sha256(path.read_bytes()).hexdigest()
    print("PIN", json.dumps(dict(path=str(path), observed=actual, expected=expected)), flush=True)
    if actual != expected:
        raise ValueError(f"SHA-256 differs: {path}")


def disturbance(roster, log):
    offsets = {}
    stats = {}
    for block in ("X", "Y"):
        days = sorted((day for day in roster if roster[day] == block), key=lambda day: day.encode("utf-8"))
        size = len(days)
        denominator = math.sqrt(size * (size + 1) / 12)
        values = [(i - (size - 1) / 2) / denominator for i in range(size)]
        offsets.update(zip(days, values))
        stats[block] = dict(days=size, mean=statistics.mean(values), sample_sd=statistics.stdev(values))
        log("P6A_PERTURBATION", block=block, observed=stats[block], expected=dict(mean=0, sample_sd=1))
        if abs(stats[block]["mean"]) > 1e-12 or abs(stats[block]["sample_sd"] - 1) > 1e-12:
            raise ValueError(f"perturbation check differs: {block}")
    return offsets


def write_input(path, fixture, rows, fields, offsets, kept_x_days):
    with path.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=[*fields, "M_X_J_mm", "M_Y_J_mm"])
        writer.writeheader()
        for row in rows:
            day, block = row["vehicle_day"], row["block"]
            x, y = (34.0, 32.0) if block == "X" else (32.0, 34.0)
            if fixture == "plus3_minus1":
                x, y = (35.0 if block == "X" else 33.0), 32.0
            if fixture == "four_X_days" and block == "X" and day not in kept_x_days:
                x, y = None, None
            else:
                x += offsets[day]
            writer.writerow({**{k: row[k] for k in fields}, "M_X_J_mm": x, "M_Y_J_mm": y})


def write_fault(out):
    original = ORIGINAL_D5.read_bytes()
    if original.count(SOURCE_Y_SIGN) != 1:
        raise ValueError("original Y negation is not unique")
    changed = original.replace(SOURCE_Y_SIGN, FAULT_Y_SIGN, 1)
    target = out / "d5_fault_no_y_negation.py"
    with target.open("xb") as stream:
        stream.write(changed)
    diff = list(difflib.unified_diff(original.decode("utf-8").splitlines(),
                                     changed.decode("utf-8").splitlines(),
                                     fromfile=ORIGINAL_D5.name, tofile=target.name, lineterm=""))
    edits = [line for line in diff[2:] if line.startswith(("-", "+"))]
    if len(edits) != 2 or edits[0].replace(SOURCE_Y_SIGN.decode(), FAULT_Y_SIGN.decode(), 1)[1:] != edits[1][1:]:
        raise ValueError("fault copy changes more than the stated Y sign")
    with (out / "d5_fault_no_y_negation.diff").open("x", encoding="utf-8", newline="\n") as stream:
        stream.write("\n".join(diff) + "\n")
    return target


def inspect_case(core, d5, roster, inputs, variant, spec):
    case, fixture, order, points, verdict = spec
    arms = inputs[fixture]
    result = core.assess(d5, arms[order[0]], arms[order[1]], roster, f"{variant}:{case}", verdict)
    observed_intervals = result["intervals"]
    observed_points = (observed_intervals["e_X"]["point"], observed_intervals["e_Y"]["point"])
    point_ok = points is None or all(abs(value - expected) <= 1e-9 for value, expected in zip(observed_points, points))
    interval = observed_intervals["e"]
    if case == "four_X_days":
        support_ok = not interval["usable"] and observed_intervals["e_X"]["reason"] == "insufficient_days"
        support_ok = support_ok and interval["reason"] == "insufficient_days" and result["counts"]["X"]["valid_days"] == 4
    else:
        support_ok = interval["usable"]
    if case == "plus3_minus1":
        expected_checks = dict(band_usable=True, band_lower_positive=True, e_X_positive=True,
                               e_Y_positive=variant == "fault")
    elif case == "arms_swapped":
        expected_checks = dict(band_usable=True, band_lower_positive=False, e_X_positive=False, e_Y_positive=False)
    elif case == "four_X_days":
        expected_checks = dict(band_usable=False, band_lower_positive=None, e_X_positive=True, e_Y_positive=True)
    else:
        expected_checks = dict(band_usable=True, band_lower_positive=variant == "original", e_X_positive=True,
                               e_Y_positive=variant == "original")
    checks_ok = result["checks"] == expected_checks
    passed = result["matched"] and point_ok and support_ok and checks_ok
    core.log("P6_CHECK", case=case, variant=variant, fixture=fixture, order=order, passed=passed,
             expected_points=points, observed_points=observed_points, tolerance_mm=1e-9, points_ok=point_ok,
             support_ok=support_ok, expected_checks=expected_checks, observed_checks=result["checks"])
    return dict(result, passed=passed, expected_checks=expected_checks, order=order, fixture=fixture)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", type=Path, required=True)
    parser.add_argument("--plan-sha256", required=True)
    args = parser.parse_args()
    pin(PREVIOUS, SHA_PREVIOUS)
    pin(ORIGINAL_D5, D5_SHA)
    pin(SUPPLEMENT, SHA_SUPPLEMENT)
    core = load_module("cl826_p6_run01", PREVIOUS)
    core.pin_inputs(args.plan, args.plan_sha256)
    d5 = load_module("cl826_p6_bound_d5", ORIGINAL_D5)
    rows, roster = core.bind_roster()
    offsets = disturbance(roster, core.log)
    x_days = sorted((day for day in roster if roster[day] == "X"), key=lambda day: day.encode("utf-8"))[:4]
    out = RUN / "records/p6"
    out.mkdir()
    with (out / "day_perturbations.json").open("x", encoding="utf-8", newline="\n") as stream:
        json.dump({day: dict(block=roster[day], perturbation_mm=value) for day, value in sorted(offsets.items())},
                  stream, indent=2, allow_nan=False)
        stream.write("\n")
    inputs = {}
    for _, fixture, _, _, _ in CORRECT:
        if fixture not in inputs:
            path = out / f"{fixture}_raw_J.csv"
            write_input(path, fixture, rows, core.METADATA, offsets, x_days)
            inputs[fixture] = core.read_input(path, rows)
            core.log("P6_INPUT", fixture=fixture, windows=len(rows), sha256=core.sha(path), path=str(path))
    fault_path = write_fault(out)
    core.log("P6_FAULT_COPY", sha256=core.sha(fault_path), changed_lines=1, original_sha256=D5_SHA)
    fault = load_module("cl826_p6_fault_only", fault_path)
    original_results = [inspect_case(core, d5, roster, inputs, "original", spec) for spec in CORRECT]
    fault_results = [inspect_case(core, fault, roster, inputs, "fault", spec) for spec in FAULT]
    ok = all(res["passed"] for res in original_results + fault_results)
    pin(ORIGINAL_D5, D5_SHA)
    payload = dict(status="P6_PASS" if ok else "P6_STOP", original=original_results, fault=fault_results,
                   x_days_kept=x_days, training_labels_opened=0, dev_assets_opened=0)
    with (out / "p6_results.json").open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(payload, stream, sort_keys=True, indent=2, allow_nan=False)
        stream.write("\n")
    core.log(payload["status"], original_passed=sum(r["passed"] for r in original_results), expected_original=4,
             fault_passed=sum(r["passed"] for r in fault_results), expected_fault=2,
             training_labels_opened=0, dev_assets_opened=0)
    return 0 if ok else 2


if __name__ == "__main__":
    sys.exit(main())
