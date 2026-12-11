"""Verified cache and ledger adapters. Only NuPlanTruth can open a real truth file."""

import csv
from dataclasses import dataclass
import json
import os
from pathlib import Path
from types import SimpleNamespace

import numpy as np

from cl131 import cache_build as CB, ledger as L
from cl131.common import sha256_file
from cl162 import core as PC, features_v1 as FV
import cl240_core as C
import cl243_core as P
import cl244_core as Q

from features import (
    ALL_NAMES, COUNTS, REP_NAMES, S0_NAMES, assemble, history_columns,
    ledger_summary, scenario_fold,
)


WOMD_ROOT = Path("/mnt/evo/thsxw/womd_eval/formal_v1")
WOMD_INDEX = {
    20261006: "a540ac6f084f4ca96a01b39f148b343a2d430fea234e9d567174e7492bb9dba9",
    20261007: "e312c05e1b2de6e4a1e1592887542d2357003989f69e6018c898ab6938b682eb",
}
WOMD_N = 5858
WOMD_ACTIONS = 2505514 - 77678
WOMD_CACHE_SHA = "cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f"
CTX_CSV_NAMES = tuple(f"ctx_{name}" for name in FV.CTX_NAMES)
HISTORY_COLUMNS = ("scenario_id", *ALL_NAMES[:2], *COUNTS, "N_w", "L_w", *CTX_CSV_NAMES)


def check_sha(path, expected):
    actual = sha256_file(path)
    if actual != expected:
        raise ValueError(f"SHA-256 differs for {path}: {actual}, expected {expected}")
    return actual


def read_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def read_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write_csv(path, columns, rows):
    with open(path, "x", newline="", encoding="utf-8") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(columns)
        out.writerows(rows)


def confined_path(root, rel):
    path = (root / rel).resolve(strict=True)
    if not path.is_relative_to(root):
        raise ValueError(f"Path escapes allowed root {root}: {rel}")
    return path


def nuplan_features(cfg, dev):
    cache = Path(cfg["cache"])
    _, rows = CB.cache_index(cache)
    events = {r["window_id"]: r for r in read_csv(Path(cfg["features"]) / "eval_windows.csv")}
    if not np.array_equal(dev.repl, dev.L >= 1):
        raise ValueError("nuPlan replaceable does not agree with L_w >= 1")
    common, ctx = [], []
    for w, l_w in zip(dev.window_id, dev.L):
        n_w = int(events[w]["N_w"])
        _, arrays = CB.load_window(cache, rows[w])
        shared, context = history_columns(arrays, n_w, l_w)
        common.append(shared)
        if context is not None:
            ctx.append(context)
    common, ctx = np.stack(common), np.stack(ctx)
    x_o = np.load(Path(cfg["features"]) / "x_o.npy", mmap_mode="r", allow_pickle=False)
    ctx_cols = [FV.X_O_NAMES.index("ctx_" + nm) for nm in FV.CTX_NAMES]
    ref_ctx = x_o[(C.K * dev.widx[dev.repl])[:, None], ctx_cols]
    ctx_diff = float(np.max(np.abs(ctx - ref_ctx)))
    v0_diff = float(np.max(np.abs(common[:, 4] - dev.v0)))
    if not (ctx_diff <= 1e-9 and v0_diff <= 1e-6):
        raise ValueError(f"nuPlan historical F0 check failed: ctx={ctx_diff}, v0={v0_diff}")
    return common, ctx, {"ctx_max_abs": ctx_diff, "v0_max_abs": v0_diff}


def nuplan_ledger(seed, dev):
    root = Path(seed["ledger"])
    rows = L._ledger_rows(root)
    if set(rows) != set(dev.window_id):
        raise ValueError(f"nuPlan ledger window set differs for {seed['system']}")
    return root, rows


def nuplan_shard(ledger, w):
    root, rows = ledger
    arrays, side = L.load_shard(root, rows[w])
    if side["window_id"] != w:
        raise ValueError(f"nuPlan ledger window identity differs for {w}")
    return arrays


