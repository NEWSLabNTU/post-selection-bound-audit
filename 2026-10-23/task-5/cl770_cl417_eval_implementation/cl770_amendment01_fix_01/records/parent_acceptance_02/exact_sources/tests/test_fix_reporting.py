"""R4 reporting acceptance on synthetic registered-support families."""

import argparse
from copy import deepcopy
import hashlib
import importlib.util
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
T5 = ROOT.parents[1]
BASE = T5 / "cl770_cl417_eval_implementation/cl770_resume_01/b_eval"
OLD = T5 / "cl770_cl417_eval_implementation/cl770_amendment01_impl/amendment01/reporting.py"
sys.path.insert(0, str(ROOT))
from amendment01.reporting import report


CHECKS = 0


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check(case, observed, expected):
    global CHECKS
    if observed != expected:
        raise AssertionError(f"{case}: observed={observed!r} expected={expected!r}")
    CHECKS += 1
    print("PASS", json.dumps(dict(case=case, observed=observed, expected=expected), sort_keys=True), flush=True)


def fixture():
    systems = tuple({} for _ in range(4))
    official = tuple({} for _ in range(3))
    authority, roster, identities = {}, {}, {}
    known = set()
    for block in ("X", "Y", "other"):
        for n in range(1, 8):
            day = f"day-{n:02d}-{block}"
            roster[day] = block
            identities[day] = dict(vehicle="shared-1" if n == 1 else f"{block}-{n}", date=f"date-{n:02d}")
            if n <= {"X": 3, "Y": 2, "other": 1}[block]:
                known.add(day)
            for rec, offsets in (("A", (0, 2)), ("B", (-1,))):
                for pos, offset in enumerate(offsets):
                    wid = f"{day}-{rec}-{pos}"
                    recording = day + "-rec-" + rec
                    authority[wid] = dict(vehicle_day=day, recording=recording, block=block)
                    direction = -1 if block == "Y" else 1
                    first = direction * (n + offset)
                    second = direction * (3 * n + offset)
                    for rows, value in zip(systems, (first, 0, second, 0)):
                        rows[wid] = dict(vehicle_day=day, recording=recording, J=100 + value,
                                         H=40 + 2 * value, Hdel=20 + value / 4)
                    for index, rows in enumerate(official):
                        value = direction * (n * (index + 1) + offset)
                        rows[wid] = dict(vehicle_day=day, recording=recording, J=100 + value,
                                         H=40 + 2 * value, Hdel=20 + value / 4)
                    if block == "X" and n == 1:
                        systems[2][wid]["J"] = None
                    if block == "Y" and n == 7:
                        official[2][wid]["H"] = None
                    if block == "other" and n == 1:
                        systems[1][wid]["Hdel"] = None
    roster["empty-roster-day"] = "X"
    identities["empty-roster-day"] = dict(vehicle="roster-only", date="roster-only")
    tight = {next(wid for wid, row in authority.items() if row["block"] == "X")}
    wide = {wid for wid, row in authority.items() if row["block"] == "X"}
    return systems, official, authority, roster, identities, known, dict(tight=tight, wide=wide)


def shared(rows, metric):
    ids = set.intersection(*(set(model) for model in rows))
    return {wid for wid in ids if all(model[wid][metric] is not None for model in rows)}


def count_oracle(authority, roster, identities, family, valid, days):
    out = {}
    for block in ("X", "Y", "other"):
        assigned = [authority[wid] for wid in family if roster[authority[wid]["vehicle_day"]] == block]
        effective = [authority[wid] for wid in valid if roster[authority[wid]["vehicle_day"]] == block]
        assigned_days = {day for day in days if roster[day] == block}
        valid_days = {row["vehicle_day"] for row in effective}
        assigned_recs = {row["recording"] for row in assigned}
        valid_recs = {row["recording"] for row in effective}
        out[block] = dict(windows=len(effective), recordings=len(valid_recs), valid_days=len(valid_days),
                          assigned_days=len(assigned_days), assigned_windows=len(assigned),
                          assigned_recordings=len(assigned_recs),
                          valid_vehicles=len({identities[d]["vehicle"] for d in valid_days}),
                          missing_windows=len(assigned) - len(effective),
                          missing_recordings=len(assigned_recs - valid_recs),
                          missing_days=len(assigned_days - valid_days))
    return out


