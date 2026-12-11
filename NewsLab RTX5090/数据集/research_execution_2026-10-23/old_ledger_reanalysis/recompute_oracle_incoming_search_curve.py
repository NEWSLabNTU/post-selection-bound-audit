import csv
import json
import math
from collections import defaultdict
from pathlib import Path

import numpy as np

HCACHE = Path(r"D:\Codex\2026-10-14\zhe-g\outputs\q1_subset_comparison_v1\inputs\h_cache")
HRUN = Path(r"D:\Codex\2026-10-14\zhe-g\outputs\h_run_v1\formal")
MODE = Path(r"C:\Users\12254\Documents\Codex\outputs\mode_check_v1\tables")
OUT = Path(__file__).resolve().parent
GRID = [1, 2, 4, 8, 16, 32, 64]


def rows(path):
    with Path(path).open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def expected_max(values, m):
    x = np.sort(np.asarray(values, dtype=np.float64))
    n = len(x); m = min(m, n)
    den = math.comb(n, m)
    return float(sum(float(x[j]) * (math.comb(j, m - 1) / den) for j in range(m - 1, n)))


def rec_equal(rr, key):
    by = defaultdict(list)
    for r in rr: by[r["group"]].append(r[key])
    return float(np.mean([np.mean(v) for v in by.values()]))


def main():
    deletion = {}
    for model in ("SF", "WF"):
        for r in rows(HRUN / f"records_{model}.csv"):
            if r["ftype"] == "delete": deletion[(model, r["scene_id"], int(r["obj_rank"]) - 1)] = float(r["J_top1"])
    out = {"status": "EXACT_OLD_DEV80_ORACLE_HINDSIGHT", "grid": GRID, "models": {},
           "interpretation_guard": "Expected best F among a uniformly sampled subset without replacement, with m capped at each window's available N-K. This is a search-size diagnostic, not a noise model or deployable policy."}
    for model in ("SF", "WF"):
        rr = []
        for r in rows(MODE / f"oracle_{model}.csv"):
            item = {"group": r["recording"]}
            if not r["o_rank0"]:
                item.update({f"m{m}": 0.0 for m in GRID}); item["all"] = 0.0; item["available"] = 0
            else:
                sid = r["sid"]; o = int(r["o_rank0"])
                c = json.loads((HCACHE / model / sid / "complete.json").read_text(encoding="utf-8"))
                M = int(c["N"]) - int(c["K"]); jdel = deletion[(model, sid, o)]
                with np.load(HCACHE / model / sid / "gains.npz", allow_pickle=False) as z:
                    block = np.asarray(z["J1"], dtype=np.float64)[o*M:(o+1)*M]
                fvals = jdel - block
                item.update({f"m{m}": expected_max(fvals, m) for m in GRID})
                item["all"] = float(np.max(fvals)); item["available"] = M
            rr.append(item)
        curve = {str(m): rec_equal(rr, f"m{m}") for m in GRID}
        curve["all"] = rec_equal(rr, "all")
        out["models"][model] = {"windows": len(rr), "recordings": len({r['group'] for r in rr}), "recording_equal_expected_best_F_m": curve,
                                "available_incoming_min_max": [min(r["available"] for r in rr if r["available"]), max(r["available"] for r in rr)]}
    p = OUT / "ORACLE_INCOMING_SEARCH_CURVE.json"
    p.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__": main()
