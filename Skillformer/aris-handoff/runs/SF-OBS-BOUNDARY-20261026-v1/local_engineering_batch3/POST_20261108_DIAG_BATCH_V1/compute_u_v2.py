# -*- coding: utf-8 -*-
"""Apply the registered U rule to the two A4 calibration runs named by the diagnostic batch's readback (v2).

v2 (Codex review 2026-11-09, gpt-6.1-sol, BLOCK item 1 and non-blocking notes):
- A finite zero V0 ADE is legal (stabilization_artifacts_v6 `_finite_nonneg`), so the curve is accepted with zeros.
  A candidate whose ratio has a zero denominator (ADE(0.75 t_k) = 0 for a run) is reported as
  `UNDEFINED_ZERO_DENOMINATOR`: it neither qualifies nor fails, and the reading is left to the user. Every other
  candidate is still computed. If an undefined candidate lies below the smallest qualifying one (or none qualifies),
  the status is `PENDING_RULING_ON_UNDEFINED_RATIO`, because "smallest qualifying" cannot be settled without it.
- The input must be the registered readback: SUMMARY.json entry `a4_diagb_readback_1109` with plan SHA-256
  `be477b2a...` (BINDINGS_V1/READBACK_FINAL.json), status READBACK_PASS and verified.outcome COMPLETE. (The runner
  can wrap other outcomes as READBACK_PASS; only an accepted COMPLETE is used.)
- Scope: complete H success of both A4 runs is this batch's precondition for being selected as A4 (accept v14,
  section 3.4); it is not a general U rule, and later failures of other runs stay disclosed elsewhere.
Unchanged from v1: the runs are the selection's seed-1001 raw_waypoint and output_only_frozen_D runs (pre-registered
reuse); each must be COMPLETE with gate pass and no evidence failure; its returned prefix_curve.json must match the
readback's SHA pin, have the calibration-prefix schema and identity (head, seed 1001, 19,200 updates, interval 960),
the complete 960-step grid, and equal the readback row's validations. The rule (strict < 0.01, 0.75 t_k, both runs,
no interpolation, negative improvement disclosed, U undetermined when nothing qualifies, stage-2 budget left to the
user, final_U null) is applied verbatim; `U_RULE_VERBATIM` equals the registration (checked locally, 2026-11-09).
usage: python -I -B compute_u_v2.py <readback attempt dir> <output json (new file)>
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
READBACK_ENTRY = "a4_diagb_readback_1109"
READBACK_PLAN_SHA256 = "be477b2a7a3e45da4703443bb792e0371aa244f8ae809950b9a5843da8dcfbb9"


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


def finite_nonneg(value):
    return type(value) in (int, float) and math.isfinite(value) and value >= 0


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
    require(all(finite_nonneg(item.get("V0_ADE")) for item in validations),
            "V0 ADE not finite and non-negative: " + run_id)
    require(validations == row.get("validations"), "prefix curve differs from the readback row: " + run_id)
    return {"run_id": run_id, "head": head, "prefix_curve_sha256": sha(raw),
            "ade": {item["update"]: item["V0_ADE"] for item in validations}}


def evaluate(runs):
    table = []
    for t in CANDIDATES:
        start = t * 3 // 4
        entry = {"t_k": t, "from_update": start, "runs": {}}
        for run in runs:
            before, after = run["ade"][start], run["ade"][t]
            if before == 0:
                entry["runs"][run["run_id"]] = {"ADE_from": before, "ADE_t_k": after, "relative_improvement": None,
                                                "status": "UNDEFINED_ZERO_DENOMINATOR"}
                continue
            improvement = (before - after) / before
            entry["runs"][run["run_id"]] = {"ADE_from": before, "ADE_t_k": after, "relative_improvement": improvement,
                                            "status": "BELOW_THRESHOLD" if improvement < THRESHOLD else "NOT_BELOW",
                                            "negative_improvement_disclose": improvement < 0}
        statuses = {item["status"] for item in entry["runs"].values()}
        if "NOT_BELOW" in statuses:
            entry["candidate"] = "DOES_NOT_QUALIFY"  # one run fails the rule whatever the undefined one means
        elif "UNDEFINED_ZERO_DENOMINATOR" in statuses:
            entry["candidate"] = "UNDEFINED_PENDING_RULING"
        else:
            entry["candidate"] = "QUALIFIES"
        table.append(entry)
    return table


def main(attempt_dir, output):
    attempt, out = Path(attempt_dir), Path(output)
    require(not out.exists(), "output exists; choose a new file")
    summary_raw = (attempt / "SUMMARY.json").read_bytes()
    summary = json.loads(summary_raw)
    verified = summary.get("verified") or {}
    require(summary.get("entry") == READBACK_ENTRY and summary.get("plan_sha256") == READBACK_PLAN_SHA256,
            "not the registered diagnostic-batch readback (entry or plan SHA differs)")
    require(summary.get("status") == "READBACK_PASS", "readback status is not READBACK_PASS")
    require(verified.get("outcome") == "COMPLETE", "readback outcome is not an accepted COMPLETE")
    selection = verified.get("selection") or {}
    chosen, a4 = selection.get("selected"), selection.get("a4_calibration_runs")
    require(chosen in ("L", "Q") and isinstance(a4, dict) and set(a4) == set(HEADS),
            "no candidate selected, so there are no A4 calibration runs (U not computable from this batch)")
    rows = verified.get("runs") or {}
    runs = [load_curve(attempt, a4[head], rows.get(a4[head]) or {}, head) for head in HEADS]
    table = evaluate(runs)
    qualifying = [e["t_k"] for e in table if e["candidate"] == "QUALIFIES"]
    undefined = [e["t_k"] for e in table if e["candidate"] == "UNDEFINED_PENDING_RULING"]
    smallest = qualifying[0] if qualifying else None
    if undefined and (smallest is None or min(undefined) < smallest):
        status = "PENDING_RULING_ON_UNDEFINED_RATIO"
    else:
        status = "COMPUTED_PENDING_STAGE2_BUDGET" if qualifying else "U_UNDETERMINED"
    result = {
        "schema": "skillformer_u_rule_application_v2", "status": status, "rule_verbatim": U_RULE_VERBATIM,
        "source": {"readback_attempt": str(attempt), "entry": summary.get("entry"),
                   "plan_sha256": summary.get("plan_sha256"), "summary_sha256": sha(summary_raw)},
        "selected_candidate": chosen,
        "a4_calibration_runs": {run["head"]: {"run_id": run["run_id"], "prefix_curve_sha256": run["prefix_curve_sha256"]}
                                for run in runs},
        "candidates": table, "qualifying_t_k": qualifying, "undefined_t_k_pending_ruling": undefined,
        "smallest_qualifying_t_k_without_budget": smallest,
        "negative_improvements_to_disclose": [{"t_k": e["t_k"], "run_id": r} for e in table
                                              for r, v in e["runs"].items() if v.get("negative_improvement_disclose")],
        "final_U": None,
        "final_U_requires": "the user's stage-2 budget decision; U is the smallest qualifying t_k within it",
        "scope_note": "full-H completion of both A4 runs is this batch's selection precondition, not a general U rule; "
                      "later failures of other runs are disclosed elsewhere",
    }
    with open(out, "xb") as stream:
        stream.write(canonical(result))
    print(json.dumps({k: result[k] for k in ("status", "selected_candidate", "qualifying_t_k",
                                             "undefined_t_k_pending_ruling", "smallest_qualifying_t_k_without_budget")}))
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    raise SystemExit(main(*sys.argv[1:]))
