# -*- coding: utf-8 -*-
"""Scale scenarios for the formal grid from the diagnostic batch's accepted runtimes (stage-2 rule; v2).

Registered rule (formal_compute_job_time_storage_retry_limits.decision.stage_2_rule, verbatim):
"After calibration, report estimated full-grid wall-clock days from measured runtimes, with shared-use effects and
assumptions; obtain one user confirmation of the estimate/scale before the grid. No total GPU-hour cap. Every batch
and every server operation still requires separate explicit approval."
This tool only reports scenarios for that one user confirmation; it decides nothing and changes no registration.

v2 (Codex review 2026-11-09, gpt-6.1-sol, BLOCK item 2):
- Only accepted COMPLETE runs give per-run cost. Their end-to-end time is measured directly: the admission that
  trained, from its start to its finish in batch_state.json (load, post-load wait, setup, FLOPs, step-0 V0, 19,200
  updates with 20 scheduled V0 evaluations, finalization). FAILED runs are listed as failure samples only (their
  prefix evidence must be valid in the readback); they never enter a rate.
- U below 19,200: the measured end-to-end time E has a fixed part F = E - T (T = the result's training_seconds,
  which starts after step-0 V0) and the training part T, which holds the updates and the 20 evaluations (21 V0
  evaluations per run at any U). The split of T between updates and evaluations is not measured, so each U gets a
  range: lower = F + T * U/19,200 (as if evaluations scaled too) and upper = F + T (no saving at all).
- Shared use: from batch_state, the batch wall span (scheduler start to last finish), the union of our admission
  intervals (busy time) and the sum of admission durations give the waiting share (time with none of ours running)
  and the observed concurrency. Training concurrency and admission waiting are reported separately.
- codec-2 training is a separate serial action (the executor allows one occupancy at a time): its hours are added
  as given, never divided by concurrency.
- Head mapping by run ID `^[blq](raw|out)100[1-3]$` (the batch's fixed 18 IDs only); joint_original has no
  measurement and is costed at the output_only figures (stated assumption); every run is assumed to complete.
- Grid counts (preregistration 0fa06289...): 3 q x {raw, output_only} x 3 LR x 3 seeds = 54, joint_original 9,
  codec-2 output_only 9; plus one codec-2 training. The engineering batch E (DELEGATED_DECISIONS_V1, D3: 21 runs)
  is reported as its own line. The fixed part F includes any post-load GPU wait inside the admission (conservative).
usage: python -I -B estimate_grid_budget_v2.py <readback attempt dir> <t_k list, e.g. 7680,11520> <codec2 hours>
                                                <output json (new file)>
"""
from __future__ import annotations

import json
import re
import statistics
import sys
from datetime import datetime
from pathlib import Path

H = 19200
GRID = {"raw_waypoint": 27, "output_only_frozen_D": 36, "joint_original": 9}
E_BATCH = {"raw_waypoint": 8, "output_only_frozen_D": 8, "joint_original": 5}  # D3 L route: 6+6+5+4 = 21
RUN_ID = re.compile(r"^[blq](raw|out)100[1-3]$")
HEAD_OF = {"raw": "raw_waypoint", "out": "output_only_frozen_D"}


