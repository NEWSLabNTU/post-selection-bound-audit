"""Synthetic P4/P5/P6 acceptance with independent hierarchy and jackknife arithmetic."""

import argparse
from copy import deepcopy
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import sys

import numpy as np


ROOT = Path(__file__).resolve().parents[1]
T5 = ROOT.parents[1]
BASELINE = T5 / "cl770_cl417_eval_implementation/cl770_resume_01/b_eval/d5.py"
BASELINE_SHA = "acaa60645b0fdd740daf49e351d5a66aacf7c1a4cc370f110eecc2d569e78268"
sys.path.insert(0, str(ROOT))
from amendment01.statistics import equal_block_point, support_statistics, validate_systems, vehicle_jackknife
from amendment01.terminal import DELTA_MM, terminal_statement


COUNT = 0


def log(name, actual, expected):
    global COUNT
    if actual != expected:
        raise AssertionError(f"{name}: observed {actual!r}, expected {expected!r}")
    COUNT += 1
    print("PASS", json.dumps(dict(case=name, observed=actual, expected=expected), sort_keys=True), flush=True)


def near(name, actual, expected):
    log(name, math.isclose(actual, expected, rel_tol=0, abs_tol=1e-12), True)


def refuses(name, call, expected):
    try:
        call()
    except ValueError as exc:
        log(name, str(exc), expected)
    else:
        raise AssertionError(name + " accepted invalid input")


def module(path):
    spec = importlib.util.spec_from_file_location("amendment_stats_frozen_d5", path)
    item = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(item)
    return item


def raw_oracle(left, right, ids, roster, metric):
    # Independent hierarchy using math.fsum and explicit recording/day collections.
    recs = {}
    for wid in ids:
        row = left[wid]
        day, rec = row["vehicle_day"], row["recording"]
        recs.setdefault((day, rec), []).append(float(row[metric]) - float(right[wid][metric]))
    days = {}
    for (day, _), vals in recs.items():
        days.setdefault(day, []).append(math.fsum(vals) / len(vals))
    out = ({}, {}, {})
    positions = {"X": 0, "Y": 1, "other": 2}
    for day, vals in days.items():
        value = math.fsum(vals) / len(vals)
        out[positions[roster[day]]][day] = -value if roster[day] == "Y" else value
    return out


def point_oracle(tables):
    if not tables[0] or not tables[1]:
        return None
    return (math.fsum(tables[0].values()) / len(tables[0]) +
            math.fsum(tables[1].values()) / len(tables[1])) / 2


def jackknife_oracle(tables, identities):
    vehicles = sorted({identities[d]["vehicle"] for d in set(tables[0]) | set(tables[1])})
    vals = []
    for vehicle in vehicles:
        retained = tuple({day: val for day, val in table.items() if identities[day]["vehicle"] != vehicle}
                         for table in tables)
        value = point_oracle(retained)
        if value is None:
            return None
        vals.append(value)
    center = math.fsum(vals) / len(vals)
    return math.sqrt((len(vals) - 1) / len(vals) * math.fsum((v - center) ** 2 for v in vals))


def fixture():
    authority, roster, identities = {}, {}, {}
    systems = tuple({} for _ in range(4))
    for block in ("X", "Y"):
        for number in range(1, 7):
            day = f"date-{number:02d}-veh-{block}-{number}"
            roster[day] = block
            identities[day] = dict(vehicle=f"{block}-{number}", date=f"date-{number:02d}")
            for rec, offsets in (("A", (0, 2)), ("B", (-1,))):
                for window, offset in enumerate(offsets):
                    wid = f"{day}-{rec}-{window}"
                    recording = f"{day}-rec-{rec}"
                    authority[wid] = dict(vehicle_day=day, recording=recording, block=block)
                    first = number if block == "X" else 2 * number
                    second = 3 * number + 1 if block == "X" else number + 1
                    sign = 1 if block == "X" else -1
                    raw1, raw2 = sign * (first + offset), sign * (second + offset)
                    for model, difference in zip(systems, (raw1, 0, raw2, 0)):
                        model[wid] = dict(vehicle_day=day, recording=recording,
                                          J=100 + difference, H=200 + 2 * difference, Hdel=50 + difference / 4)
                    if block == "X" and number == 1:
                        systems[2][wid]["J"] = None
                    if block == "Y" and number == 6:
                        systems[3][wid]["H"] = None
    roster["unused-roster-day"] = "X"
    identities["unused-roster-day"] = dict(vehicle="unseen-vehicle", date="unused")
    return systems, authority, roster, identities


