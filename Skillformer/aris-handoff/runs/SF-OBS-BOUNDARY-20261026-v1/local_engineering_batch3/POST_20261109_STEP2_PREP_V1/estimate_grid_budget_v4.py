# -*- coding: utf-8 -*-
"""Scale scenarios for batch E and the formal grid from the diagnostic batch's accepted runtimes (stage-2; v4).

Registered rule (formal_compute_job_time_storage_retry_limits.decision.stage_2_rule, verbatim):
"After calibration, report estimated full-grid wall-clock days from measured runtimes, with shared-use effects and
assumptions; obtain one user confirmation of the estimate/scale before the grid. No total GPU-hour cap. Every batch
and every server operation still requires separate explicit approval."
This tool only reports scenarios for that one confirmation; it decides nothing and changes no registration.

v4 (Codex review round 3, item 3): the two E side actions are listed with their assumed GPU cost, serial and
separate from run time: the determinism probe E-det (3 short runs) and the V0 non-finite check E-nf, 1 h each
(DELEGATED_DECISIONS_V3, D3); both are replaced by measurements once they have run.
v3 (Codex review round 2, item 2), on top of v2 (accepted COMPLETE end-to-end time E, fixed part F = E - T, U
bounds [F + T*U/H, F + T], failure samples never in rates, interval union, codec-2 serial):
- The branch (L or Q) must equal the readback's selection. Batch E is costed per segment of that branch
  (DELEGATED_DECISIONS_V3, D3): L one segment of 9 raw + 9 output_only + 5 joint (23); Q segment 1 of 3 + 3
  (q=full, lr 1e-3), then segment 2 as Q-a 6 + 6 + 3 (original grid kept) or Q-b 9 + 9 + 3 (fallback grid, with
  low-end checks and references); both Q variants are reported because segment 2 depends on segment 1.
- Primary scenarios use only the selected candidate's accepted COMPLETE runs; all candidates' COMPLETE runs appear
  only as a separate sensitivity scenario.
- The batch-state indicator is admission occupancy (load, GPU checks, post-load waits and refused admissions count
  as occupied), reported as `no_admission_share` and `admission_occupancy_concurrency`, never as training
  concurrency.
- Head mapping by run ID `^[blq](raw|out)100[1-3]$` (this batch's fixed 18 IDs only); joint_original is costed at
  the output_only figures; every run is assumed to complete; per-batch action, review and approval time is listed
  as not modeled. The fixed part F includes any post-load GPU wait inside the admission (conservative).
Grid counts (preregistration 0fa06289...): 54 + 9 + 9, plus one codec-2 training.
usage: python -I -B estimate_grid_budget_v4.py <readback attempt dir> <L|Q> <t_k list, e.g. 7680,11520>
                                                <codec2 hours> <output json (new file)>
"""
from __future__ import annotations

import json
import re
import statistics
import sys
from datetime import datetime
from pathlib import Path

H = 19200
E_AUX_GPU_HOURS = {"E_det_determinism_probe": 1.0, "E_nf_v0_nonfinite_check": 1.0}  # assumed
GRID = {"raw_waypoint": 27, "output_only_frozen_D": 36, "joint_original": 9}
# DELEGATED_DECISIONS_V3, D3. L route: one segment of 23 (ego_map 6, ego_only 6, joint 5, low-end 1e-5 checks 4,
# full 1e-4 seed-1001 references 2). Q route: segment 1 (q=full, lr 1e-3, 6), then segment 2 depending on its
# outcome: Q-a (original grid kept: 15) or Q-b (fallback grid: 15 + low-end 3e-5 checks 4 + full 3e-4 references 2).
E_VARIANTS = {
    "L": {"L": [{"raw_waypoint": 9, "output_only_frozen_D": 9, "joint_original": 5}]},
    "Q": {"Q-a": [{"raw_waypoint": 3, "output_only_frozen_D": 3, "joint_original": 0},
                  {"raw_waypoint": 6, "output_only_frozen_D": 6, "joint_original": 3}],
          "Q-b": [{"raw_waypoint": 3, "output_only_frozen_D": 3, "joint_original": 0},
                  {"raw_waypoint": 9, "output_only_frozen_D": 9, "joint_original": 3}]}}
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
    """Admission occupancy, not training concurrency: an admission interval includes data load, GPU checks,
    post-load waits and a refused-before-training admission (exit 3) as well as training."""
    spans = [(when(a["started_at_utc"]), when(a["finished_at_utc"])) for run in state["runs"].values()
             for a in run.get("admissions", []) if a.get("finished_at_utc")]
    require(spans, "no finished admissions in the batch state")
    start = when(state["started_at_utc"])
    wall = (max(b for _, b in spans) - start).total_seconds()
    busy = union_seconds(spans)
    summed = sum((b - a).total_seconds() for a, b in spans)
    return {"wall_seconds": wall, "admission_union_seconds": busy, "admission_seconds_sum": summed,
            "no_admission_share": (wall - busy) / wall, "admission_occupancy_concurrency": summed / busy,
            "meaning": "share of the batch wall time with no admission of ours (waiting for GPU memory), and the "
                       "average number of our admissions open at once; neither is a training concurrency"}


