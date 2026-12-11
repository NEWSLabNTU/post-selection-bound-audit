"""WOMD STAND-IN dry runs using only verified history and ledger outputs."""

import argparse
from dataclasses import dataclass
import json
from pathlib import Path

import numpy as np

import cl240_core as C
import cl243_core as P
import cl244_core as Q
import cl244_run as R244
import cl247_core as H
from cl253_core import state
from cl131.common import sha256_file
from cl162 import core as PC

from adapters import (
    Trajectories, WOMD_INDEX, WOMD_ROOT, WomdCache, WomdLedger, read_csv,
    select_womd_history, write_csv,
)
from analysis_core import ARMS, CorrectionTable, score_errors
from features import S0_NAMES, assemble
from prepare_womd import require_space


TAG = "STAND-IN"
LEVEL = 0.9833
ENDPOINTS = {"S(F0)-C-eval": "W1", "C-train-S0": "W3"}
STATES = {"jia": "甲", "yi": "乙", "bing": "丙", "ding": "丁", "wu": "戊"}


def log(msg):
    print(f"{TAG} {msg}", flush=True)


def save_json(path, value):
    require_space()
    with path.open("x", encoding="utf-8") as f:
        json.dump({TAG: R244.strip(value)}, f, allow_nan=False, sort_keys=True, indent=2, ensure_ascii=False)
        f.write("\n")


def scenario_agg(dev, values, keep=None):
    values = np.asarray(values, dtype=np.float64)
    if values.shape != (dev.n,):
        raise ValueError("Expected one value per scenario")
    selected = values if keep is None else values[keep]
    return {"mean": float(selected.mean())}


def estimate(dev, values, draws, level):
    sample_means = values[draws].mean(axis=1)
    edge = (1.0 - level) / 2
    low, high = np.quantile(sample_means, (edge, 1.0 - edge), method="linear")
    return {"point": scenario_agg(dev, values)["mean"], "low": float(low), "high": float(high)}


def check_aggregation():
    from types import SimpleNamespace

    dev = SimpleNamespace(n=10)
    baseline = np.arange(10, dtype=float)
    increment = np.zeros(10)
    increment[[0, 9]] = [2, 8]
    keep = np.array([True] * 9 + [False])
    if scenario_agg(dev, increment)["mean"] != 1.0 or scenario_agg(dev, increment, keep)["mean"] != 2 / 9:
        raise ValueError("Ten-scenario hand-calculated means or zero extension differ")
    draws = np.array([np.arange(10), np.zeros(10, dtype=int), np.full(10, 9)])
    total = baseline + increment
    interval = estimate(dev, total - baseline, draws, 0.5)
    expected = {"point": 1.0, "low": 1.5, "high": 5.0}
    if interval != expected:
        raise ValueError("Ten-scenario paired interval differs")


def stand_in_truth(cache, requested):
    generated = {}
    t = np.arange(1, 31, dtype=float) / 10
    for i, (w, j) in enumerate(zip(cache.ids, cache.indices)):
        if w not in requested:
            continue
        _, arrays = cache.load(i)
        cv = H.cv_pred(arrays["s0_obj_trajs"][0, :, :2], arrays["s0_obj_trajs_mask"][0])
        if cv is None:
            continue
        g = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261118, 279, int(j)])))
        a, b, c = g.normal(0, 0.4), g.normal(0, 0.15), g.normal(0, 0.3)
        generated[w] = cv + np.column_stack((a * t + 0.5 * b * t ** 2, 0.5 * c * t ** 2))
    return generated


def synthetic_table(speed, error):
    active = speed >= 0.5
    cuts = P.decile_cuts(speed[active])
    layers = P.stratum_p10(speed, cuts)
    median = np.empty((10, 30, 2))
    for i in range(10):
        median[i] = Q.stratum_median(error, np.flatnonzero(active & (layers == i)))
    return CorrectionTable(cuts, 0.5 * median)


@dataclass
class SeedResult:
    arrays: dict
    selected: list
    mean_max_abs: float


