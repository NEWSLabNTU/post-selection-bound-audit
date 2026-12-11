# -*- coding: utf-8 -*-
"""Apply the registered U rule to the two A4 calibration runs named by the diagnostic batch's readback (v1).

Local, read-only on its inputs; writes one new result file. It never changes the contract, the preregistration
or any policy entry, and it decides nothing the rule leaves to the user.

Inputs: the readback attempt directory (`.../A4_ACTIONS/<readback entry>/ATTEMPT<n>/`) holding SUMMARY.json and
RETURNED/<run_id>/prefix_curve.json, written by runner v23 after READBACK_PASS.

Which runs: the readback's mechanical selection (amendment 2026-11-08, section 3.4; user decision "事先登记复用
（推荐）"): the seed-1001 raw_waypoint and output_only_frozen_D runs of the selected candidate are the A4
calibration runs. With no selection there are no A4 runs and nothing is computed here.

The rule, verbatim from preregistration.json
(unresolved/training_updates_optimizer_scheduler_precision/decision/updates_U), is in `U_RULE_VERBATIM`.
Mechanics:
- candidates t_k = 960 k for k in {4, 8, 12, 16, 20} (3,840 ... 19,200);
- t_k qualifies only if both runs have a certified complete V0 prefix through t_k and, for each run,
  (ADE(0.75 t_k) - ADE(t_k)) / ADE(0.75 t_k) < 0.01 (strict; exact stored floats, no rounding);
- a negative improvement satisfies the rule but is flagged for disclosure (not evidence of convergence);
- no interpolation or extrapolation: both points must be stored V0 evaluations of the certified curve.
"U is the smallest qualifying t_k within the stage-2 budget": the stage-2 budget is the user's decision and is not
recorded yet, so this tool reports the qualifying set and the smallest qualifying t_k without a budget bound, and
marks the final U as pending that decision. If no t_k qualifies, U is undetermined.

Checks before computing (fail closed, nothing written on failure):
- SUMMARY.json: status READBACK_PASS, verified.outcome COMPLETE, a selection naming L or Q with both A4 runs;
- each A4 run: class COMPLETE, gate pass true, no evidence_failure;
- its returned prefix_curve.json: SHA-256 equal to the readback's evidence pin, schema
  skillformer_calibration_prefix_v1 / CALIBRATION_PREFIX_ONLY, identity head and seed 1001 matching the run,
  updates 19,200, interval 960, validations exactly 960, 1,920, ..., 19,200 with finite positive ADE, and equal
  to the readback row's validations.
usage: python -I -B compute_u_v1.py <readback attempt dir> <output json (new file)>
"""
from __future__ import annotations

import hashlib
import json
import math
import sys
from pathlib import Path

U_RULE_VERBATIM = (
    "identical for all arms; H = 19,200 calibration updates with V0 every 960; candidates t_k = 960k for k in "
    "{4, 8, 12, 16, 20}; t_k qualifies only if both A4 calibration runs have a certified complete V0 prefix through "
    "t_k and each improves V0 ADE by less than 1% from update 0.75 t_k to t_k, i.e. (ADE(0.75 t_k) - ADE(t_k)) / "
    "ADE(0.75 t_k) < 0.01; U is the smallest qualifying t_k within the stage-2 budget; no interpolation, "
    "extrapolation, or failure step as U; a negative improvement satisfies the rule but is disclosed and is not "
    "evidence of convergence; any later failure is disclosed; if no t_k qualifies, U is undetermined")
H, INTERVAL, THRESHOLD = 19200, 960, 0.01
CANDIDATES = tuple(INTERVAL * k for k in (4, 8, 12, 16, 20))
HEADS = ("raw_waypoint", "output_only_frozen_D")
CURVE_PIN = "training/prefix/prefix_curve.json"


class URuleError(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise URuleError(message)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False)
            + "\n").encode("utf-8")


