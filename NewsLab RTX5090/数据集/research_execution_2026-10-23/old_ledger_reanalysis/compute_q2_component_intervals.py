import csv
import hashlib
import json
from collections import defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
Q2ROOT = Path(r"C:\Users\12254\Documents\Codex\q2_supplement_v3")
FORMAL = Q2ROOT / "server_results_v4" / "q2_run_v1" / "formal.csv"
TABLES = Q2ROOT / "frozen_tables"
PER_WINDOW = ROOT / "Q2_PSWAP_SAME_OUTGOING_PER_WINDOW.csv"


def sha(p):
    h = hashlib.sha256()
    with Path(p).open("rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()


def rows(p):
    with Path(p).open("r", encoding="utf-8-sig", newline="") as f: return list(csv.DictReader(f))


def group_values(values, group, order):
    by = defaultdict(list)
    for sid, value in values.items(): by[group[sid]].append(float(value))
    if set(by) != set(order): raise ValueError((set(by) - set(order), set(order) - set(by)))
    return np.asarray([np.mean(by[g]) for g in order], np.float64)


def ci(x, indices):
    draws = np.asarray([x[ix].mean() for ix in indices], np.float64)
    return [float(v) for v in np.quantile(draws, [.025, .975], method="linear")]


def main():
    pw = rows(PER_WINDOW); formal = rows(FORMAL)
    base = {(r["model"], r["sid"]): float(r["cached_J"]) for r in formal if r["policy"] == "S0"}
    result = {"status": "DESCRIPTIVE_OLD_DEV80", "method": "Original frozen recording bootstrap groups and indices; B=10000; SeedSequence entropy=20261015 and stored model/scope spawn keys; 2.5/97.5 linear quantiles; paired contrasts use the same index row.", "models": {}, "sources": {"per_window_sha256": sha(PER_WINDOW), "formal_sha256": sha(FORMAL), "prepare_frozen_tables_sha256": sha(Q2ROOT / "prepare_frozen_tables.py")}}
    for model in ("SF", "WF"):
        z = np.load(TABLES / f"bootstrap_{model}_main.npz", allow_pickle=False)
        groups = z["groups"].astype(str).tolist(); indices = z["indices"]
        result["sources"][f"bootstrap_{model}_main_sha256"] = sha(TABLES / f"bootstrap_{model}_main.npz")
        mr = [r for r in pw if r["model"] == model]
        group = {r["sid"]: r["group"] for r in mr}
        vals = {k: {r["sid"]: float(r[k]) for r in mr} for k in ("U", "Gdel", "Granddel", "F", "Funiform", "Fexcess", "active")}
        pdel_seed = defaultdict(lambda: defaultdict(dict))
        for r in formal:
            if r["model"] == model and r["policy"] == "P_del":
                pdel_seed[int(r["seed"])][r["sid"]] = base[(model, r["sid"])] - float(r["cached_J"])
        vals["Pdel"] = {sid: float(np.mean([pdel_seed[s][sid] for s in sorted(pdel_seed)])) for sid in group}
        arrays = {k: group_values(v, group, groups) for k, v in vals.items()}
        arrays["Gdel_minus_Granddel"] = arrays["Gdel"] - arrays["Granddel"]
        arrays["Gdel_minus_U_matched_delete_only_minus_Pswap"] = arrays["Gdel"] - arrays["U"]
        arrays["Gdel_minus_Pdel"] = arrays["Gdel"] - arrays["Pdel"]
        summary = {k: {"estimate": float(x.mean()), "ci95": ci(x, indices)} for k, x in arrays.items()}
        original = json.loads((Q2ROOT / "server_results_v4" / "q2_run_v1" / "analysis.json").read_text())
        old_ci = next(x["top1"]["P_swap_positive_interval"] for x in original["models"] if x["model"] == model)
        summary["U"]["original_q2_P_swap_ci95"] = old_ci
        summary["U"]["max_abs_endpoint_difference_vs_original"] = float(np.max(np.abs(np.asarray(summary["U"]["ci95"]) - np.asarray(old_ci))))
        result["models"][model] = {"recordings": len(groups), "bootstrap_draws": int(indices.shape[0]), "quantities": summary}
    out = ROOT / "Q2_PSWAP_COMPONENT_INTERVALS.json"
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__": main()
