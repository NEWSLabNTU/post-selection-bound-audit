# -*- coding: utf-8 -*-
"""Server tests for the batch-E entry's plan checks, boundary v16 and run v16's failure fields (suite `engentry`).
The full gate (controls, policy, request) is exercised by the walk on a policy copy (design test 7), not here."""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = next(path for path in HERE.parents if (path / "AGENTS.md").is_file())
sys.path[:0] = [str(HERE), str(ROOT / "aris-handoff/tools")]

import formal_eng_coverage_run_v1 as entry  # noqa: E402
import formal_training_boundary_v16 as boundary  # noqa: E402
import formal_training_run_v16 as run16  # noqa: E402
from formal_data_boundary_v5 import CONTRACT, BoundaryError  # noqa: E402

RESULTS = {}
L_GRID = [1e-5, 3e-5, 1e-4]


def plan(**extra):
    value = {"schema": entry.PLAN_SCHEMA, "contract_id": CONTRACT, "purpose": entry.PURPOSE, "branch": "L",
             "segment": "L", "U": 7680, "attention": "standard",
             "grids": {"raw_waypoint": L_GRID, "output_only_frozen_D": L_GRID, "joint_original": [1e-4]},
             "u_sources": {}, "q_lock": None,
             "runs": [{"run_id": "e01", "q": "ego_map", "head": "raw_waypoint", "learning_rate": 1e-4, "seed": 1001,
                       "updates": 7680},
                      {"run_id": "e02", "q": "full", "head": "joint_original", "learning_rate": 1e-4, "seed": 1002,
                       "updates": 7680}]}
    value.update(extra)
    return value


def spec(**extra):
    value = {"kind": "s6", "q": "ego_map", "head": "raw_waypoint", "learning_rate": 1e-4, "seed": 1001,
             "updates": 7680, "attention": "standard", "registered_learning_rates": L_GRID}
    value.update(extra)
    return value


class Plan(unittest.TestCase):
    def test_plan_table(self):
        self.assertEqual(entry.check_plan(plan(), spec(), "e01", 7680)["run_id"], "e01")
        joint = spec(q="full", head="joint_original", seed=1002, registered_learning_rates=[1e-4])
        self.assertEqual(entry.check_plan(plan(), joint, "e02", 7680)["head"], "joint_original")
        edet = plan(segment="Edet", runs=[dict(plan()["runs"][0], updates=960)])
        self.assertEqual(entry.check_plan(edet, spec(updates=960), "e01", 7680)["updates"], 960)
        q1 = plan(branch="Q", segment="Q1", attention="qk_rms",
                  grids={"raw_waypoint": [1e-4, 3e-4, 1e-3], "output_only_frozen_D": [1e-4, 3e-4, 1e-3],
                         "joint_original": [3e-4]},
                  runs=[{"run_id": "q1", "q": "full", "head": "output_only_frozen_D", "learning_rate": 1e-3,
                         "seed": 1003, "updates": 7680}])
        q1_spec = spec(q="full", head="output_only_frozen_D", learning_rate=1e-3, seed=1003, attention="qk_rms",
                       registered_learning_rates=[1e-4, 3e-4, 1e-3])
        self.assertEqual(entry.check_plan(q1, q1_spec, "q1", 7680)["learning_rate"], 1e-3)
        refusals = {
            "u_not_approved": (plan(), spec(), "e01", 3840),
            "attention_branch_mismatch": (plan(attention="qk_rms"), spec(attention="qk_rms"), "e01", 7680),
            "spec_attention_differs": (plan(), spec(attention="qk_rms"), "e01", 7680),
            "unknown_run": (plan(), spec(), "e99", 7680),
            "spec_lr_differs": (plan(), spec(learning_rate=3e-5), "e01", 7680),
            "spec_seed_differs": (plan(), spec(seed=1002), "e01", 7680),
            "registered_list_differs": (plan(), spec(registered_learning_rates=[1e-4]), "e01", 7680),
            "updates_not_U": (plan(runs=[dict(plan()["runs"][0], updates=3840)]), spec(updates=3840), "e01", 7680),
            "edet_wrong_length": (plan(segment="Edet"), spec(), "e01", 7680),
            "row_lr_outside_grid": (plan(runs=[dict(plan()["runs"][0], learning_rate=3e-4)]),
                                    spec(learning_rate=3e-4), "e01", 7680),
            "segment_not_in_branch": (plan(segment="Q1"), spec(), "e01", 7680),
            "duplicate_run_ids": (plan(runs=plan()["runs"] + [plan()["runs"][0]]), spec(), "e01", 7680),
            "row_extra_key": (plan(runs=[dict(plan()["runs"][0], attention="standard")]), spec(), "e01", 7680),
            "q1_not_1e3": (dict(q1, runs=[dict(q1["runs"][0], learning_rate=3e-4)]),
                           dict(q1_spec, learning_rate=3e-4), "q1", 7680),
            "wrong_schema": (plan(schema="x"), spec(), "e01", 7680),
            "grid_int_member": (plan(grids=dict(plan()["grids"], raw_waypoint=[1, 1e-4])), spec(), "e01", 7680),
        }
        for name, args in refusals.items():
            with self.assertRaises((BoundaryError, KeyError, TypeError), msg=name):
                entry.check_plan(*args)
        RESULTS["plan_table"] = {"accepted": ["L", "joint", "Edet", "Q1"], "refused": sorted(refusals)}

    def test_q_lock(self):
        qa = [1e-4, 3e-4, 1e-3]
        qb = [3e-5, 1e-4, 3e-4]
        grids = {"raw_waypoint": qb, "output_only_frozen_D": qb, "joint_original": [3e-4]}
        q2b = plan(branch="Q", segment="Q2b", attention="qk_rms", grids=grids, q_lock={"path": "/x", "sha256": "0" * 64})
        lock_b = json.dumps({"decision": "Q-b", "grid": qb}).encode()
        self.assertEqual(entry.check_q_lock(q2b, lock_b)["decision"], "Q-b")
        out = {"q2b_with_lock": True}
        for name, (p, raw) in {
                "q2b_lock_says_qa": (q2b, json.dumps({"decision": "Q-a", "grid": qa}).encode()),
                "q2b_without_lock": (q2b, None),
                "q2b_plan_grid_differs": (dict(q2b, grids=dict(grids, raw_waypoint=qa)), lock_b),
                "lock_on_L": (plan(q_lock={"path": "/x", "sha256": "0" * 64}), lock_b)}.items():
            with self.assertRaises((BoundaryError, KeyError, TypeError), msg=name):
                entry.check_q_lock(p, raw)
            out[name] = "REFUSED"
        self.assertIsNone(entry.check_q_lock(plan(), None))
        RESULTS["q_lock"] = out

    def test_frozen_k_keeps_evidence_check(self):
        good = {"unresolved": {entry.K_ITEM: {"status": "FROZEN", "basis": "b", "frozen_by": "user",
                                              "evidence": [{"path": "p", "sha256": "a" * 64}],
                                              "value": {"K_E": 8, "K_M": 3, "K_N": 2, "n_min": 30}}}}
        entry.frozen_k(good)
        bad = json.loads(json.dumps(good))
        bad["unresolved"][entry.K_ITEM]["evidence"][0]["sha256"] = "XYZ"
        with self.assertRaises(BoundaryError):
            entry.frozen_k(bad)
        RESULTS["frozen_k_evidence_checked"] = True


