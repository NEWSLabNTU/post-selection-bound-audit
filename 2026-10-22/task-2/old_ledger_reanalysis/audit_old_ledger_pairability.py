import csv
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path


Q2 = Path(r"C:\Users\12254\Documents\Codex\q2_supplement_v3\server_results_v4\q2_run_v1")
MODE = Path(r"C:\Users\12254\Documents\Codex\outputs\mode_check_v1\tables")
OUT = Path(__file__).with_name("OLD_LEDGER_PAIRABILITY_AUDIT.json")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def read_csv(path: Path):
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def main():
    actions_path = Q2 / "actions.json"
    formal_path = Q2 / "formal.csv"
    actions = json.loads(actions_path.read_text(encoding="utf-8"))
    formal = read_csv(formal_path)
    formal_key = {
        (r["model"], r["sid"], r["policy"], r["seed"]): r
        for r in formal
        if r["policy"] in {"P_swap", "P_del"}
    }

    result = {
        "status": "BLOCKED_MISSING_PAIRED_ACTION_LEDGER",
        "purpose": "Audit whether locally retained old ledgers can identify G_del(o*) and F for oracle swap actions without new forwards.",
        "sources": {
            str(actions_path): sha256(actions_path),
            str(formal_path): sha256(formal_path),
        },
        "models": {},
        "limitations": [
            "mode_check oracle tables identify each oracle swap (o*, i*) and H_swap but contain no delete loss for o*.",
            "Q2 formal/bridge ledgers contain only the three seed-selected P_swap/P_del actions, not all swap/delete actions.",
            "random tables contain sampled action identities but not losses; mode_forward random outputs are a separate diagnostic and do not add delete(o*) outcomes.",
            "Therefore oracle F=G_swap(o*,i*)-G_del(o*) and fixed-o* uniform-incoming F cannot be reconstructed exactly from retained local files.",
        ],
    }

    by_model_actions = defaultdict(list)
    for a in actions:
        if a.get("policy") in {"P_swap", "P_del"}:
            by_model_actions[a["model"]].append(a)

    for model in ("SF", "WF"):
        oracle_path = MODE / f"oracle_{model}.csv"
        oracle = read_csv(oracle_path)
        result["sources"][str(oracle_path)] = sha256(oracle_path)
        omap = {r["sid"]: r for r in oracle}
        counts = Counter()
        complete_formal = 0
        for a in by_model_actions[model]:
            policy = a["policy"]
            counts[f"{policy}_rows"] += 1
            o = omap.get(a["sid"])
            if o is None:
                counts[f"{policy}_sid_not_in_oracle"] += 1
                continue
            counts[f"{policy}_sid_in_oracle"] += 1
            action = a.get("action") or {}
            if policy == "P_swap":
                if str(action.get("index")) == o["a_index"]:
                    counts["P_swap_exact_oracle_action_matches"] += 1
                if str(action.get("o")) == o["o_rank0"]:
                    counts["P_swap_oracle_outgoing_matches"] += 1
            else:
                if str(action.get("o")) == o["o_rank0"]:
                    counts["P_del_oracle_outgoing_matches"] += 1
            key = (model, a["sid"], policy, str(a["seed"]))
            if key in formal_key:
                complete_formal += 1
        result["models"][model] = {
            "oracle_windows": len(oracle),
            "oracle_unique_sids": len(omap),
            "q2_action_counts_and_incidental_matches": dict(counts),
            "q2_action_rows_with_formal_loss": complete_formal,
            "interpretation": "Matches are incidental overlap with learned policy choices, not a representative oracle-action ledger; they must not be used to estimate the requested oracle F distribution.",
        }

    OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