def run_statistics(d5):
    tables = ({"x1": 1.0, "x2": 3.0, "x3": 5.0, "x4": 7.0}, {"y1": 2.0, "y2": 6.0}, {})
    roster = dict(x1="X", x2="X", x3="X", x4="X", y1="Y", y2="Y", unused="X")
    identities = {day: dict(vehicle=vehicle, date=day)
                  for day, vehicle in dict(x1="X-A", x2="X-A", x3="X-B", x4="X-B",
                                           y1="Y-A", y2="Y-B", unused="Z").items()}
    result = vehicle_jackknife(tables, roster, identities)
    log("contributing_vehicle_count", result["n"], 4)
    log("hand_computed_omission_points", [r["point"] for r in result["omissions"]], [5.0, 3.0, 5.0, 3.0])
    near("hand_computed_se", result["se_mm"], math.sqrt(3))
    log("small_day_support_point_remains", result["point"], 4.0)
    log("small_day_support_jackknife_usable", result["usable"], True)
    log("small_day_support_d5_unavailable", d5.band(tables, d5.CONTRASTS["e"])["reason"], "insufficient_days")
    same = deepcopy(identities)
    same["y2"]["vehicle"] = "Y-A"
    empty = vehicle_jackknife(tables, roster, same)
    log("empty_leave_one_retains_denominator", empty["n"], 3)
    log("empty_leave_one_reason", empty["reason"], "empty_block_after_omission")
    log("empty_leave_one_keeps_failed_row", empty["omissions"][-1]["effective_days"], [4, 0, 0])
    log("empty_leave_one_se_is_na", empty["se_mm"], None)
    no_x = vehicle_jackknife(({}, tables[1], {}), roster, identities)
    log("original_empty_block", no_x["reason"], "empty_original_block")
    one = {day: dict(vehicle="one", date=day) for day in roster}
    log("fewer_than_two_vehicles", vehicle_jackknife(tables, roster, one)["reason"], "fewer_than_two_effective_vehicles")
    bad = (dict(tables[0], x1=float("nan")), tables[1], {})
    refuses("nonfinite_day_integrity", lambda: vehicle_jackknife(bad, roster, identities), "nonfinite day value")

    systems, authority, roster, identities = fixture()
    computed = support_statistics(systems, authority, roster, identities, d5)
    for metric in ("J", "H", "Hdel"):
        views = computed[metric]
        log(metric + "_four_support_rows", sorted(views), ["first_common", "first_original", "pooled", "second_common"])
        first_ids = sorted(wid for wid in systems[0].keys() & systems[1].keys()
                           if systems[0][wid][metric] is not None and systems[1][wid][metric] is not None)
        common_ids = sorted(wid for wid in set.intersection(*(set(s) for s in systems))
                            if all(s[wid][metric] is not None for s in systems))
        expected_first = raw_oracle(systems[0], systems[1], first_ids, roster, metric)
        expected_common1 = raw_oracle(systems[0], systems[1], common_ids, roster, metric)
        expected_common2 = raw_oracle(systems[2], systems[3], common_ids, roster, metric)
        expected_pooled = tuple({day: (value + expected_common2[i][day]) / 2 for day, value in table.items()}
                                for i, table in enumerate(expected_common1))
        targets = dict(first_original=expected_first, first_common=expected_common1,
                       second_common=expected_common2, pooled=expected_pooled)
        for name, expected in targets.items():
            observed = views[name]
            log(metric + "_" + name + "_tables", observed["tables"], expected)
            near(metric + "_" + name + "_point", observed["bands"]["e"]["point"], point_oracle(expected))
            near(metric + "_" + name + "_jackknife", observed["jackknife"]["se_mm"],
                 jackknife_oracle(expected, identities))
            log(metric + "_" + name + "_no_direction", observed["direction_qualified"], False)
        log(metric + "_pooled_day_count_preserved",
            [len(t) for t in views["pooled"]["tables"]], [len(t) for t in expected_common1])
    log("original_support_retained", computed["J"]["first_original"]["coverage"]["X"]["valid_days"], 6)
    log("common_support_restricted", computed["J"]["first_common"]["coverage"]["X"]["valid_days"], 5)
    log("effective_n_recomputed", computed["J"]["first_common"]["jackknife"]["n"], 11)
    log("first_original_not_common_se",
        computed["J"]["first_original"]["jackknife"]["se_mm"] != computed["J"]["first_common"]["jackknife"]["se_mm"], True)
    changed = deepcopy(systems)
    wid = sorted(authority)[0]
    for model in changed[2:]:
        model[wid]["recording"] = "same-second-pair-but-wrong-frozen-recording"
    refuses("second_pair_mutual_remap_rejected", lambda: validate_systems(changed, authority, roster, identities),
            "system 2 window identity differs from authority")
    changed = deepcopy(systems)
    changed[3][wid]["Hdel"] = float("inf")
    refuses("nonfinite_per_window_integrity", lambda: validate_systems(changed, authority, roster, identities),
            "nonfinite Hdel")
    unchanged = support_statistics(systems[:2], authority, roster, identities, d5)
    log("single_pair_has_only_original_support", sorted(unchanged["J"]), ["first_original"])


