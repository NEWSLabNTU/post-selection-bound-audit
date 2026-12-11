import csv
import hashlib
import json
from collections import defaultdict
from pathlib import Path

import numpy as np

HCACHE = Path(r"D:\Codex\2026-10-14\zhe-g\outputs\q1_subset_comparison_v1\inputs\h_cache")
HRUN = Path(r"D:\Codex\2026-10-14\zhe-g\outputs\h_run_v1")
Q2 = Path(r"C:\Users\12254\Documents\Codex\q2_supplement_v3\server_results_v4\q2_run_v1")
OUT = Path(__file__).resolve().parent


def sha(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def read_csv(path):
    with Path(path).open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def recording_equal(rows, field):
    by_rec = defaultdict(list)
    for row in rows:
        by_rec[row["group"]].append(row[field])
    return float(np.mean([np.mean(x) for x in by_rec.values()]))


def summarize(rows):
    keys = [k for k in ("U", "Gdel", "Granddel", "F", "Funiform", "Fexcess", "active") if k in rows[0]]
    result = {k: recording_equal(rows, k) for k in keys}
    result["recordings"] = len({r["group"] for r in rows})
    result["windows"] = len(rows)
    return result


def main():
    deletion = {}
    deletion_sources = {}
    for model in ("SF", "WF"):
        p = HRUN / "formal" / f"records_{model}.csv"
        deletion_sources[model] = sha(p)
        for row in read_csv(p):
            if row["ftype"] == "delete":
                deletion[(model, row["scene_id"], int(row["obj_rank"]) - 1)] = float(row["J_top1"])

    q2rows = read_csv(Q2 / "formal.csv")
    base = {(r["model"], r["sid"]): (float(r["cached_J"]), r["group"]) for r in q2rows if r["policy"] == "S0"}
    pswap = [r for r in q2rows if r["policy"] == "P_swap"]
    seeds = sorted({int(r["seed"]) for r in pswap})
    by_model_seed = defaultdict(list)
    coverage = defaultdict(lambda: defaultdict(int))

    for row in pswap:
        model, sid, seed = row["model"], row["sid"], int(row["seed"])
        j0, group = base[(model, sid)]
        complete = json.loads((HCACHE / model / sid / "complete.json").read_text(encoding="utf-8"))
        n, k = int(complete["N"]), int(complete["K"])
        m = n - k
        if row["abstain"] == "True":
            vals = dict(U=0.0, Gdel=0.0, Granddel=0.0, F=0.0, Funiform=0.0, Fexcess=0.0, active=0.0)
            coverage[(model, seed)]["noop"] += 1
        else:
            action = int(row["action_index"])
            outgoing = action // m
            if not (0 <= outgoing < k):
                raise ValueError((model, sid, seed, action, n, k))
            jdel = deletion[(model, sid, outgoing)]
            all_jdel = np.asarray([deletion[(model, sid, o)] for o in range(k)], dtype=np.float64)
            with np.load(HCACHE / model / sid / "gains.npz", allow_pickle=False) as z:
                j1 = np.asarray(z["J1"], dtype=np.float64)
            block = j1[outgoing * m : (outgoing + 1) * m]
            if block.size != m:
                raise ValueError((model, sid, "incomplete incoming block"))
            jswap = float(j1[action])
            u = j0 - jswap
            gdel = j0 - jdel
            f = jdel - jswap
            funiform = float(np.mean(jdel - block))
            vals = dict(U=u, Gdel=gdel, Granddel=float(np.mean(j0 - all_jdel)), F=f, Funiform=funiform, Fexcess=f - funiform, active=1.0)
            coverage[(model, seed)]["active"] += 1
            coverage[(model, seed)]["legal_incoming_evaluated"] += m
        by_model_seed[(model, seed)].append(dict(model=model, sid=sid, seed=seed, group=group, **vals))

    report = {"status": "PASS_OLD_DEV80_SCOPE", "seeds": seeds, "models": {}, "sources": {
        "q2_formal_csv_sha256": sha(Q2 / "formal.csv"),
        "q2_bridge_gate_json_sha256": sha(Q2 / "bridge_gate.json"),
        "h_cache_source_manifest_sha256": sha(HCACHE.parent / "H_CACHE_SOURCE_MANIFEST.json"),
        "delete_ledger_sha256": deletion_sources,
    }, "forward_scope": "No model forward was run. The 6531 bridge is the retained historical bridge_gate.json, re-read here as provenance only."}

    per_window_out = []
    for model in ("SF", "WF"):
        seed_summaries = {}
        windows = defaultdict(list)
        for seed in seeds:
            rows = by_model_seed[(model, seed)]
            expected = len(list((HCACHE / model).glob("*/complete.json")))
            if len(rows) != expected:
                raise ValueError((model, seed, len(rows), expected))
            seed_summaries[str(seed)] = {**summarize(rows), "coverage": dict(coverage[(model, seed)])}
            for r in rows:
                windows[r["sid"]].append(r)
        averaged = []
        for sid, rr in windows.items():
            if len(rr) != len(seeds):
                raise ValueError((model, sid, len(rr), len(seeds)))
            x = {"model": model, "sid": sid, "group": rr[0]["group"]}
            for key in ("U", "Gdel", "Granddel", "F", "Funiform", "Fexcess", "active"):
                x[key] = float(np.mean([r[key] for r in rr]))
            averaged.append(x)
            per_window_out.append(x)
        # Independent registered P_del OOF policy, kept under its own action gate.
        pdel_seed = {}
        for seed in seeds:
            pr = []
            for row in q2rows:
                if row["model"] != model or row["policy"] != "P_del" or int(row["seed"]) != seed:
                    continue
                j0, group = base[(model, row["sid"])]
                if row["abstain"] == "True":
                    pr.append({"group": group, "Pdel": 0.0, "active": 0.0})
                else:
                    pr.append({"group": group, "Pdel": j0 - deletion[(model, row["sid"], int(row["action_index"]))], "active": 1.0})
            if len(pr) != len(averaged): raise ValueError((model, seed, "P_del coverage", len(pr), len(averaged)))
            pdel_seed[str(seed)] = {"Pdel": recording_equal(pr, "Pdel"), "active": recording_equal(pr, "active"), "windows": len(pr), "recordings": len({r['group'] for r in pr})}
        pdel_window = defaultdict(list)
        for row in q2rows:
            if row["model"] == model and row["policy"] == "P_del":
                j0, group = base[(model, row["sid"])]
                val = 0.0 if row["abstain"] == "True" else j0 - deletion[(model, row["sid"], int(row["action_index"]))]
                pdel_window[row["sid"]].append((group, val, 0.0 if row["abstain"] == "True" else 1.0))
        pdel_avg = [{"group": v[0][0], "Pdel": float(np.mean([x[1] for x in v])), "active": float(np.mean([x[2] for x in v]))} for v in pdel_window.values()]
        main = summarize(averaged)
        main["Granddel"] = recording_equal(averaged, "Granddel")
        report["models"][model] = {"three_seed_window_mean_then_recording_equal": main, "by_seed_recording_equal": seed_summaries,
                                    "independent_P_del_three_seed_window_mean_then_recording_equal": {"Pdel": recording_equal(pdel_avg, "Pdel"), "active": recording_equal(pdel_avg, "active"), "windows": len(pdel_avg), "recordings": len({r['group'] for r in pdel_avg})},
                                    "independent_P_del_by_seed_recording_equal": pdel_seed}

    json_path = OUT / "Q2_PSWAP_SAME_OUTGOING_REANALYSIS.json"
    json_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    csv_path = OUT / "Q2_PSWAP_SAME_OUTGOING_PER_WINDOW.csv"
    with csv_path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["model", "sid", "group", "U", "Gdel", "Granddel", "F", "Funiform", "Fexcess", "active"])
        w.writeheader(); w.writerows(per_window_out)
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