def run_seed(feature_dir, cache, dev, common, ctx, pos, offsets, truth, seed, workers):
    summary = read_csv(feature_dir / f"FEATURES_WOMD_S0_s{seed}.csv")
    if [r["scenario_id"] for r in summary] != cache.ids:
        raise ValueError(f"{TAG} S0 features do not align for {seed}")
    summary = np.array([[float(summary[p][name]) for name in S0_NAMES] for p in pos])
    _, rep = assemble(common, ctx, summary, dev.repl)
    ledger = WomdLedger(seed, cache)

    actions = [
        Trajectories.from_shard(ledger.load(p), int(l_w), offsets[p])
        for p, l_w in zip(pos, dev.L)
    ]
    y0 = np.stack([a.s0 for a in actions])
    y = np.stack([truth[w] for w in dev.window_id])
    error = y0 - y
    external = synthetic_table(dev.v0, error)
    result = score_errors(
        dev, rep, actions.__getitem__, y0, error, PC, scenario_agg, strict_tables=True,
        external=external, workers=workers, progress=lambda msg: log(f"{seed}: {msg}"),
    )
    arrays = {
        "S0_ADE": C.ade_mm(y0, y), "C-train-S0": result.external, "C-eval-S0": result.baseline,
        "C-eval-C-train": result.baseline - result.external,
        **{f"{a}(F0)-C-eval": result.increments[a] for a in ARMS},
        **{f"{a}(F0)-S0": result.totals[a] for a in ARMS},
        **{f"{a}(F0)_act": result.acted[a].astype(int) for a in ARMS},
        "S(F0)_replacement_row": result.replacement,
    }
    if not all(np.isfinite(a).all() for a in arrays.values()):
        raise ValueError(f"{TAG} non-finite result for seed {seed}")
    if np.any(result.acted["S"] & ~dev.repl):
        raise ValueError(f"{TAG} S(F0) acted outside the replaceable set for seed {seed}")
    for arm in ARMS:
        if np.any(result.increments[arm][~result.acted[arm]] != 0):
            raise ValueError(f"{TAG} {arm}(F0) increment outside acted windows for seed {seed}")
    if np.any(result.external[dev.v0 < 0.5] != 0):
        raise ValueError(f"{TAG} C-train applied below 0.5 m/s for seed {seed}")
    quantity_names = (*ENDPOINTS, "C-eval-S0", "C-eval-C-train", "C(F0)-C-eval", "CG(F0)-C-eval")
    worst = max(abs(float(sum(arrays[k]) / dev.n) - scenario_agg(dev, arrays[k])["mean"]) for k in quantity_names)
    if worst > 1e-9:
        raise ValueError(f"{TAG} scene-mean verification failed for {seed}: {worst}")
    return SeedResult(arrays, result.selected, worst)


def summarize(dev, results, level):
    keys = ("C-train-S0", "C-eval-S0", "C-eval-C-train", *(f"{a}(F0)-C-eval" for a in ARMS))
    draw = np.random.Generator(np.random.PCG64(20261115)).integers(0, dev.n, size=(2000, dev.n))
    same_scene = {k: np.mean([r.arrays[k] for r in results.values()], axis=0) for k in (*keys, "S0_ADE")}
    delta = 0.01 * scenario_agg(dev, same_scene["S0_ADE"])["mean"]
    by_seed = {seed: {k: estimate(dev, r.arrays[k], draw, level) for k in keys} for seed, r in results.items()}
    average = {k: estimate(dev, same_scene[k], draw, level) for k in keys}
    for k, endpoint in ENDPOINTS.items():
        row = average[k]
        row["endpoint"] = endpoint
        row["state"] = STATES[state(row["point"], row["low"], row["high"], delta)]
    return {"delta_W_mm": delta, "interval_level": level, "seeds": by_seed, "average": average}


