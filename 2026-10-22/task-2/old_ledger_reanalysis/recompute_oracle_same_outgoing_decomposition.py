import csv
import hashlib
import json
from collections import defaultdict
from pathlib import Path

import numpy as np


HROOT = Path(r"D:\Codex\2026-10-14\zhe-g\outputs\h_run_v1")
MODE = Path(r"C:\Users\12254\Documents\Codex\outputs\mode_check_v1\tables")
OUTDIR = Path(__file__).resolve().parent
EPS = 1e-12


def sha256(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def rows(path):
    with Path(path).open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def recording_equal(values, recordings):
    by_recording = defaultdict(list)
    for value, recording in zip(values, recordings):
        by_recording[recording].append(float(value))
    means = np.asarray([np.mean(v) for _, v in sorted(by_recording.items())], dtype=np.float64)
    return float(means.mean()), len(means)


def describe(values):
    a = np.asarray(values, dtype=np.float64)
    q = np.quantile(a, [0, .05, .25, .5, .75, .95, 1])
    return {
        "n": int(a.size),
        "mean": float(a.mean()),
        "std_population": float(a.std()),
        "min_p00": float(q[0]),
        "p05": float(q[1]),
        "p25": float(q[2]),
        "median_p50": float(q[3]),
        "p75": float(q[4]),
        "p95": float(q[5]),
        "max_p100": float(q[6]),
        "negative_count": int((a < 0).sum()),
        "zero_count": int((a == 0).sum()),
        "positive_count": int((a > 0).sum()),
    }


def main():
    summary = {
        "status": "COMPLETED_ORACLE_SAME_OUTGOING_ONLY",
        "scope": "Old dev80 mini; no new model forward; exact join of mode_check oracle action with h_run delete(o*) loss.",
        "uniform_incoming_status": "NOT_COMPUTED_MISSING_LOCAL_FULL_GAINS_NPZ",
        "models": {},
        "sources": {},
    }
    out_rows = []
    for model, k in (("SF", 18), ("WF", 19)):
        oracle_path = MODE / f"oracle_{model}.csv"
        records_path = HROOT / "formal" / f"records_{model}.csv"
        oracle = rows(oracle_path)
        rec = rows(records_path)
        summary["sources"][str(oracle_path)] = sha256(oracle_path)
        summary["sources"][str(records_path)] = sha256(records_path)

        base = {}
        delete = {}
        delete_counts = defaultdict(int)
        for r in rec:
            sid = r["scene_id"]
            if r["ftype"] == "base":
                if sid in base:
                    raise AssertionError(f"duplicate base {model} {sid}")
                base[sid] = float(r["J_top1"])
            elif r["ftype"] == "delete":
                rank1 = int(r["obj_rank"])
                key = (sid, rank1)
                if key in delete:
                    raise AssertionError(f"duplicate delete {model} {key}")
                delete[key] = float(r["J_top1"])
                delete_counts[sid] += 1

        if len(base) != len(oracle) or set(base) != {r["sid"] for r in oracle}:
            raise AssertionError(f"population mismatch {model}")
        if set(delete_counts.values()) != {k}:
            raise AssertionError(f"incomplete delete ledger {model}: {set(delete_counts.values())}")

        H, Gdel, F, recs = [], [], [], []
        all_H, all_recs = [], []
        noop_sids = []
        max_base_diff = 0.0
        max_identity_residual = 0.0
        for o in oracle:
            sid = o["sid"]
            recording = o["recording"]
            j0_oracle = float(o["J_S0_top1"])
            j_swap = float(o["J_a_top1"])
            all_H.append(j0_oracle - j_swap); all_recs.append(recording)
            if o["o_rank0"] == "":
                if abs(j0_oracle - j_swap) > EPS or abs(float(o["G"])) > EPS:
                    raise AssertionError(f"nonzero noop {model} {sid}")
                noop_sids.append(sid)
                continue
            rank0 = int(o["o_rank0"])
            j0_h = base[sid]
            j_del = delete[(sid, rank0 + 1)]
            h = j0_oracle - j_swap
            gdel = j0_oracle - j_del
            f = j_del - j_swap
            max_base_diff = max(max_base_diff, abs(j0_oracle - j0_h))
            max_identity_residual = max(max_identity_residual, abs(h - (gdel + f)))
            H.append(h); Gdel.append(gdel); F.append(f); recs.append(recording)
            out_rows.append({
                "model": model, "sid": sid, "recording": recording,
                "o_rank0": rank0, "i_rank0": int(o["in_rank0"]),
                "J0": j0_oracle, "Jswap_oracle": j_swap, "Jdelete_same_o": j_del,
                "H_swap": h, "G_delete_same_o": gdel, "F_insert_same_o": f,
                "identity_residual": h - gdel - f,
            })

        h_re, nrec = recording_equal(H, recs)
        gd_re, _ = recording_equal(Gdel, recs)
        f_re, _ = recording_equal(F, recs)
        all_h_re, all_nrec = recording_equal(all_H, all_recs)
        summary["models"][model] = {
            "all_windows": len(all_H), "active_oracle_windows": len(H), "noop_windows": len(noop_sids),
            "all_recordings": all_nrec, "active_recordings": nrec, "K": k,
            "noop_sids": noop_sids,
            "max_abs_J0_bridge_diff_m": max_base_diff,
            "max_abs_H_minus_Gdel_minus_F_m": max_identity_residual,
            "window_equal": {"H_swap_m": float(np.mean(H)), "G_delete_same_o_m": float(np.mean(Gdel)), "F_insert_same_o_m": float(np.mean(F)), "F_over_H_ratio_of_means": float(np.mean(F) / np.mean(H))},
            "recording_equal": {"H_swap_m": h_re, "G_delete_same_o_m": gd_re, "F_insert_same_o_m": f_re, "F_over_H_ratio_of_means": f_re / h_re},
            "all_window_population_H_only": {"window_equal_H_swap_m": float(np.mean(all_H)), "recording_equal_H_swap_m": all_h_re},
            "window_distributions": {"H_swap_m": describe(H), "G_delete_same_o_m": describe(Gdel), "F_insert_same_o_m": describe(F)},
            "interpretation_guard": "Oracle/hindsight decomposition only. It does not measure a deployable policy and does not include the same-o uniform-incoming comparator.",
        }

    csv_path = OUTDIR / "ORACLE_SAME_OUTGOING_DECOMPOSITION_PER_WINDOW.csv"
    with csv_path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out_rows[0]))
        w.writeheader(); w.writerows(out_rows)
    summary["outputs"] = {str(csv_path): sha256(csv_path)}
    json_path = OUTDIR / "ORACLE_SAME_OUTGOING_DECOMPOSITION_SUMMARY.json"
    json_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
