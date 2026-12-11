# -*- coding: utf-8 -*-
"""Estimate the formal grid's wall-clock time from the diagnostic batch's measured runtimes (stage-2 rule; v1).

Registered rule (formal_compute_job_time_storage_retry_limits.decision.stage_2_rule, verbatim):
"After calibration, report estimated full-grid wall-clock days from measured runtimes, with shared-use effects and
assumptions; obtain one user confirmation of the estimate/scale before the grid. No total GPU-hour cap. Every batch
and every server operation still requires separate explicit approval."

This tool only reports. It decides nothing, changes no registration, and is not an approval.

Inputs: the diagnostic batch readback attempt directory (SUMMARY.json, RETURNED/<run>/..., RETURNED/batch/
batch_state.json), and U (the update count the grid will use).

Measurements (per run that trained):
- rate = training_seconds / updates done. COMPLETE runs: provenance summary result (19,200 updates). FAILED runs:
  the failure record's training_seconds and last_completed_update. Training seconds include the run's V0
  evaluations (20 scheduled plus step 0) under the shared load of that time, so the rate is a shared-use rate.
- load = post_load.checked_at - startup.checked_at of the admission that passed (data load and checks).
- utilization = (sum of admission durations) / (batch wall span from first admission to last finish): how much of
  the wall clock our runs actually occupied, given other users' GPU memory. Concurrency above 1 raises it.
Model for one grid run: load + U * rate(head). Assumptions, all printed with the result:
- joint_original has no measurement; it is costed at the output_only rate (it also runs the frozen codec);
- the number of V0 evaluations per run stays 21 at any U (every U/20 plus step 0), so for U < 19,200 the measured
  per-update rate (which spreads 21 evaluations over 19,200 updates) slightly underestimates;
- codec-2 training time is not measured here; it is a separate input (hours);
- runs that fail early cost less, but the estimate assumes every run completes (conservative).
Grid counts by the registered design (preregistration 0fa06289...): 3 q x {raw, output_only} x 3 LR x 3 seeds = 54,
joint_original 3 q x 1 LR x 3 seeds = 9, codec-2 output_only 3 q x 3 seeds = 9.
usage: python -I -B estimate_grid_budget_v1.py <readback attempt dir> <U> <codec2 hours> <output json (new file)>
"""
from __future__ import annotations

import json
import statistics
import sys
from datetime import datetime
from pathlib import Path

GRID = {"raw_waypoint": 27, "output_only_frozen_D": 27 + 9, "joint_original": 9}
HEAD_OF = {"raw": "raw_waypoint", "out": "output_only_frozen_D"}
H = 19200


class EstimateError(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise EstimateError(message)


def when(text):
    return datetime.fromisoformat(text)


def run_measurement(returned, run_id, row):
    folder = returned / run_id
    klass = row.get("class")
    if klass == "COMPLETE":
        body = json.loads((folder / "provenance_summary.json").read_bytes())["provenance_without_record_ids"]
        seconds, updates = body["result"]["training_seconds"], body["result"]["actual_updates"]
    elif klass == "FAILED" and (folder / "failure_record.json").is_file():
        record = json.loads((folder / "failure_record.json").read_bytes())
        seconds, updates = record.get("training_seconds"), record.get("last_completed_update")
        if seconds is None or not updates:
            return None
    else:
        return None
    require(isinstance(seconds, (int, float)) and seconds > 0 and type(updates) is int and updates > 0,
            "training time or updates malformed: " + run_id)
    loads = []
    for k in range(1, 6):
        start, post = folder / ("gpu_checks_a%d_startup.json" % k), folder / ("gpu_checks_a%d_post_load.json" % k)
        if start.is_file() and post.is_file():
            a, b = json.loads(start.read_bytes()), json.loads(post.read_bytes())
            if b.get("decision") == "PASS":
                loads.append((when(b["checked_at_utc"]) - when(a["checked_at_utc"])).total_seconds())
    return {"run_id": run_id, "class": klass, "updates": updates, "training_seconds": seconds,
            "rate": seconds / updates, "load_seconds": loads[-1] if loads else None}


def utilization(state):
    spans = [(when(a["started_at_utc"]), when(a["finished_at_utc"])) for run in state["runs"].values()
             for a in run.get("admissions", []) if a.get("finished_at_utc")]
    require(spans, "no finished admissions in the batch state")
    busy = sum((b - a).total_seconds() for a, b in spans)
    wall = (max(b for _, b in spans) - min(a for a, _ in spans)).total_seconds()
    return {"admissions": len(spans), "busy_seconds": busy, "wall_seconds": wall, "utilization": busy / wall}


def main(attempt_dir, updates, codec2_hours, output):
    attempt, out = Path(attempt_dir), Path(output)
    require(not out.exists(), "output exists; choose a new file")
    U, codec2 = int(updates), float(codec2_hours)
    require(20 <= U <= H and U % 20 == 0 and codec2 >= 0, "U or codec-2 hours out of range")
    summary = json.loads((attempt / "SUMMARY.json").read_bytes())
    require(summary.get("status") == "READBACK_PASS", "readback status is not READBACK_PASS")
    rows = summary["verified"]["runs"]
    returned = attempt / "RETURNED"
    measured = [m for run_id, row in sorted(rows.items())
                if (m := run_measurement(returned, run_id, row)) is not None]
    rates = {}
    for m in measured:
        rates.setdefault(HEAD_OF[m["run_id"][1:4]], []).append(m["rate"])
    require(set(rates) == set(HEAD_OF.values()), "both measured heads need at least one trained run")
    rates["joint_original"] = rates["output_only_frozen_D"]
    loads = [m["load_seconds"] for m in measured if m["load_seconds"] is not None]
    require(loads, "no passing admission with load timing")
    usage = utilization(json.loads((returned / "batch" / "batch_state.json").read_bytes()))
    scenarios = {}
    for name, pick in (("median", statistics.median), ("slowest", max)):
        load = pick(loads)
        run_hours = {head: GRID[head] * (load + U * pick(rates[head])) / 3600 for head in GRID}
        total = sum(run_hours.values()) + codec2
        scenarios[name] = {"load_seconds": load, "seconds_per_update": {h: pick(r) for h, r in rates.items()},
                           "run_hours_by_head": run_hours, "codec2_hours": codec2, "total_run_hours": total,
                           "wall_days_if_always_one_running": total / 24,
                           "wall_days_at_measured_utilization": total / 24 / usage["utilization"],
                           "wall_days_if_two_always_running": total / 48}
    result = {"schema": "skillformer_grid_budget_estimate_v1", "U": U, "grid_runs": GRID,
              "measured_runs": measured, "batch_utilization": usage, "scenarios": scenarios,
              "assumptions": __doc__.split("Model for one grid run:")[1].split("Grid counts")[0].strip(),
              "note": "report for the user's one confirmation under the stage-2 rule; not an approval"}
    with open(out, "x", encoding="utf-8") as stream:
        json.dump(result, stream, indent=1, ensure_ascii=False)
    for name, s in scenarios.items():
        print("%-8s run-hours %.1f | days: 1 running %.1f, measured utilization %.1f, 2 running %.1f"
              % (name, s["total_run_hours"], s["wall_days_if_always_one_running"],
                 s["wall_days_at_measured_utilization"], s["wall_days_if_two_always_running"]))
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 5:
        raise SystemExit(__doc__)
    raise SystemExit(main(*sys.argv[1:]))
