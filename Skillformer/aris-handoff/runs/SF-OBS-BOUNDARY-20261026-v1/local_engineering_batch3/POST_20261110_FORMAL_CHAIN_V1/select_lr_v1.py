# -*- coding: utf-8 -*-
"""Formal learning-rate selection per (q, head, codec) (FORMAL_GRID_CHAIN_DESIGN_V5 C8; DELEGATED_DECISIONS_V5 D4).
Pure function over doubly accepted run outcomes; the registered text governs:

- Registered selection (preregistration `search_grid_each_head_and_equal_budget.decision.selection`): "for each (q,
  head, codec) choose the learning rate with the lowest mean V0 record-weighted ADE over the three seeds; all seeds use
  that learning rate in the primary analysis". A run's value is its own best V0 ADE (the registered best-checkpoint
  rule, earliest on ties), taken from a COMPLETE_ACCEPTED run.
- D4: a learning rate with a failed seed has no registered mean and cannot be selected; no surviving-seed mean, no
  penalty value, no extra seeds; a tie in the mean goes to the lower learning rate.
- A run's `final` state is the one left after the registered retry rules (one infrastructure retry for evidenced OOM;
  requeue of NOT_STARTED; confirmation of UNKNOWN; repeated readback): COMPLETE_ACCEPTED, FAILED_ACCEPTED, or MISSING
  (no accepted outcome yet).
- A learning rate with a MISSING seed and no failed seed could still turn out lowest, so the cell waits
  (PENDING_MISSING_JOBS) instead of selecting among the others.
- Completeness: MISSING_REQUIRED_JOBS lists every required (learning rate, seed) without an accepted outcome. It only
  reports; C1 is judged at B scoring, where the registered order applies (not_supported conditions take precedence
  over missing jobs), so this tool never judges C1.
"""
from __future__ import annotations

import math

SEEDS = (1001, 1002, 1003)
FINAL = ("COMPLETE_ACCEPTED", "FAILED_ACCEPTED", "MISSING")


def select_learning_rate(cell, grid, rows):
    """`cell`: {q, head, codec}; `grid`: the frozen grid for this head; `rows`: one per (learning_rate, seed) with
    `final` and, for COMPLETE_ACCEPTED, `best_V0_ADE`. Returns the selection record."""
    if not (isinstance(grid, list) and grid and len(set(grid)) == len(grid)):
        raise ValueError("grid differs")
    table = {}
    for row in rows:
        key = (row["learning_rate"], row["seed"])
        if row["learning_rate"] not in grid or row["seed"] not in SEEDS or key in table or row["final"] not in FINAL:
            raise ValueError("run row outside the cell's required jobs, duplicated, or with an unknown state")
        if row["final"] == "COMPLETE_ACCEPTED":
            value = row.get("best_V0_ADE")
            if not (type(value) is float and math.isfinite(value) and value >= 0):
                raise ValueError("a complete run needs a finite best V0 ADE")
        table[key] = row
    missing = sorted((lr, seed) for lr in grid for seed in SEEDS
                     if table.get((lr, seed), {"final": "MISSING"})["final"] == "MISSING")
    per_lr = {}
    for lr in sorted(grid):
        finals = [table.get((lr, seed), {"final": "MISSING"})["final"] for seed in SEEDS]
        if "FAILED_ACCEPTED" in finals:
            per_lr[lr] = {"status": "SEED_FAILED", "mean_best_V0_ADE": None}
        elif "MISSING" in finals:
            per_lr[lr] = {"status": "MISSING_SEEDS", "mean_best_V0_ADE": None}
        else:
            values = [table[(lr, seed)]["best_V0_ADE"] for seed in SEEDS]
            per_lr[lr] = {"status": "COMPLETE_MEAN", "mean_best_V0_ADE": sum(values) / 3.0, "values": values}
    record = {"cell": cell, "grid": sorted(grid), "per_learning_rate": {repr(lr): v for lr, v in per_lr.items()},
              "completeness": "MISSING_REQUIRED_JOBS" if missing else "COMPLETE",
              "missing_jobs": [{"learning_rate": lr, "seed": seed} for lr, seed in missing],
              "c1_judged_here": False}
    if any(entry["status"] == "MISSING_SEEDS" for entry in per_lr.values()):
        record.update(selection="PENDING_MISSING_JOBS", selected_learning_rate=None)
        return record
    candidates = [(entry["mean_best_V0_ADE"], lr) for lr, entry in per_lr.items() if entry["status"] == "COMPLETE_MEAN"]
    if not candidates:
        record.update(selection="NO_SELECTABLE_LEARNING_RATE", selected_learning_rate=None)
        return record
    best = min(candidates)  # lowest mean; on an exact tie, the lower learning rate
    record.update(selection="SELECTED", selected_learning_rate=best[1])
    return record