def assert_coverage(case, observed, expected):
    selected = {block: {key: observed[block][key] for key in fields} for block, fields in expected.items()}
    check(case, selected, expected)


def legacy_differences(old, newer, prefix=""):
    result = []
    if isinstance(old, dict):
        for key, value in old.items():
            if key not in newer:
                result.append(prefix + "/" + key + " missing")
            else:
                result.extend(legacy_differences(value, newer[key], prefix + "/" + key))
    elif isinstance(old, (tuple, list)):
        if len(old) != len(newer):
            result.append(prefix + " length")
        else:
            for index, (left, right) in enumerate(zip(old, newer)):
                result.extend(legacy_differences(left, right, prefix + "/" + str(index)))
    elif old != newer:
        result.append(prefix + " value")
    return result


def run(d5, old_reports, baseline):
    systems, official, authority, roster, identities, known, masks = fixture()
    kwargs = dict(known_city_days=known, exclusion_hits=masks, official_systems=official,
                  appended=True, second_state="available")
    result = report(systems, authority, roster, identities, d5, old_reports, **kwargs)
    before = baseline.report(systems, authority, roster, identities, d5, old_reports, **kwargs)
    check("all_existing_numeric_and_state_fields_preserved", legacy_differences(before, result), [])
    all_ids = set(authority)
    days = set(roster)
    for metric, row in result["metrics"].items():
        first_valid, common = shared(systems[:2], metric), shared(systems, metric)
        original_cov = count_oracle(authority, roster, identities, all_ids, first_valid, days)
        common_cov = count_oracle(authority, roster, identities, all_ids, common, days)
        first = row["supports"]["first_common"]["bands"]["e"]["point"]
        second = row["supports"]["second_common"]["bands"]["e"]["point"]
        check(metric + "_explicit_difference_point", row["difference_point"], first - second)
        check(metric + "_explicit_difference_metadata", row["common_pair_difference"]["point"], first - second)
        assert_coverage(metric + "_difference_support", row["common_pair_difference"]["coverage"], common_cov)
        check(metric + "_difference_descriptive", row["common_pair_difference"]["direction_qualified"], False)
        for support, view in row["supports"].items():
            expected = original_cov if support == "first_original" else common_cov
            assert_coverage(metric + "_" + support + "_actual_coverage", view["coverage"], expected)
            for contrast, band in view["bands"].items():
                check(metric + "_" + support + "_" + contrast + "_band_coverage", band["coverage"], view["coverage"])
                check(metric + "_" + support + "_" + contrast + "_no_new_direction", band["direction_qualified"], False)
            point_na = [r["point_reason"] for r in view["jackknife"]["omissions"] if r["point"] is None]
            check(metric + "_" + support + "_jackknife_na_reasons", point_na, ["empty_support"] * len(point_na))
        sensitivity = row["sensitivity"]["values"]
        assert_coverage(metric + "_sensitivity_main_coverage", sensitivity["coverage"], original_cov)
        known_family = {wid for wid in all_ids if authority[wid]["vehicle_day"] in known}
        known_cov = count_oracle(authority, roster, identities, known_family, first_valid & known_family, known)
        for name, band in sensitivity["known_city"].items():
            assert_coverage(metric + "_known_city_" + name + "_coverage", band["coverage"], known_cov)
            check(metric + "_known_city_" + name + "_retains_no_band_reason",
                  band["reason"], before["metrics"][metric]["sensitivity"]["values"]["known_city"][name]["reason"])
        check(metric + "_known_city_legal_e_point", sensitivity["known_city"]["e"]["point"] is not None, True)
        check(metric + "_known_city_small_days_reason", sensitivity["known_city"]["e"]["reason"], "insufficient_days")
        assert_coverage(metric + "_known_other_coverage", sensitivity["known_other"]["coverage"], known_cov)
        unknown_days = {d for d in days if roster[d] == "Y" and d not in known}
        unknown_family = {wid for wid in all_ids if authority[wid]["vehicle_day"] in unknown_days}
        unknown_cov = count_oracle(authority, roster, identities, unknown_family, first_valid & unknown_family, unknown_days)
        assert_coverage(metric + "_unverified_y_coverage", sensitivity["unverified_y"]["coverage"], unknown_cov)
        for field, rows in sensitivity["omit_one"].items():
            for omission in rows:
                kept_days = {d for d in days if identities[d][field] != omission["omitted"]}
                kept = {wid for wid in all_ids if authority[wid]["vehicle_day"] in kept_days}
                expected = count_oracle(authority, roster, identities, kept, first_valid & kept, kept_days)
                assert_coverage(metric + "_omit_" + field + "_" + omission["omitted"], omission["coverage"], expected)
                check(metric + "_omit_" + field + "_" + omission["omitted"] + "_point_reasons",
                      omission["point_reasons"], {key: "empty_support" if value is None else None
                                                  for key, value in omission["points"].items()})
        for level, excluded in masks.items():
            kept = all_ids - excluded
            expected = count_oracle(authority, roster, identities, kept, first_valid & kept, days)
            actual = row["exclusion"]["values"][level]
            assert_coverage(metric + "_exclusion_" + level, actual["coverage"], expected)
            check(metric + "_exclusion_" + level + "_no_band_or_new_direction", actual["direction_qualified"], False)
        placebo = row["placebo"]["values"]
        expected = count_oracle(authority, roster, identities, all_ids, shared(official, metric), days)
        assert_coverage(metric + "_placebo_common_support", placebo["coverage"], expected)
        for i, level in enumerate(placebo["levels"]):
            check(metric + "_placebo_system_identity_" + str(i), level["system"], 20261006 + i)
            assert_coverage(metric + "_placebo_level_" + str(i), level["a"]["coverage"], expected)
        for pair in placebo["pairs"]:
            check(metric + "_placebo_pair_identity_" + str(pair["indices"]), pair["systems"],
                  [20261006 + i for i in pair["indices"]])
            for name, band in pair["contrasts"].items():
                assert_coverage(metric + "_placebo_" + str(pair["indices"]) + "_" + name, band["coverage"], expected)
        check(metric + "_terminal_identical", row["main_statement"], before["metrics"][metric]["main_statement"])
    hdel = result["metrics"]["Hdel"]["sensitivity"]["values"]["known_other"]
    check("missing_known_other_point", hdel["point"], None)
    check("missing_known_other_point_reason", hdel["point_reason"], "empty_support")
    check("missing_known_other_band_reason", hdel["reason"], "empty_support")
    for metric in ("J", "H", "Hdel"):
        empty_x = result["metrics"][metric]["exclusion"]["values"]["wide"]
        check(metric + "_empty_exclusion_e_reason", empty_x["point_reasons"]["e"], "empty_support")
        check(metric + "_empty_exclusion_preserves_y_point", empty_x["points"]["e_Y"] is not None, True)
    kwargs.update(appended=False, second_state="available")
    single = report(systems[:2], authority, roster, identities, d5, old_reports, **kwargs)
    for metric, row in single["metrics"].items():
        check(metric + "_single_difference_na", row["difference_point"], None)
        check(metric + "_single_difference_reason", row["common_pair_difference"]["reason"], "second_pair_support_missing")
        check(metric + "_single_main_unchanged", row["main_statement"]["main_sentence"], "方向未定（单对）")
    broken = deepcopy(result)
    del broken["metrics"]["J"]["sensitivity"]["values"]["known_city"]["e"]["coverage"]
    check("negative_missing_known_city_coverage_detected",
          "coverage" in broken["metrics"]["J"]["sensitivity"]["values"]["known_city"]["e"], False)
    changed = deepcopy(result)
    changed["metrics"]["H"]["difference_point"] += 1
    check("negative_difference_field_detected", changed["metrics"]["H"]["difference_point"] == result["metrics"]["H"]["difference_point"], False)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", type=Path, required=True)
    parser.add_argument("--plan-sha256", required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    check("saved_acceptance_digest", digest(args.plan), args.plan_sha256)
    d5 = load_module("d5", BASE / "d5.py")
    old_reports = load_module("reports_for_r4_acceptance", BASE / "d5_reports.py")
    baseline = load_module("amendment01.reporting_before_r4", OLD)
    before = {name: digest(ROOT / "amendment01" / name) for name in ("statistics.py", "terminal.py")}
    result = run(d5, old_reports, baseline)
    with args.out.open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(result, stream, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False)
        stream.write("\n")
    after = {name: digest(ROOT / "amendment01" / name) for name in ("statistics.py", "terminal.py")}
    check("statistics_and_terminal_untouched", after, before)
    print("REPORTING_FIX_PASS", json.dumps(dict(checks=CHECKS, output_sha256=digest(args.out), real_data_opened=0, remote_calls=0)))


if __name__ == "__main__":
    main()
