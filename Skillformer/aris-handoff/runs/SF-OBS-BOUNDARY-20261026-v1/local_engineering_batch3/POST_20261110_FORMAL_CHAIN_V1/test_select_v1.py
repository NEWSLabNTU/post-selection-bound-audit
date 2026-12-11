# -*- coding: utf-8 -*-
"""Server tests for select_lr_v1 (suite `select`). Pure Python."""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import select_lr_v1 as sel  # noqa: E402

RESULTS = {}
GRID = [1e-5, 3e-5, 1e-4]
CELL = {"q": "full", "head": "raw_waypoint", "codec": "codec-1"}


def rows(values, finals=None):
    """values: {lr: [v1001, v1002, v1003]}; finals: {(lr, seed): state} overrides."""
    out = []
    for lr, vals in values.items():
        for seed, value in zip(sel.SEEDS, vals):
            final = (finals or {}).get((lr, seed), "COMPLETE_ACCEPTED")
            row = {"learning_rate": lr, "seed": seed, "final": final}
            if final == "COMPLETE_ACCEPTED":
                row["best_V0_ADE"] = float(value)
            out.append(row)
    return out


class Select(unittest.TestCase):
    def test_table(self):
        base = {1e-5: [3.0, 3.0, 3.0], 3e-5: [2.0, 2.1, 1.9], 1e-4: [2.5, 2.5, 2.5]}
        out = {}
        r = sel.select_learning_rate(CELL, GRID, rows(base))
        self.assertEqual((r["selection"], r["selected_learning_rate"], r["completeness"]), ("SELECTED", 3e-5, "COMPLETE"))
        out["lowest_mean"] = r["selected_learning_rate"]
        tie = {1e-5: [2.0, 2.0, 2.0], 3e-5: [2.0, 2.0, 2.0], 1e-4: [2.5, 2.5, 2.5]}
        self.assertEqual(sel.select_learning_rate(CELL, GRID, rows(tie))["selected_learning_rate"], 1e-5)
        out["tie_lower_lr"] = 1e-5
        failed = sel.select_learning_rate(CELL, GRID, rows(base, {(3e-5, 1002): "FAILED_ACCEPTED"}))
        self.assertEqual((failed["selected_learning_rate"], failed["per_learning_rate"][repr(3e-5)]["status"],
                          failed["completeness"]), (1e-4, "SEED_FAILED", "COMPLETE"))
        out["seed_failure_excludes_lr"] = failed["selected_learning_rate"]
        missing = sel.select_learning_rate(CELL, GRID, rows(base, {(1e-5, 1003): "MISSING"}))
        self.assertEqual((missing["selection"], missing["completeness"], missing["missing_jobs"]),
                         ("PENDING_MISSING_JOBS", "MISSING_REQUIRED_JOBS", [{"learning_rate": 1e-5, "seed": 1003}]))
        out["missing_seed_waits"] = missing["selection"]
        absent = sel.select_learning_rate(CELL, GRID, rows({1e-5: base[1e-5], 3e-5: base[3e-5]}))
        self.assertEqual((absent["selection"], len(absent["missing_jobs"])), ("PENDING_MISSING_JOBS", 3))
        everything_failed = sel.select_learning_rate(CELL, GRID, rows(base, {(lr, 1001): "FAILED_ACCEPTED" for lr in GRID}))
        self.assertEqual(everything_failed["selection"], "NO_SELECTABLE_LEARNING_RATE")
        joint = sel.select_learning_rate(dict(CELL, head="joint_original"), [1e-4], rows({1e-4: [1.0, 1.1, 1.2]}))
        self.assertEqual(joint["selected_learning_rate"], 1e-4)
        self.assertFalse(r["c1_judged_here"])
        for name, bad in {"lr_outside_grid": rows({3e-4: [1, 1, 1]}),
                          "duplicate": rows(base) + rows({1e-5: [3.0, 3.0, 3.0]})[:1],
                          "unknown_state": rows(base, {(1e-5, 1001): "DONE"}),
                          "complete_without_value": [dict(rows(base)[0], best_V0_ADE=None)] + rows(base)[1:],
                          "nan_value": [dict(rows(base)[0], best_V0_ADE=float("nan"))] + rows(base)[1:]}.items():
            with self.assertRaises(ValueError, msg=name):
                sel.select_learning_rate(CELL, GRID, bad)
            out["refused_" + name] = True
        RESULTS["select_table"] = out


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    report = {"status": "PASS" if program.result.wasSuccessful() else "FAIL", "tests_run": program.result.testsRun,
              "failures": len(program.result.failures), "errors": len(program.result.errors), "results": RESULTS}
    print(json.dumps(report, indent=1, sort_keys=True, default=str))
    sys.exit(0 if program.result.wasSuccessful() else 1)