def usable(lower=-1, upper=1, point=0):
    return dict(usable=True, lower=lower, upper=upper, point=point, reason=None)


def unavailable(reason="observed_se_zero"):
    return dict(usable=False, lower=None, upper=None, point=0.0, reason=reason)


def run_terminal():
    first_j = usable()
    log("integrity_priority", terminal_statement(None, None, None, integrity_ok=False)["branch"], "integrity_stop")
    log("incomplete_gate_priority", terminal_statement(None, None, None, gates_ready=False)["branch"], "waiting_gates")
    for metric in ("J", "H", "Hdel"):
        answer = terminal_statement(unavailable(), True, "available", usable(2, 3, 2.5), 2, 2, metric=metric)
        log(metric + "_j_no_band_priority", answer["main_sentence"], "精度未定")
        answer = terminal_statement(first_j, False, "available", usable(2, 3, 2.5), 2, 2, metric=metric)
        log(metric + "_single_pair_no_direction", answer["main_sentence"], "方向未定（单对）")
        for state in ("waiting_start", "training", "acceptance"):
            out = terminal_statement(first_j, True, state, metric=metric)
            log(metric + "_" + state + "_provisional", (out["branch"], out["main_sentence"], out["final"]),
                ("provisional", None, False))
        out = terminal_statement(first_j, True, "unavailable", metric=metric, unavailable_reason="no legal recovery permission")
        log(metric + "_established_unavailable", out["main_sentence"], "已触发，重复不可用，方向未定")
        out = terminal_statement(first_j, True, "available", unavailable("insufficient_days"), -1, 1, metric=metric)
        log(metric + "_no_pooled_band_before_sign", out["branch"], "precision_not_met")
        out = terminal_statement(first_j, True, "available", usable(-4, 4), -1, 1, metric=metric)
        log(metric + "_wide_before_opposite_points", out["branch"], "precision_not_met")
        out = terminal_statement(first_j, True, "available", usable(-DELTA_MM, DELTA_MM), 1, 1, metric=metric)
        log(metric + "_equal_precision_not_wide", out["reason"], "pooled_band_touches_or_contains_zero")
        out = terminal_statement(first_j, True, "available", usable(1, 2, 1.5), 1, 2, metric=metric)
        log(metric + "_aligned_positive", (out["main_sentence"], out["direction"]), ("名义上更高", "higher"))
        out = terminal_statement(first_j, True, "available", usable(-2, -1, -1.5), -1, -2, metric=metric)
        log(metric + "_aligned_negative", (out["main_sentence"], out["direction"]), ("名义上更低", "lower"))
        for lower, upper in ((0, 1), (-1, 0), (-1, 1)):
            out = terminal_statement(first_j, True, "available", usable(lower, upper), 1, 1, metric=metric)
            log(metric + f"_touching_{lower}_{upper}", out["reason"], "pooled_band_touches_or_contains_zero")
        for left, right in ((None, 1), (1, None), (0, 1), (1, 0), (-1, 1), (-1, -1)):
            out = terminal_statement(first_j, True, "available", usable(1, 2, 1.5), left, right, metric=metric)
            log(metric + f"_unaligned_{left}_{right}", out["direction_qualified"], False)
    refuses("missing_unavailability_reason",
            lambda: terminal_statement(first_j, True, "unavailable"), "missing established unavailability reason")
    refuses("nonfinite_common_point",
            lambda: terminal_statement(first_j, True, "available", usable(1, 2), float("nan"), 1),
            "nonfinite common-support point")
    refuses("non_main_contrast_has_no_direction_api",
            lambda: terminal_statement(first_j, True, "available", usable(1, 2), 1, 1, metric="delta"),
            "invalid main metric or append decision")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", type=Path, required=True)
    parser.add_argument("--plan-sha256", required=True)
    args = parser.parse_args()
    got = hashlib.sha256(args.plan.read_bytes()).hexdigest()
    log("acceptance_plan_binding", got, args.plan_sha256)
    before = hashlib.sha256(BASELINE.read_bytes()).hexdigest()
    log("frozen_d5_binding", before, BASELINE_SHA)
    d5 = module(BASELINE)
    run_statistics(d5)
    run_terminal()
    log("frozen_d5_after", hashlib.sha256(BASELINE.read_bytes()).hexdigest(), before)
    print("STATISTICS_TERMINAL_PASS", json.dumps(dict(checks=COUNT, real_data_opened=0, remote_calls=0)))


if __name__ == "__main__":
    main()
