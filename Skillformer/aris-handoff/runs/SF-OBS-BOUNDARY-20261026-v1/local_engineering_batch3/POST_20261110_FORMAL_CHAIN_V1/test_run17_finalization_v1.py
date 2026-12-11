# -*- coding: utf-8 -*-
"""Finding 5 regression on the REAL run v17 worker and parent supervision (server, CPU only). Suite `run17fin`.
Codex P1 round 2 (CODEX_REVIEW_ATTEMPT8) blocking item 1.

Route: the parent's real formal_training_run_v17.supervise_and_accept -> real bounded_call (spawned child) -> the real
training_worker (via run17_fault_worker_v1, which injects exactly one fault inside the child) -> real trainer v8 with
the captured native model on small synthetic data (40 D0 / 6 V0 records, 20 updates), real DiagnosticRecorder and
PrefixWriter, real failure records and publication. This is the route stage v19 run-one uses after its gate and GPU
observation (the standalone E route stays closed). The on-disk artifacts are then checked with
stabilization_artifacts_v8.failed_run_evidence (recorder files included, observed checkpoint.pt SHA, prefix listing) and
with stage v19 classify_failure.

Cases:
- control: no fault -> COMPLETE, completion.json written, no failure record;
- post_training_budget: the budget check fires after training returned, before provenance (the round-1 example) ->
  worker_finalization record, OTHER time_or_authorization_limit, products absent, no completion receipt;
- recorder_close: the recorder close fails after a successful training -> no candidate, worker_finalization record
  naming the close recording error, OTHER, no completion receipt;
- after_publication: the budget check fires after checkpoint and provenance are published -> worker_finalization
  record with both products published; the parent's own record attempt finds the worker's record and keeps it
  (never overwrites); OTHER; no completion receipt;
- parent_acceptance: the worker writes a candidate, the parent's acceptance fails at its budget check -> the parent
  writes a parent_acceptance record bound to the published products; no completion receipt or pending receipt;
- shortened_reserve: real time, WORKER_RESERVE_SECONDS shortened to 40 s, every check slowed by 1 s, parent deadline
  90 s: the soft budget fires and the failure record is complete before the hard deadline; the parent receives the
  worker's budget failure (not a child termination).
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
import tempfile
import time
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
ROOT = next(path for path in HERE.parents if (path / "AGENTS.md").is_file())
sys.path[:0] = [str(HERE), str(ROOT / "aris-handoff/tools")]
import s2_paths_v1  # noqa: E402,F401  (closure folders; pinned bytes checked)

import a4_remote_stage_v19 as stage  # noqa: E402
import formal_training_boundary_v17 as boundary  # noqa: E402
import formal_training_run_v17 as run17  # noqa: E402
import run17_fault_worker_v1 as faults  # noqa: E402
import stabilization_artifacts_v8 as art  # noqa: E402
from formal_data_boundary_v5 import BoundaryError  # noqa: E402

RESULTS = {}
PREREG_SHA = "a" * 64
SPEC = {"kind": "s6", "head": "raw_waypoint", "q": "full", "seed": 1001, "learning_rate": 3e-4, "updates": 20,
        "attention": "standard", "registered_learning_rates": [1e-4, 3e-4, 1e-3], "shared_resource_timing": False,
        "device": "cpu"}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def scope_for(output, fault, reserve=None):
    request = {"training": dict(SPEC), "model_sources": {}, "attempt_id": "fin_" + fault, "contract_id": "test",
               "training_code_sha256": {}, "code_sha256": {}, "data_artifacts": {}, "codec": None,
               "limits": {"seconds": 3600, "output_bytes": 2 << 30}, "recorder": dict(boundary.RECORDER_BLOCK)}
    prereg = {"unresolved": {"training_updates_optimizer_scheduler_precision":
                             {"decision": dict(boundary.STABILIZATION_RULES)}}}
    scope = {"request": request, "prereg": prereg, "authorization_key": "calibration_pilot", "output": str(output),
             "auth": {"expires_at": (datetime.now(timezone.utc) + timedelta(days=1)).isoformat()},
             "hashes": {"freeze": "f" * 64, "request": "e" * 64, "preregistration": PREREG_SHA}, "_test_fault": fault}
    if reserve is not None:
        scope["_test_reserve"] = reserve
    return scope


class Finalization(unittest.TestCase):
    def supervise(self, fault, *, seconds=3000.0, reserve=None, parent_budget_fault=False):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        output = Path(tmp.name) / "fin" / "training"
        output.parent.mkdir(parents=True)
        scope = scope_for(output, fault, reserve)
        real_check = run17.check_budget

        def parent_check(deadline, expires_at):  # only the parent's acceptance calls run17.check_budget here
            raise BoundaryError("training authorization expired")
        started = time.monotonic()
        deadline = started + seconds
        patches = [patch.object(run17, "training_worker", faults.fault_worker)]
        if parent_budget_fault:
            patches.append(patch.object(run17, "check_budget", parent_check))
        for item in patches:
            item.start()
        try:
            outcome = run17.supervise_and_accept(scope, deadline)
            error = None
        except BaseException as exc:  # noqa: BLE001 - the case inspects it
            outcome, error = None, exc
        finally:
            for item in reversed(patches):
                item.stop()
        self.assertIs(run17.check_budget, real_check)
        return scope, output, outcome, error, time.monotonic() - started, deadline

    def evidence(self, scope, output, *, with_recorder=True):
        base = output.parent
        returned = {path: (base / path).read_bytes() for path in art.RETURNED_PATHS if (base / path).is_file()}
        checkpoint = output / "checkpoint.pt"
        observed = sha(checkpoint.read_bytes()) if checkpoint.is_file() else None
        names = sorted(p.name for p in (output / "prefix").iterdir()) if (output / "prefix").is_dir() else None
        request = scope["request"]
        result = art.failed_run_evidence(returned, request["training"], PREREG_SHA, request["attempt_id"],
                                         request["codec"], with_recorder=with_recorder, checkpoint=observed,
                                         prefix_names=names)
        identity = {"attempt_id": request["attempt_id"], "training": request["training"],
                    "preregistration_sha256": PREREG_SHA, "codec": request["codec"]}
        return result, stage.classify_failure(output, identity)

    def no_receipt(self, output):
        self.assertFalse((output / "completion.json").exists())
        self.assertFalse((output / ".completion.pending").exists())
        leftovers = [p.name for p in output.rglob("*") if p.name.endswith(".pending")]
        self.assertEqual(leftovers, [])

    def accepted_other(self, result, classified, phase, kind):
        self.assertEqual(result["status"], "ACCEPTED", result["reason"])
        self.assertEqual((result["failure"]["failure_class"], result["failure"]["failure_kind"],
                          result["summary"]["failure_record"]["phase"]), ("OTHER", kind, phase))
        self.assertEqual((classified[0], classified[1]["record"], classified[1]["phase"]), ("OTHER_FAILURE", "VALID", phase))

    def test_control_completes(self):
        scope, output, outcome, error, _, _ = self.supervise("none")
        self.assertIsNone(error, error)
        self.assertEqual(outcome["status"], "COMPLETE")
        receipt = json.loads((output / "completion.json").read_bytes())
        self.assertEqual((receipt["status"], receipt["provenance_sha256"]),
                         ("ACCEPTED_BY_PARENT_SUPERVISOR", sha((output / "provenance.json").read_bytes())))
        self.assertFalse((output / "prefix" / "failure_record.json").exists())
        RESULTS["control"] = {"status": outcome["status"]}

    def test_post_training_budget_before_provenance(self):
        scope, output, outcome, error, _, _ = self.supervise("post_training_budget")
        self.assertIsInstance(error, BoundaryError)
        self.assertIn(faults.BUDGET, str(error))
        self.assertFalse((output / "provenance.json").exists())
        self.assertFalse((output / "checkpoint.pt").exists())
        self.no_receipt(output)
        result, classified = self.evidence(scope, output)
        self.accepted_other(result, classified, "worker_finalization", "time_or_authorization_limit")
        self.assertEqual(result["products"], {"checkpoint.pt": {"expect": "absent", "sha256": None},
                                              "provenance.json": {"expect": "absent", "sha256": None}})
        RESULTS["post_training_budget"] = {"kind": result["failure"]["failure_kind"], "products": result["products"]}

    def test_recorder_close_failure(self):
        scope, output, outcome, error, _, _ = self.supervise("recorder_close")
        self.assertIsInstance(error, BoundaryError)
        self.assertIn("diagnostic recorder close failed", str(error))
        self.assertFalse((output / "provenance.json").exists())
        self.no_receipt(output)
        record = json.loads((output / "prefix" / "failure_record.json").read_bytes())
        self.assertEqual([item["step"] for item in record["recording_errors"]], ["close"])
        result, classified = self.evidence(scope, output)
        self.accepted_other(result, classified, "worker_finalization", result["failure"]["failure_kind"])
        self.assertNotIn(result["failure"]["failure_kind"], ("gpu_out_of_memory", "host_out_of_memory"))
        RESULTS["recorder_close"] = {"kind": result["failure"]["failure_kind"],
                                     "recording_errors": record["recording_errors"]}

    def test_after_publication_keeps_worker_record(self):
        scope, output, outcome, error, _, _ = self.supervise("after_publication")
        self.assertIsInstance(error, BoundaryError)
        self.assertTrue((output / "provenance.json").exists() and (output / "checkpoint.pt").exists())
        self.no_receipt(output)
        record = json.loads((output / "prefix" / "failure_record.json").read_bytes())
        self.assertEqual(record["phase"], "worker_finalization")  # the parent's attempt did not replace it
        self.assertEqual((record["worker_outputs"]["checkpoint"]["published"],
                          record["worker_outputs"]["provenance"]["published"]), (True, True))
        result, classified = self.evidence(scope, output)
        self.accepted_other(result, classified, "worker_finalization", "time_or_authorization_limit")
        self.assertEqual(result["products"]["checkpoint.pt"],
                         {"expect": "required", "sha256": sha((output / "checkpoint.pt").read_bytes())})
        self.assertEqual(result["products"]["provenance.json"]["expect"], "required")
        RESULTS["after_publication"] = {"phase": record["phase"], "products": result["products"]}

    def test_parent_acceptance_failure(self):
        scope, output, outcome, error, _, _ = self.supervise("none", parent_budget_fault=True)
        self.assertIsInstance(error, BoundaryError)
        self.assertIn("training authorization expired", str(error))
        self.no_receipt(output)
        record = json.loads((output / "prefix" / "failure_record.json").read_bytes())
        self.assertEqual(record["phase"], "parent_acceptance")
        result, classified = self.evidence(scope, output)
        self.accepted_other(result, classified, "parent_acceptance", "time_or_authorization_limit")
        self.assertEqual(result["products"]["provenance.json"],
                         {"expect": "required", "sha256": sha((output / "provenance.json").read_bytes())})
        RESULTS["parent_acceptance"] = {"phase": record["phase"], "products": result["products"]}

    def test_shortened_reserve_finishes_before_hard_deadline(self):
        scope, output, outcome, error, elapsed, deadline = self.supervise("slow_checks", seconds=90.0, reserve=40)
        self.assertIsInstance(error, BoundaryError)
        self.assertIn(faults.BUDGET, str(error))
        self.assertNotIn("child terminated", str(error))  # the worker ended itself; the parent did not kill it
        self.assertLess(elapsed, 90.0)
        self.no_receipt(output)
        self.assertTrue((output / "prefix" / "failure_record.json").exists())
        result, classified = self.evidence(scope, output)
        self.assertEqual(result["status"], "ACCEPTED", result["reason"])
        self.assertEqual((result["failure"]["failure_class"], result["failure"]["failure_kind"]),
                         ("OTHER", "time_or_authorization_limit"))
        self.assertEqual(classified[0], "OTHER_FAILURE")
        RESULTS["shortened_reserve"] = {"elapsed_s": round(elapsed, 1), "hard_deadline_s": 90.0,
                                        "phase": result["summary"]["failure_record"]["phase"]}


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"status": "PASS" if program.result.wasSuccessful() else "FAIL",
                      "tests_run": program.result.testsRun, "results": RESULTS}, indent=1, default=str))
    sys.exit(0 if program.result.wasSuccessful() else 1)