def s0_index(arrays):
    index = np.flatnonzero(arrays["a_type"] == C.A_S0)
    if len(index) != 1:
        raise ValueError("Ledger must have exactly one S0 row")
    return int(index[0])


def nuplan_summaries(ledger, wids):
    summaries = []
    worst = 0.0
    for w in wids:
        arrays = nuplan_shard(ledger, w)
        s0 = s0_index(arrays)
        row = ledger_summary(arrays, s0)
        expected = Q.s0_summary(arrays["traj"][s0], arrays["probs"][s0])
        worst = max(worst, float(np.max(np.abs(row - expected))))
        if not np.isfinite(row).all() or row.tobytes() != expected.tobytes():
            raise ValueError(f"nuPlan S0 summary differs for {w}")
        summaries.append(row)
    return np.stack(summaries), worst


class NuPlanTruth:
    def __init__(self, cfg, seed, run_root):
        from cl131 import scoring as SC
        from cl131.common import check_split

        system = seed["system"]
        entry = run_root / "access_entry_40.md"
        if not entry.is_file():
            raise ValueError("The pre-access log entry is missing")
        unlock = read_json(seed["unlock"])
        gate = check_split("dev", "scoring", unlock)
        with (run_root / f"DEV_TRUTH_STARTED_s{system}.json").open("x", encoding="utf-8") as f:
            json.dump(gate, f, sort_keys=True)
        self.reader = SC.H5Truth("dev", cfg["h5"], cfg["cache"], "scoring", unlock)
        self.count = 0

    def __call__(self, w):
        gt, mask = self.reader.get(w)
        self.count += 1
        if not np.asarray(mask)[:30].astype(bool).all():
            raise ValueError(f"Incomplete nuPlan scoring frames for {w}")
        return np.asarray(gt, dtype=np.float64)[:30, :2]

    def __enter__(self):
        return self

    def __exit__(self, *exception):
        self.reader.f.close()


@dataclass
class Trajectories:
    s0: np.ndarray
    replacements: np.ndarray
    identities: np.ndarray

    @classmethod
    def from_shard(cls, arrays, l_w, row_offset):
        s0 = s0_index(arrays)
        swap = arrays["a_type"] == C.A_REP
        selected = swap.copy()
        selected[s0] = True
        top, mode = C.top1_xy(arrays["traj"][selected], arrays["probs"][selected])
        if not np.array_equal(mode, arrays["top1"][selected]):
            raise ValueError("Ledger Top-1 mode differs from the stored probabilities")
        slot = arrays["o_slot"][swap]
        candidate = arrays["i_index"][swap]
        if not (
            np.array_equal(slot, np.repeat(np.arange(1, C.K + 1), l_w))
            and np.array_equal(candidate, np.tile(np.arange(l_w), C.K))
        ):
            raise ValueError("Replacement action order differs from CL253")
        if s0 != 0 or not np.isfinite(top).all():
            raise ValueError("Expected a finite S0 row first")
        identities = np.column_stack((row_offset + np.arange(len(slot)), slot, candidate))
        return cls(top[0], top[1:], identities)


def nuplan_reader(dev, ledger):
    def load(i):
        offset = int(dev.row_off[dev.widx[i]]) if dev.repl[i] else 0
        return Trajectories.from_shard(nuplan_shard(ledger, dev.window_id[i]), int(dev.L[i]), offset)

    return load