def load_curve(attempt, run_id, row, head):
    require(row.get("class") == "COMPLETE", "A4 run is not COMPLETE: " + run_id)
    require("evidence_failure" not in row, "A4 run has an evidence failure: " + run_id)
    require((row.get("gate") or {}).get("pass") is True, "A4 run did not pass the section 3.4 gates: " + run_id)
    raw = (attempt / "RETURNED" / run_id / "prefix_curve.json").read_bytes()
    require(sha(raw) == (row.get("evidence_sha256") or {}).get(CURVE_PIN),
            "returned prefix curve differs from the readback pin: " + run_id)
    curve = json.loads(raw)
    identity = curve.get("identity") or {}
    require(curve.get("schema") == "skillformer_calibration_prefix_v1"
            and curve.get("status") == "CALIBRATION_PREFIX_ONLY", "prefix curve schema differs: " + run_id)
    require(identity.get("head") == head and identity.get("seed") == 1001 and identity.get("updates") == H
            and identity.get("interval") == INTERVAL, "prefix curve identity differs: " + run_id)
    validations = curve.get("validations")
    require(isinstance(validations, list)
            and [item.get("update") for item in validations] == list(range(INTERVAL, H + 1, INTERVAL)),
            "prefix curve is not a complete 960-step V0 grid through 19,200: " + run_id)
    ade = {}
    for item in validations:
        value = item.get("V0_ADE")
        require(type(value) in (int, float) and not isinstance(value, bool) and math.isfinite(value) and value > 0,
                "V0 ADE not finite and positive: %s @%s" % (run_id, item.get("update")))
        ade[item["update"]] = value
    require(validations == row.get("validations"), "prefix curve differs from the readback row: " + run_id)
    return {"run_id": run_id, "head": head, "prefix_curve_sha256": sha(raw), "ade": ade}


def evaluate(runs):
    table, qualifying = [], []
    for t in CANDIDATES:
        start = t * 3 // 4
        entry = {"t_k": t, "from_update": start, "runs": {}}
        for run in runs:
            before, after = run["ade"][start], run["ade"][t]
            improvement = (before - after) / before
            entry["runs"][run["run_id"]] = {"ADE_from": before, "ADE_t_k": after, "relative_improvement": improvement,
                                            "below_threshold": improvement < THRESHOLD,
                                            "negative_improvement_disclose": improvement < 0}
        entry["qualifies"] = all(item["below_threshold"] for item in entry["runs"].values())
        table.append(entry)
        if entry["qualifies"]:
            qualifying.append(t)
    return table, qualifying


def main(attempt_dir, output):
    attempt, out = Path(attempt_dir), Path(output)
    require(not out.exists(), "output exists; choose a new file")
    summary_raw = (attempt / "SUMMARY.json").read_bytes()
    summary = json.loads(summary_raw)
    verified = summary.get("verified") or {}
    require(summary.get("status") == "READBACK_PASS", "readback status is not READBACK_PASS")
    require(verified.get("outcome") == "COMPLETE", "readback outcome is not COMPLETE")
    selection = verified.get("selection") or {}
    chosen, a4 = selection.get("selected"), selection.get("a4_calibration_runs")
    require(chosen in ("L", "Q") and isinstance(a4, dict) and set(a4) == set(HEADS),
            "no candidate selected, so there are no A4 calibration runs (U not computable from this batch)")
    rows = verified.get("runs") or {}
    runs = [load_curve(attempt, a4[head], rows.get(a4[head]) or {}, head) for head in HEADS]
    table, qualifying = evaluate(runs)
    result = {
        "schema": "skillformer_u_rule_application_v1",
        "status": "COMPUTED_PENDING_STAGE2_BUDGET" if qualifying else "U_UNDETERMINED",
        "rule_verbatim": U_RULE_VERBATIM,
        "source": {"readback_attempt": str(attempt), "summary_sha256": sha(summary_raw), "entry": summary.get("entry")},
        "selected_candidate": chosen,
        "a4_calibration_runs": {run["head"]: {"run_id": run["run_id"], "prefix_curve_sha256": run["prefix_curve_sha256"]}
                                for run in runs},
        "candidates": table,
        "qualifying_t_k": qualifying,
        "smallest_qualifying_t_k_without_budget": qualifying[0] if qualifying else None,
        "negative_improvements_to_disclose": [{"t_k": e["t_k"], "run_id": r} for e in table
                                              for r, v in e["runs"].items() if v["negative_improvement_disclose"]],
        "final_U": None,
        "final_U_requires": "the user's stage-2 budget decision; U is the smallest qualifying t_k within it",
        "note": "diagnostic-batch runs reused as A4 calibration runs by the pre-registered decision; this file "
                "changes no registration",
    }
    with open(out, "xb") as stream:
        stream.write(canonical(result))
    print(json.dumps({k: result[k] for k in ("status", "selected_candidate", "qualifying_t_k",
                                             "smallest_qualifying_t_k_without_budget")}))
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    raise SystemExit(main(*sys.argv[1:]))