class Boundary(unittest.TestCase):
    def test_closure_and_closed_formal_gate(self):
        with self.assertRaises(BoundaryError):
            boundary.formal_gate({}, {}, "/x")
        self.assertIn("formal_s6_train_v7.py", boundary.TRAINING_FILES)
        self.assertIn("formal_training_run_v16.py", boundary.TRAINING_FILES)
        self.assertNotIn("formal_training_run_v15.py", boundary.TRAINING_FILES)
        RESULTS["boundary_v16_closure_and_closed_formal_gate"] = list(boundary.TRAINING_FILES)

    def test_run16_failure_fields(self):
        table = {}
        for name, exc, kind in (
                ("budget", BoundaryError("training time budget exceeded"), "time_or_authorization_limit"),
                ("authorization", BoundaryError("training authorization expired"), "time_or_authorization_limit"),
                ("other_boundary", BoundaryError("completion receipt already exists"), "configuration_or_contract"),
                ("disk", OSError(28, "No space left on device"), "io_error"),
                ("host_oom", MemoryError(), "host_out_of_memory"),
                ("gpu_oom", RuntimeError("CUDA out of memory. Tried"), "gpu_out_of_memory"),
                ("interrupt", KeyboardInterrupt(), "interrupted"),
                ("generic", ValueError("x"), "other_exception")):
            fields = run16.run_failure_fields(exc, "parent_acceptance", 7680)
            self.assertEqual(fields["failure_kind"], kind, name)
            self.assertEqual((fields["failure_class"], fields["failure_evidence"]["tensors"],
                              fields["failure_evidence"]["update"]), ("OTHER", [], 7680))
            table[name] = kind
        RESULTS["run16_failure_fields"] = table


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    report = {"status": "PASS" if program.result.wasSuccessful() else "FAIL", "tests_run": program.result.testsRun,
              "failures": len(program.result.failures), "errors": len(program.result.errors), "results": RESULTS}
    print(json.dumps(report, indent=1, sort_keys=True, default=str))
    sys.exit(0 if program.result.wasSuccessful() else 1)
