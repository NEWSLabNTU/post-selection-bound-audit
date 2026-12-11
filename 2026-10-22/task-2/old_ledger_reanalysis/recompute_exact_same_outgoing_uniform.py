import csv
import hashlib
import json
from collections import defaultdict
from pathlib import Path

import numpy as np


Q1 = Path(r"D:\Codex\2026-10-14\zhe-g\outputs\q1_subset_comparison_v1")
HCACHE = Q1 / "inputs" / "h_cache"
MANIFEST = Q1 / "inputs" / "H_CACHE_SOURCE_MANIFEST.json"
HROOT = Path(r"D:\Codex\2026-10-14\zhe-g\outputs\h_run_v1")
MODE = Path(r"C:\Users\12254\Documents\Codex\outputs\mode_check_v1\tables")
OUT = Path(__file__).resolve().parent
EPS = 1e-12


def sha256(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def read_csv(path):
    with Path(path).open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def recording_equal(values, recordings):
    groups = defaultdict(list)
    for value, recording in zip(values, recordings):
        groups[recording].append(float(value))
    means = np.asarray([np.mean(groups[k]) for k in sorted(groups)], dtype=np.float64)
    return float(means.mean()), len(means)


def describe(values):
    a = np.asarray(values, dtype=np.float64)
    q = np.quantile(a, [0, .05, .25, .5, .75, .95, 1])
    return {
        "n": int(a.size), "mean": float(a.mean()),
        "min": float(q[0]), "p05": float(q[1]), "p25": float(q[2]),
        "median": float(q[3]), "p75": float(q[4]), "p95": float(q[5]),
        "max": float(q[6]), "negative": int((a < 0).sum()),
        "zero": int((a == 0).sum()), "positive": int((a > 0).sum()),
    }


def verify_manifest():
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    bad = []
    checked = 0
    for rel, meta in manifest.items():
        path = HCACHE / Path(rel)
        actual = sha256(path)
        if actual != meta["sha256"] or path.stat().st_size != meta["size"]:
            bad.append(rel)
        checked += 1
    if bad:
        raise AssertionError(f"h_cache manifest failures: {bad[:5]}")
    return checked, sha256(MANIFEST)


def main():
    checked, manifest_sha = verify_manifest()
    summary = {
        "status": "COMPLETED_EXACT_FULL_LEDGER",
        "scope": "Old dev80 mini only; exact full cached swap ledger; no new model forwards.",
        "h_cache_manifest_entries_verified": checked,
        "h_cache_manifest_sha256": manifest_sha,
        "models": {}, "sources": {},
    }
    output_rows = []
    for model, expected_k in (("SF", 18), ("WF", 19)):
        oracle_path = MODE / f"oracle_{model}.csv"
        records_path = HROOT / "formal" / f"records_{model}.csv"
        oracle = read_csv(oracle_path)
        records = read_csv(records_path)
        summary["sources"][str(oracle_path)] = sha256(oracle_path)
        summary["sources"][str(records_path)] = sha256(records_path)
        deletion = {}
        for row in records:
            if row["ftype"] == "delete":
                key = (row["scene_id"], int(row["obj_rank"]) - 1)
                if key in deletion:
                    raise AssertionError(f"duplicate deletion {model} {key}")
                deletion[key] = float(row["J_top1"])

        active_rows = []
        noops = []
        max_oracle_gain_diff = 0.0
        max_identity_residual = 0.0
        max_complete_j0_diff = 0.0
        for row in oracle:
            sid = row["sid"]
            if not row["o_rank0"]:
                noops.append(sid)
                continue
            n, k = int(row["N"]), int(row["K"])
            if k != expected_k or n <= k:
                raise AssertionError(f"invalid N/K {model} {sid}: {n}/{k}")
            complete_path = HCACHE / model / sid / "complete.json"
            gains_path = complete_path.with_name("gains.npz")
            complete = json.loads(complete_path.read_text(encoding="utf-8"))
            if complete["scene_id"] != sid or complete["model"] != model:
                raise AssertionError(f"identity mismatch {model} {sid}")
            if int(complete["N"]) != n or int(complete["K"]) != k:
                raise AssertionError(f"complete N/K mismatch {model} {sid}")
            with np.load(gains_path, allow_pickle=False) as z:
                gains = np.asarray(z["D"], dtype=np.float64)
            expected_actions = k * (n - k)
            if gains.shape != (expected_actions,) or int(complete["actions"]) != expected_actions:
                raise AssertionError(f"action coverage mismatch {model} {sid}")

            o = int(row["o_rank0"])
            i = int(row["in_rank0"])
            a = int(row["a_index"])
            expected_a = o * (n - k) + (i - k)
            if not (0 <= o < k and k <= i < n and a == expected_a):
                raise AssertionError(f"action identity mismatch {model} {sid}")
            j0 = float(row["J_S0_top1"])
            h = float(row["G"])
            jdel = deletion[(sid, o)]
            gdel = j0 - jdel
            oracle_f = h - gdel
            same_o_gains = gains[o * (n - k):(o + 1) * (n - k)]
            random_gain = float(same_o_gains.mean())
            random_f = random_gain - gdel
            excess_f = oracle_f - random_f
            max_oracle_gain_diff = max(max_oracle_gain_diff, abs(gains[a] - h))
            max_identity_residual = max(max_identity_residual, abs(h - gdel - oracle_f))
            max_complete_j0_diff = max(max_complete_j0_diff, abs(float(complete["J0"]) - j0))
            rec = row["recording"]
            item = {
                "model": model, "sid": sid, "recording": rec, "N": n, "K": k,
                "o_rank0": o, "oracle_in_rank0": i, "oracle_action_index": a,
                "J0": j0, "H_oracle_swap": h, "G_delete_same_o": gdel,
                "F_oracle_insert_same_o": oracle_f,
                "G_swap_same_o_uniform_incoming": random_gain,
                "F_same_o_uniform_incoming": random_f,
                "F_oracle_excess_over_same_o_uniform": excess_f,
                "same_o_incoming_count": n - k,
            }
            active_rows.append(item)
            output_rows.append(item)

        recs = [r["recording"] for r in active_rows]
        metrics = [
            "H_oracle_swap", "G_delete_same_o", "F_oracle_insert_same_o",
            "G_swap_same_o_uniform_incoming", "F_same_o_uniform_incoming",
            "F_oracle_excess_over_same_o_uniform",
        ]
        window = {m: float(np.mean([r[m] for r in active_rows])) for m in metrics}
        recording = {m: recording_equal([r[m] for r in active_rows], recs)[0] for m in metrics}
        summary["models"][model] = {
            "all_windows": len(oracle), "active_windows": len(active_rows),
            "noop_windows": len(noops), "recordings_active": recording_equal([1] * len(active_rows), recs)[1],
            "noop_sids": noops,
            "max_abs_cached_oracle_gain_minus_reported_H_m": max_oracle_gain_diff,
            "max_abs_complete_J0_minus_oracle_J0_m": max_complete_j0_diff,
            "max_abs_H_minus_Gdel_minus_F_m": max_identity_residual,
            "window_equal": window,
            "recording_equal": recording,
            "recording_equal_ratios": {
                "F_oracle_over_H": recording["F_oracle_insert_same_o"] / recording["H_oracle_swap"],
                "F_excess_over_H": recording["F_oracle_excess_over_same_o_uniform"] / recording["H_oracle_swap"],
            },
            "window_distributions": {m: describe([r[m] for r in active_rows]) for m in metrics},
            "guard": "Oracle/hindsight old dev80 result. Uniform incoming is exact only within the cached legal incoming actions for the oracle-selected outgoing slot.",
        }

    csv_path = OUT / "EXACT_SAME_OUTGOING_UNIFORM_PER_WINDOW.csv"
    with csv_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(output_rows[0]))
        writer.writeheader(); writer.writerows(output_rows)
    summary["outputs"] = {str(csv_path): sha256(csv_path)}
    json_path = OUT / "EXACT_SAME_OUTGOING_UNIFORM_SUMMARY.json"
    json_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
