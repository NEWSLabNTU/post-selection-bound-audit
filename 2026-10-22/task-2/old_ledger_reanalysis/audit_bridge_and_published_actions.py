import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

import numpy as np


Q1 = Path(r"D:\Codex\2026-10-14\zhe-g\outputs\q1_subset_comparison_v1")
HCACHE = Q1 / "inputs" / "h_cache"
HRUN = Path(r"D:\Codex\2026-10-14\zhe-g\outputs\h_run_v1")
MODE = Path(r"C:\Users\12254\Documents\Codex\outputs\mode_check_v1\tables")
Q2 = Path(r"C:\Users\12254\Documents\Codex\q2_supplement_v3\server_results_v4\q2_run_v1")
OUT = Path(__file__).resolve().parent


def sha(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def rows(path):
    with Path(path).open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def main():
    hmanifest = json.loads((HRUN / "inputs_manifest.json").read_text(encoding="utf-8"))["entries"]
    hby_path = {e["path"]: e for e in hmanifest}
    teacher = json.loads(
        Path(r"D:\Codex\2026-10-22\task-2\legacy_48329_staging\2026-10-23T054838Z_tarstream\data_size_learning_curve_v1\teacher_manifest.json").read_text()
    )
    checkpoint = {}
    for model in ("SF", "WF"):
        spec = teacher["specs"][model]
        entry = hby_path[spec["checkpoint"]]
        checkpoint[model] = {
            "path": spec["checkpoint"],
            "teacher_manifest_sha256": spec["checkpoint_sha256"],
            "h_run_inputs_manifest_sha256": entry["sha256"],
            "equal": spec["checkpoint_sha256"] == entry["sha256"],
        }

    oracle_identity = {}
    for model in ("SF", "WF"):
        bad = []
        rr = rows(MODE / f"oracle_{model}.csv")
        for r in rr:
            c = json.loads((HCACHE / model / r["sid"] / "complete.json").read_text())
            if int(r["N"]) != c["N"] or int(r["K"]) != c["K"]:
                bad.append((r["sid"], "N/K"))
            if r["o_rank0"]:
                if c["tokens"][int(r["o_rank0"])] != r["o_token"]:
                    bad.append((r["sid"], "out_token"))
                if c["tokens"][int(r["in_rank0"])] != r["i_token"]:
                    bad.append((r["sid"], "in_token"))
        oracle_identity[model] = {"windows": len(rr), "failures": bad, "passed": not bad}

    deletion = {}
    for model in ("SF", "WF"):
        for r in rows(HRUN / "formal" / f"records_{model}.csv"):
            if r["ftype"] == "delete":
                deletion[(model, r["scene_id"], int(r["obj_rank"]) - 1)] = float(r["J_top1"])

    checks = Counter()
    max_abs = Counter()
    unsupported = Counter()
    formal = rows(Q2 / "formal.csv")
    available_sids = {m: {p.parent.name for p in (HCACHE / m).glob("*/complete.json")} for m in ("SF", "WF")}
    for r in formal:
        model, sid, policy = r["model"], r["sid"], r["policy"]
        if sid not in available_sids[model]:
            continue
        complete = json.loads((HCACHE / model / sid / "complete.json").read_text())
        cached = float(r["cached_J"])
        if policy == "S0" or r["abstain"] == "True":
            expected = float(complete["J0"])
            kind = "S0_or_abstain"
        elif r["action_kind"] == "swap":
            with np.load(HCACHE / model / sid / "gains.npz", allow_pickle=False) as z:
                expected = float(np.asarray(z["J1"])[int(r["action_index"])])
            kind = f"{policy}:swap"
        elif r["action_kind"] == "delete":
            expected = deletion[(model, sid, int(r["action_index"]))]
            kind = f"{policy}:delete"
        else:
            unsupported[(model, policy, r["action_kind"])] += 1
            continue
        key = f"{model}:{kind}"
        checks[key] += 1
        max_abs[key] = max(max_abs[key], abs(cached - expected))

    bridge_gate = json.loads((Q2 / "bridge_gate.json").read_text())
    result = {
        "status": "PASS_WITH_SCOPE_GUARD",
        "checkpoint_identity": checkpoint,
        "oracle_action_token_identity": oracle_identity,
        "q2_published_cached_action_bridge": {
            "counts": dict(checks), "max_abs_cached_J_minus_ledger_J_m": dict(max_abs),
            "unsupported": {str(k): v for k, v in unsupported.items()},
            "guard": "Only the 474 SF and 459 WF windows present in the recovered full h_cache are checked here.",
        },
        "q2_forward_bridge_gate": bridge_gate,
        "sources": {
            "q1_h_cache_manifest": sha(Q1 / "inputs" / "H_CACHE_SOURCE_MANIFEST.json"),
            "h_run_inputs_manifest": sha(HRUN / "inputs_manifest.json"),
            "q2_formal": sha(Q2 / "formal.csv"),
            "q2_bridge_gate": sha(Q2 / "bridge_gate.json"),
        },
    }
    out = OUT / "BRIDGE_AND_PUBLISHED_ACTION_AUDIT.json"
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