class EstimateError(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise EstimateError(message)


def when(text):
    return datetime.fromisoformat(text)


def union_seconds(spans):
    total, end = 0.0, None
    for a, b in sorted(spans):
        if end is None or a > end:
            total += (b - a).total_seconds()
            end = b
        elif b > end:
            total += (b - end).total_seconds()
            end = b
    return total


def measurements(attempt, rows, state):
    complete, failures = [], []
    for run_id, row in sorted(rows.items()):
        require(RUN_ID.match(run_id), "run ID outside this batch's fixed set: " + run_id)
        head = HEAD_OF[run_id[1:4]]
        trained = [a for a in state["runs"][run_id].get("admissions", []) if a.get("finished_at_utc")]
        if row.get("class") == "COMPLETE" and "evidence_failure" not in row:
            body = json.loads((attempt / "RETURNED" / run_id / "provenance_summary.json").read_bytes())
            result = body["provenance_without_record_ids"]["result"]
            require(result["actual_updates"] == H and result["training_seconds"] > 0, "complete run differs: " + run_id)
            last = trained[-1]
            e2e = (when(last["finished_at_utc"]) - when(last["started_at_utc"])).total_seconds()
            require(e2e > result["training_seconds"], "end-to-end time below training time: " + run_id)
            complete.append({"run_id": run_id, "head": head, "end_to_end_seconds": e2e,
                             "training_seconds": result["training_seconds"],
                             "fixed_seconds": e2e - result["training_seconds"]})
        elif row.get("class") == "FAILED":
            evidence = row.get("prefix_evidence") or {}
            failures.append({"run_id": run_id, "head": head, "evidence_status": evidence.get("status"),
                             "used_for_rates": False})
    return complete, failures


def shared_use(state):
    spans = [(when(a["started_at_utc"]), when(a["finished_at_utc"])) for run in state["runs"].values()
             for a in run.get("admissions", []) if a.get("finished_at_utc")]
    require(spans, "no finished admissions in the batch state")
    start = when(state["started_at_utc"])
    wall = (max(b for _, b in spans) - start).total_seconds()
    busy = union_seconds(spans)
    summed = sum((b - a).total_seconds() for a, b in spans)
    return {"wall_seconds": wall, "busy_union_seconds": busy, "admission_seconds_sum": summed,
            "waiting_share": (wall - busy) / wall, "observed_concurrency": summed / busy}


def main(attempt_dir, tks, codec2_hours, output):
    attempt, out = Path(attempt_dir), Path(output)
    require(not out.exists(), "output exists; choose a new file")
    candidates = [int(x) for x in tks.split(",")]
    require(candidates and all(t in (3840, 7680, 11520, 15360, 19200) for t in candidates), "t_k list differs")
    codec2 = float(codec2_hours)
    require(codec2 >= 0, "codec-2 hours negative")
    summary = json.loads((attempt / "SUMMARY.json").read_bytes())
    verified = summary.get("verified") or {}
    require(summary.get("status") == "READBACK_PASS" and verified.get("outcome") == "COMPLETE",
            "not an accepted COMPLETE readback")
    state = json.loads((attempt / "RETURNED" / "batch" / "batch_state.json").read_bytes())
    complete, failures = measurements(attempt, verified["runs"], state)
    by_head = {h: [m for m in complete if m["head"] == h] for h in HEAD_OF.values()}
    require(all(by_head.values()), "each measured head needs at least one accepted COMPLETE run")
    by_head["joint_original"] = by_head["output_only_frozen_D"]
    usage = shared_use(state)
    scenarios = {}
    for t in candidates:
        rows = {}
        for name, pick in (("median", statistics.median), ("slowest", max)):
            per_run = {}
            for head, items in by_head.items():
                fixed = pick([m["fixed_seconds"] for m in items])
                train = pick([m["training_seconds"] for m in items])
                per_run[head] = {"lower_hours": (fixed + train * t / H) / 3600, "upper_hours": (fixed + train) / 3600}
            def total(counts, bound):
                return sum(counts[h] * per_run[h][bound] for h in counts)
            grid_low, grid_high = total(GRID, "lower_hours"), total(GRID, "upper_hours")
            rows[name] = {
                "per_run_hours": per_run,
                "E_batch_run_hours": [total(E_BATCH, "lower_hours"), total(E_BATCH, "upper_hours")],
                "grid_run_hours": [grid_low, grid_high],
                "codec2_training_hours_serial": codec2,
                "wall_days_one_running_no_waiting": [(grid_low + codec2) / 24, (grid_high + codec2) / 24],
                "wall_days_one_running_observed_waiting": [
                    (grid_low / (1 - usage["waiting_share"]) + codec2) / 24,
                    (grid_high / (1 - usage["waiting_share"]) + codec2) / 24],
                "wall_days_two_running_observed_waiting": [
                    (grid_low / 2 / (1 - usage["waiting_share"]) + codec2) / 24,
                    (grid_high / 2 / (1 - usage["waiting_share"]) + codec2) / 24],
            }
        scenarios[str(t)] = rows
    result = {"schema": "skillformer_grid_budget_estimate_v2", "t_k_scenarios": candidates, "grid_runs": GRID,
              "E_batch_runs": E_BATCH, "accepted_complete_runs": complete, "failure_samples": failures,
              "shared_use": usage, "scenarios": scenarios,
              "assumptions": ["joint_original costed at output_only figures (no measurement)",
                              "every run completes (failures would cost less but make C1 indeterminate)",
                              "lower bound scales the 20 scheduled evaluations with U; upper bound assumes no saving",
                              "waiting share and concurrency as observed in the diagnostic batch; future sharing "
                              "by other users is not predictable",
                              "two-running scenarios need the E-batch verification (DELEGATED_DECISIONS_V1, D6)"],
              "note": "report for the user's one confirmation under the stage-2 rule; not an approval"}
    with open(out, "x", encoding="utf-8") as stream:
        json.dump(result, stream, indent=1, ensure_ascii=False)
    for t, rows in scenarios.items():
        m = rows["median"]
        print("t_k %s: grid run-hours %.0f-%.0f; days 1 running no wait %.1f-%.1f, observed wait %.1f-%.1f, 2 running %.1f-%.1f"
              % (t, *m["grid_run_hours"], *m["wall_days_one_running_no_waiting"],
                 *m["wall_days_one_running_observed_waiting"], *m["wall_days_two_running_observed_waiting"]))
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 5:
        raise SystemExit(__doc__)
    raise SystemExit(main(*sys.argv[1:]))