def scenario(by_head, t, codec2, usage, segments):
    rows = {}
    wait = 1 - usage["no_admission_share"]
    for name, pick in (("median", statistics.median), ("slowest", max)):
        per_run = {}
        for head, items in by_head.items():
            fixed = pick([m["fixed_seconds"] for m in items])
            train = pick([m["training_seconds"] for m in items])
            per_run[head] = {"lower_hours": (fixed + train * t / H) / 3600, "upper_hours": (fixed + train) / 3600}

        def total(counts, bound):
            return sum(counts[h] * per_run[h][bound] for h in counts)
        grid = [total(GRID, "lower_hours"), total(GRID, "upper_hours")]
        e_segments = [[total(seg, "lower_hours"), total(seg, "upper_hours")] for seg in segments]
        rows[name] = {
            "per_run_hours": per_run,
            "E_segments_run_hours": e_segments,
            "E_aux_gpu_hours_serial_assumed": sum(E_AUX_GPU_HOURS.values()),
            "E_wall_days_one_running_observed_waiting": [
                (sum(seg[i] for seg in e_segments) / wait + sum(E_AUX_GPU_HOURS.values())) / 24 for i in (0, 1)],
            "grid_run_hours": grid,
            "codec2_training_hours_serial": codec2,
            "grid_wall_days_one_running_no_waiting": [(g + codec2) / 24 for g in grid],
            "grid_wall_days_one_running_observed_waiting": [(g / wait + codec2) / 24 for g in grid],
            "grid_wall_days_two_running_observed_waiting": [(g / 2 / wait + codec2) / 24 for g in grid],
        }
    return rows


def main(attempt_dir, branch, tks, codec2_hours, output):
    attempt, out = Path(attempt_dir), Path(output)
    require(not out.exists(), "output exists; choose a new file")
    require(branch in E_VARIANTS, "branch must be L or Q")
    candidates = [int(x) for x in tks.split(",")]
    require(candidates and all(t in (3840, 7680, 11520, 15360, 19200) for t in candidates), "t_k list differs")
    codec2 = float(codec2_hours)
    require(codec2 >= 0, "codec-2 hours negative")
    summary = json.loads((attempt / "SUMMARY.json").read_bytes())
    verified = summary.get("verified") or {}
    require(summary.get("status") == "READBACK_PASS" and verified.get("outcome") == "COMPLETE",
            "not an accepted COMPLETE readback")
    require((verified.get("selection") or {}).get("selected") == branch,
            "the branch differs from the readback's selection")
    state = json.loads((attempt / "RETURNED" / "batch" / "batch_state.json").read_bytes())
    complete, failures = measurements(attempt, verified["runs"], state)
    selected = [m for m in complete if m["run_id"][0] == branch.lower()]
    sets = {"selected_candidate": selected, "sensitivity_all_candidates": complete}
    usage = shared_use(state)
    scenarios = {}
    for label, items in sets.items():
        by_head = {h: [m for m in items if m["head"] == h] for h in HEAD_OF.values()}
        require(all(by_head.values()), label + ": each measured head needs at least one accepted COMPLETE run")
        by_head["joint_original"] = by_head["output_only_frozen_D"]
        scenarios[label] = {variant: {str(t): scenario(by_head, t, codec2, usage, segments) for t in candidates}
                            for variant, segments in E_VARIANTS[branch].items()}
    result = {"schema": "skillformer_grid_budget_estimate_v4", "branch": branch, "t_k_scenarios": candidates,
              "grid_runs": GRID, "E_variants": E_VARIANTS[branch], "E_aux_actions_gpu_hours_assumed": E_AUX_GPU_HOURS, "accepted_complete_runs": complete,
              "selected_candidate_runs": [m["run_id"] for m in selected], "failure_samples": failures,
              "shared_use": usage, "scenarios": scenarios,
              "batches_and_actions": {"E": {v: len(g) for v, g in E_VARIANTS[branch].items()}, "codec2_training": 1, "q_batches": 3,
                                      "codec2_output_only": 1,
                                      "not_modeled": "per-batch upload/launch/readback, review and approval time"},
              "assumptions": ["primary scenario: the selected candidate's accepted COMPLETE runs only; the other "
                              "candidates' runs appear only in the sensitivity scenario",
                              "joint_original costed at output_only figures (no measurement)",
                              "every run completes (a failure would cost less and is handled by the failure rules)",
                              "lower bound scales the 20 scheduled evaluations with U; upper bound assumes no saving",
                              "waiting is the diagnostic batch's no-admission share; future sharing by other users "
                              "is not predictable",
                              "two-running scenarios need the E-batch verification (DELEGATED_DECISIONS_V3, D6)"],
              "note": "report for the user's one confirmation under the stage-2 rule; not an approval"}
    with open(out, "x", encoding="utf-8") as stream:
        json.dump(result, stream, indent=1, ensure_ascii=False)
    for variant, by_t in scenarios["selected_candidate"].items():
      for t, rows in by_t.items():
        m = rows["median"]
        print(variant + " t_k %s: E days %.1f-%.1f; grid run-hours %.0f-%.0f; grid days 1 running observed wait %.1f-%.1f, "
              "2 running %.1f-%.1f" % (t, *m["E_wall_days_one_running_observed_waiting"], *m["grid_run_hours"],
                                       *m["grid_wall_days_one_running_observed_waiting"],
                                       *m["grid_wall_days_two_running_observed_waiting"]))
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 6:
        raise SystemExit(__doc__)
    raise SystemExit(main(*sys.argv[1:]))