class WomdCache:
    def __init__(self):
        self.root = WOMD_ROOT / "cache"
        index = confined_path(self.root, "WINDOWS.jsonl")
        check_sha(index, WOMD_CACHE_SHA)
        with index.open(encoding="utf-8") as f:
            self.rows = sorted((json.loads(line) for line in f), key=lambda r: r["superset_index"])
        self.ids = [r["scenario_id"] for r in self.rows]
        self.indices = np.array([r["superset_index"] for r in self.rows])
        if len(set(self.ids)) != WOMD_N or len(self.rows) != WOMD_N or len(set(self.indices)) != WOMD_N:
            raise ValueError("WOMD cache window or superset index set differs")

    def load(self, i):
        row = self.rows[i]
        for k in ("meta_file", "npz_file"):
            confined_path(self.root, row[k])
        meta, arrays = CB.load_window(self.root, row)
        if not (
            meta["window_id"] == row["window_id"] == meta["scenario_id"] == row["scenario_id"]
            and meta["superset_index"] == row["superset_index"] and meta["future_zero"] is True
        ):
            raise ValueError(f"WOMD cache identity or history-only marker differs at {self.indices[i]}")
        return meta, arrays


class WomdLedger:
    def __init__(self, seed, cache):
        self.root = WOMD_ROOT / "phase_b_r3" / f"ledger_{seed}"
        index = confined_path(self.root, "INDEX.json")
        check_sha(index, WOMD_INDEX[seed])
        rows = read_json(index)
        self.rows = sorted(rows, key=lambda r: r["superset_index"])
        if [(r["scenario_id"], r["superset_index"]) for r in self.rows] != list(zip(cache.ids, cache.indices)):
            raise ValueError(f"WOMD ledger and cache index differ for {seed}")
        header = read_json(confined_path(self.root, "HEADER.json"))
        if (header["seed"], header["store"], header["cache_index_sha256"]) != (seed, "xy30", WOMD_CACHE_SHA):
            raise ValueError(f"WOMD ledger provenance differs for {seed}")

    def load(self, i, *, full_s0=False):
        row = self.rows[i]
        path = confined_path(self.root, row["file"])
        check_sha(path, row["sha256"])
        keys = ["traj", "probs", "top1", "a_type", "o_slot", "i_index"]
        if full_s0:
            keys.append("full_s0")
        with np.load(path, allow_pickle=False) as f:
            return {key: f[key] for key in keys}


