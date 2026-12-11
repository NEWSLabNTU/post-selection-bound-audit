"""CL253 v1.1 nuPlan F0 backtest, with one authorized H5Truth pass per seed."""

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path

import numpy as np

from cl131.common import tools_sha256
import cl244_run as R244

from adapters import NuPlanTruth, nuplan_features, nuplan_ledger, nuplan_reader, nuplan_summaries, read_csv, read_json
from analysis_core import ARMS, run
from features import assemble


REFERENCE = Path("/home/thsxw/cl131/cl253_swapinfo/real/out")
DISCRETE = ("fold", "replaceable", "B|CG|F0|act", "B|S|F0|act")
GAIN = ("B|total|baseline", *(f"B|total|{arm}|F0" for arm in ARMS))


def save_json(path, value):
    with path.open("x", encoding="utf-8") as f:
        json.dump(value, f, sort_keys=True, indent=2, allow_nan=False)
        f.write("\n")


def stamp():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def reference_rows(dev, seed):
    rows = read_csv(REFERENCE / f"PER_WINDOW_s{seed}.csv")
    by_id = {r["window_id"]: r for r in rows}
    if set(by_id) != set(dev.window_id) or len(by_id) != len(rows):
        raise ValueError(f"nuPlan reference window identity mismatch for {seed}")
    aligned = [by_id[w] for w in dev.window_id]
    return {
        **{k: np.array([int(r[k]) for r in aligned]) for k in DISCRETE},
        **{k: np.array([float(r[k]) for r in aligned]) for k in GAIN},
    }


def compare_params(got, expected):
    expected_folds = {row["outer_fold"]: row for row in expected}
    tau_error = 0.0
    differences = []
    for row in got:
        a = row["outer_fold"]
        for arm in ARMS:
            for key, value in row[arm].items():
                want = expected_folds[a][arm][key]
                if key == "tau":
                    value, want = float(value), float(want)
                    if np.isfinite(value) and np.isfinite(want):
                        error = abs(value - want)
                        tau_error = max(tau_error, error)
                        if error <= 1e-9:
                            continue
                if value != want:
                    differences.append({"outer_fold": a, "arm": arm, "param": key,
                                        "got": R244.strip(value), "expected": R244.strip(want)})
    return differences, tau_error


def compare(dev, result, expected, parameters):
    discrete = {
        "fold": dev.fold, "replaceable": dev.repl.astype(int),
        "B|CG|F0|act": result.acted["CG"].astype(int), "B|S|F0|act": result.acted["S"].astype(int),
    }
    gain = {"B|total|baseline": result.baseline, **{f"B|total|{k}|F0": v for k, v in result.totals.items()}}
    max_error, counts, failures = {}, {}, {}
    for key, values in discrete.items():
        bad = np.flatnonzero(values != expected[key])
        counts[key] = int(len(bad))
        if len(bad):
            failures[key] = dev.window_id[bad[0]]
    for key, values in gain.items():
        err = np.abs(values - expected[key])
        if not np.isfinite(err).all():
            i = int(np.flatnonzero(~np.isfinite(err))[0])
            max_error[key], failures[key] = None, dev.window_id[i]
        else:
            i = int(np.argmax(err))
            max_error[key] = float(err[i])
            if err[i] > 1e-6:
                failures[key] = dev.window_id[i]
    param_diffs, tau_error = compare_params(result.selected, parameters)
    return {
        "max_abs_mm": max_error, "different_windows": counts, "failure_windows": failures,
        "params_match": not param_diffs, "parameter_differences": param_diffs,
        "tau_max_abs": tau_error, "passed": not failures and not param_diffs,
    }


def main(run_root):
    cfg = read_json(run_root / "config_real.json")
    if tools_sha256() != cfg["tools_sha256"]:
        raise ValueError("cl131 tools_sha256 differs")
    pc, _, dev, _, reporter, _ = R244.load_env(cfg)
    reference = read_json(REFERENCE / "SUMMARY.json")["results"]["per_fold"]
    seeds = cfg["seeds"]
    if list(pc.SYSTEMS) != [s["system"] for s in seeds]:
        raise ValueError("nuPlan seed order differs from the bound Dev")
    common, ctx, checks = nuplan_features(cfg, dev)
    checks["s0_max_abs"] = {}
    features, ledgers, expected = {}, {}, {}
    for seed in seeds:
        system = seed["system"]
        expected[system] = reference_rows(dev, system)
        for name, values in (("fold", dev.fold), ("replaceable", dev.repl)):
            if not np.array_equal(values, expected[system][name]):
                bad = np.flatnonzero(values != expected[system][name])
                save_json(run_root / f"B_CHECK_s{system}.json", {
                    "passed": False, "different_windows": {name: len(bad)},
                    "failure_windows": {name: dev.window_id[bad[0]]},
                })
                raise ValueError(f"Reference {name} mismatch for {system}")
        ledgers[system] = nuplan_ledger(seed, dev)
        summary, max_diff = nuplan_summaries(ledgers[system], dev.window_id)
        checks["s0_max_abs"][system] = max_diff
        _, features[system] = assemble(common, ctx, summary, dev.repl)
        print(f"A nuPlan S0 {system}: {dev.n} windows verified", flush=True)
    save_json(run_root / "A_NUPLAN.json", checks)

    aggregates = {}
    for seed in seeds:
        system = seed["system"]
        started = stamp()
        print(f"B nuPlan {system}: opening authorized dev truth", flush=True)
        with NuPlanTruth(cfg, seed, run_root) as truth:
            try:
                result = run(dev, features[system], nuplan_reader(dev, ledgers[system]), truth, pc, pc.agg3,
                             progress=lambda msg: print(f"B nuPlan {system}: {msg}", flush=True))
            finally:
                save_json(run_root / f"DEV_TRUTH_ACCESS_s{system}.json", {
                    "start_utc": started, "end_utc": stamp(), "windows_read": truth.count,
                    "h5truth_instances": 1, "gate": truth.reader.gate,
                })
        actual = compare(dev, result, expected[system], reference[str(system)]["B"]["F0"])
        save_json(run_root / f"B_CHECK_s{system}.json", actual)
        if not actual["passed"]:
            raise ValueError(f"CL253 F0 backtest differs for {system}. See B_CHECK_s{system}.json")
        aggregates[system] = {
            "baseline": reporter.mean_q(result.baseline),
            **{f"{arm}_total": reporter.mean_q(result.totals[arm]) for arm in ARMS},
            **{f"{arm}_increment": reporter.mean_q(result.increments[arm]) for arm in ARMS},
        }
        print(f"B nuPlan {system}: all eight columns and all five outer folds passed", flush=True)
    save_json(run_root / "B_NUPLAN_REPORTER.json", R244.strip({
        "seeds": aggregates, "average": reporter.average(list(aggregates.values())),
    }))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("run_root", type=Path)
    main(parser.parse_args().run_root)