def attempt(feature_dir, folder, requested, seeds, workers, level, relabel=None):
    cache = WomdCache()
    truth = stand_in_truth(cache, requested)
    dev, common, ctx, pos, offsets = select_womd_history(feature_dir, cache, set(truth))
    if relabel is not None:
        dev.fold = relabel[dev.fold]
    require_space()
    folder.mkdir()
    results = {}
    for seed in seeds:
        log(f"{folder.name} seed {seed} starting, {dev.n} scenarios")
        result = run_seed(feature_dir, cache, dev, common, ctx, pos, offsets, truth, seed, workers)
        require_space()
        write_csv(folder / f"{TAG}_PER_WINDOW_s{seed}.csv",
                  tuple(f"{TAG}|{c}" for c in ("scenario_id", "superset_index", "fold", *result.arrays)),
                  zip(dev.window_id, dev.superset_index, dev.fold, *result.arrays.values()))
        save_json(folder / f"{TAG}_PARAMS_s{seed}.json", result.selected)
        results[seed] = result
        log(f"{folder.name} seed {seed} passed act and aggregate checks")
    summary = summarize(dev, results, level)
    summary.update(scenarios=dev.n, cv_excluded=len(requested) - dev.n, replaceable=int(dev.repl.sum()))
    save_json(folder / f"{TAG}_SUMMARY.json", summary)
    return dev, results, summary


def compare_relabel(dev, original, relabeled_dev, relabeled, permutation):
    if dev.window_id != relabeled_dev.window_id or not np.array_equal(permutation[dev.fold], relabeled_dev.fold):
        raise ValueError(f"{TAG} fold permutation changed the scenario alignment")
    for seed, ref in original.items():
        now = relabeled[seed]
        for name, values in ref.arrays.items():
            if values.tobytes() != now.arrays[name].tobytes():
                left = values.view(np.uint8).reshape(len(values), -1)
                right = now.arrays[name].view(np.uint8).reshape(len(values), -1)
                i = int(np.flatnonzero(np.any(left != right, axis=1))[0])
                raise ValueError(f"{TAG} fold permutation differs for {seed}: {name}, scenario ordinal {i}")
        by_outer = {r["outer_fold"]: r for r in now.selected}
        for row in ref.selected:
            a = row["outer_fold"]
            if dict(row, outer_fold=int(permutation[a])) != by_outer[permutation[a]]:
                raise ValueError(f"{TAG} fold permutation changed selected parameters for seed {seed}, fold {a}")


def fingerprints(folder):
    return {f.name: sha256_file(f) for f in sorted(folder.iterdir())}


def main(feature_dir, final_ids, seeds, level, workers):
    check_aggregation()
    first, second, relabeled = (feature_dir / f"{TAG}_{name}" for name in ("RUN_1", "RUN_2", "RELABEL"))
    dev, original, summary = attempt(feature_dir, first, final_ids, seeds, workers, level)
    attempt(feature_dir, second, final_ids, seeds, workers, level)
    first_sha, second_sha = fingerprints(first), fingerprints(second)
    if first_sha != second_sha:
        names = sorted(k for k in first_sha.keys() | second_sha.keys() if first_sha.get(k) != second_sha.get(k))
        raise ValueError(f"{TAG} rerun bytes differ: {names}")
    permutation = np.array([2, 4, 1, 0, 3])
    rd, rr, _ = attempt(feature_dir, relabeled, final_ids, seeds, workers, level, permutation)
    compare_relabel(dev, original, rd, rr, permutation)
    save_json(feature_dir / f"{TAG}_CHECKS.json", {
        "summary": summary, "byte_identical": True, "relabel_identical": True,
        "fold_permutation": permutation.tolist(), "all_finite": True,
        "S_only_replaceable": True, "zero_when_inactive": True, "ten_scenario_test": True,
        "mean_max_abs_mm": {seed: r.mean_max_abs for seed, r in original.items()},
        "file_sha256": {first.name: first_sha, second.name: second_sha, relabeled.name: fingerprints(relabeled)},
    })
    log("All requested C checks passed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--seeds", nargs="+", type=int, choices=tuple(WOMD_INDEX), default=list(WOMD_INDEX))
    parser.add_argument("--level", type=float, default=LEVEL)
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    if not 0 < args.level < 1:
        parser.error("--level must be between 0 and 1")
    main(WOMD_ROOT / "cl279_port", set(WomdCache().ids), args.seeds, args.level, args.workers)