def womd_features(output, seeds, progress):
    cache = WomdCache()
    common, ctx, n_values, l_values, identities = [], [], [], [], []
    for i in range(WOMD_N):
        meta, arrays = cache.load(i)
        n_w, l_w = meta["N_w"], meta["L_w"]
        expected = L.actions_for(meta)
        if len(meta["cand_ids"]) != l_w:
            raise ValueError(f"WOMD L_w differs from action metadata at {cache.indices[i]}")
        shared, context = history_columns(arrays, n_w, l_w)
        common.append(shared)
        if context is not None:
            ctx.append(context)
        n_values.append(n_w)
        l_values.append(l_w)
        identities.append(np.asarray(expected))
        if (i + 1) % 1000 == 0:
            progress(f"A WOMD cache {i + 1}/{WOMD_N}")
    common, ctx, n_values, l_values = map(np.asarray, (common, ctx, n_values, l_values))
    folds = np.array([scenario_fold(w) for w in cache.ids])
    repl = l_values >= 1
    expected_actions = sum(len(a) for a in identities)
    if expected_actions != WOMD_ACTIONS:
        raise ValueError(f"WOMD action total {expected_actions} != {WOMD_ACTIONS}")

    summaries = {}
    for seed in seeds:
        ledger = WomdLedger(seed, cache)
        values = []
        for i, expected in enumerate(identities):
            arrays = ledger.load(i, full_s0=True)
            actual = np.column_stack([arrays[x] for x in ("a_type", "o_slot", "i_index")])
            if not np.array_equal(actual, expected) or len(actual) + cache.rows[i]["order"] != ledger.rows[i]["actions"]:
                raise ValueError(f"WOMD action identity differs for {seed}, index {cache.indices[i]}")
            s0 = s0_index(arrays)
            traj, full = arrays["traj"][s0], arrays["full_s0"][:, :30, :2]
            if traj.shape != full.shape or traj.dtype != full.dtype or traj.tobytes() != full.tobytes():
                raise ValueError(f"WOMD S0 and full_s0 differ for {seed}, index {cache.indices[i]}")
            values.append(ledger_summary(arrays, s0))
            if (i + 1) % 1000 == 0:
                progress(f"A WOMD S0 {seed} {i + 1}/{WOMD_N}")
        summaries[seed] = np.stack(values)
        all_features, rep_features = assemble(common, ctx, summaries[seed], repl)
        if all_features.shape != (WOMD_N, len(ALL_NAMES)) or rep_features.shape != (repl.sum(), len(REP_NAMES)):
            raise ValueError("WOMD F0 feature layout differs")

    output.mkdir()
    write_csv(output / "FOLDS_WOMD.csv", ("scenario_id", "superset_index", "fold"), zip(cache.ids, cache.indices, folds))
    ctx_iter = iter(ctx)
    history_rows = (
        (wid, *row, n_w, l_w, *(next(ctx_iter) if can_swap else [""] * len(FV.CTX_NAMES)))
        for wid, row, n_w, l_w, can_swap in zip(cache.ids, common, n_values, l_values, repl)
    )
    write_csv(output / "FEATURES_WOMD_HISTORY.csv", HISTORY_COLUMNS, history_rows)
    for seed, array in summaries.items():
        write_csv(output / f"FEATURES_WOMD_S0_s{seed}.csv", ("scenario_id", *S0_NAMES),
                  ((w, *row) for w, row in zip(cache.ids, array)))
    quantiles = [0.0, 0.1, 0.25, 0.5, 0.75, 0.9, 1.0]
    return {
        "windows": WOMD_N, "replaceable": int(repl.sum()), "actions_per_seed": expected_actions,
        "fold_counts": np.bincount(folds, minlength=5).tolist(),
        "p3_counts": np.bincount(P.stratum_p3(common[:, 4]), minlength=3).tolist(),
        "quantiles": quantiles,
        "N_w": np.quantile(n_values, quantiles).tolist(),
        "L_w": np.quantile(l_values, quantiles).tolist(),
        "v0": np.quantile(common[:, 4], quantiles).tolist(),
        "s0_full_match": {seed: WOMD_N for seed in seeds},
        "file_sha256": {f.name: sha256_file(f) for f in sorted(output.iterdir())},
    }


def womd_table(ids, fold, speed, length, indices):
    # As in Dev, the integer day and recording indices map back to their names.
    ordinal = np.arange(len(ids))
    return SimpleNamespace(
        window_id=list(ids), fold=fold, v0=speed, L=length, repl=length >= 1, n=len(ids),
        superset_index=indices, day=ordinal, rec=ordinal, day_names=list(ids), rec_names=list(ids),
        day_city=dict.fromkeys(ordinal, "WOMD"),
    )


def select_womd_history(feature_dir, cache, final_ids):
    history = read_csv(feature_dir / "FEATURES_WOMD_HISTORY.csv")
    folds = read_csv(feature_dir / "FOLDS_WOMD.csv")
    ids = cache.ids
    if [r["scenario_id"] for r in history] != ids or [r["scenario_id"] for r in folds] != ids:
        raise ValueError("WOMD feature and fold rows disagree with cache order")
    if not set(final_ids).issubset(ids):
        raise ValueError("Unknown scenario in final window set")
    pos = np.array([i for i, w in enumerate(ids) if w in final_ids], dtype=int)
    kept = [history[i] for i in pos]
    common = np.array([[float(r[c]) for c in ALL_NAMES[:5]] for r in kept])
    length = np.array([int(r["L_w"]) for r in kept])
    ctx = np.array([[float(r[c]) for c in CTX_CSV_NAMES] for r, l_w in zip(kept, length) if l_w >= 1])
    fold = np.array([int(folds[i]["fold"]) for i in pos])
    table = womd_table([ids[i] for i in pos], fold, common[:, 4], length, cache.indices[pos])
    all_lengths = np.array([int(r["L_w"]) for r in history])
    offsets = np.concatenate(([0], np.cumsum(C.K * all_lengths[:-1])))
    return table, common, ctx, pos, offsets
