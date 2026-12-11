# -*- coding: utf-8 -*-
"""Stage v19 `classify_failure` on artifacts-v8 failure evidence written to disk (server, CPU only, no torch).
Suite `stage19c`.

The evidence bytes come from test_artifacts8_v1.Run, the synthetic producer that follows the real writers' byte
contracts (prefix writer, recorder lines, run v17 worker_outputs, failure_kind_v1 classification of real exception
objects). They are written under <task root>/training exactly where run v17 leaves them; classify_failure reads them
back with its caps, the prefix listing and the observed checkpoint.pt.
- NUMERIC (V0 non-finite prediction) -> NUMERIC_FAILURE;
- tier-A GPU OOM -> OTHER_FAILURE with retry evidence; tier-B memory-like -> OTHER_FAILURE with its label (no retry
  is decided here);
- a run-written worker_finalization record (time budget) -> OTHER_FAILURE;
- refused to OTHER_FAILURE/INVALID or MISSING: no record; a class flipped to NUMERIC; another run's identity; a
  record over its cap; a stray pending file in training/prefix; a checkpoint.pt the record says was never written; a
  symlinked record.
"""
from __future__ import annotations

import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s2_paths_v1  # noqa: E402,F401  (closure folders; pinned bytes checked)

import test_artifacts8_v1 as a8  # noqa: E402  (helpers; its TestCases are not collected here)
import a4_remote_stage_v19 as stage  # noqa: E402
import stabilization_artifacts_v8 as art  # noqa: E402
from formal_data_boundary_v3 import canonical  # noqa: E402

RESULTS = {}


def identity(run, attempt=None):
    return {"attempt_id": run.attempt if attempt is None else attempt, "training": run.spec,
            "preregistration_sha256": a8.PREREG, "codec": run.codec}


def write(base, returned):
    for relative, raw in returned.items():
        path = base / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(raw)
    return base / "training"


class Classify(unittest.TestCase):
    def place(self, returned):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        return write(Path(tmp.name) / "q1r1001", returned)

    def test_accepted_classes(self):
        out = {}
        run = a8.Run()
        numeric = a8.TrainerFailures.v0_numeric(None, run)
        status, evidence = stage.classify_failure(self.place(run.trainer_returned(numeric)), identity(run))
        self.assertEqual((status, evidence["record"], evidence["failure_kind"]),
                         ("NUMERIC_FAILURE", "VALID", "nonfinite_v0_prediction"))
        out["numeric"] = evidence["failure_kind"]
        oom = {"update": 13, "phase": "forward", "check": "OutOfMemoryError", "tensors": [],
               "exception_types": list(a8.OOM_TYPES), "raised_by_check": False}
        record = run.trainer_record("training", 12, "OTHER", "gpu_out_of_memory", a8.OOM_MESSAGE, oom,
                                    detail={"update": 13, "phase": "forward"})
        status, evidence = stage.classify_failure(self.place(run.trainer_returned(record)), identity(run))
        self.assertEqual((status, evidence["failure_kind"], evidence["retry_evidence"], evidence["memory_like"]),
                         ("OTHER_FAILURE", "gpu_out_of_memory", True, None))
        out["tier_a"] = (evidence["failure_kind"], evidence["retry_evidence"])
        cls, kind, ev, message = a8.other_evidence(RuntimeError("CUDA error: out of memory"), 13, "forward")
        record = run.trainer_record("training", 12, cls, kind, message, ev, detail={"update": 13, "phase": "forward"})
        status, evidence = stage.classify_failure(self.place(run.trainer_returned(record)), identity(run))
        self.assertEqual((status, evidence["retry_evidence"], evidence["memory_like"]),
                         ("OTHER_FAILURE", False, "cuda_error_out_of_memory"))
        out["tier_b"] = evidence["memory_like"]
        record = run.run_record()
        status, evidence = stage.classify_failure(self.place(run.run_returned(record)), identity(run))
        self.assertEqual((status, evidence["record"], evidence["phase"]),
                         ("OTHER_FAILURE", "VALID", "worker_finalization"))
        out["run_written"] = evidence["failure_kind"]
        RESULTS["accepted_classes"] = out

    def test_refusals(self):
        out = {}
        run = a8.Run()
        numeric = a8.TrainerFailures.v0_numeric(None, run)
        returned = run.trainer_returned(numeric)
        with tempfile.TemporaryDirectory() as empty:
            status, evidence = stage.classify_failure(Path(empty) / "training", identity(run))
        self.assertEqual((status, evidence["record"]), ("OTHER_FAILURE", "MISSING"))
        out["missing"] = evidence

        def refused(name, training, ident=None):
            status, evidence = stage.classify_failure(training, ident or identity(run))
            self.assertEqual((status, evidence["record"]), ("OTHER_FAILURE", "INVALID"), name)
            out[name] = (evidence.get("error") or "")[:90]

        oom = {"update": 13, "phase": "forward", "check": "OutOfMemoryError", "tensors": [],
               "exception_types": list(a8.OOM_TYPES), "raised_by_check": False}
        record = run.trainer_record("training", 12, "OTHER", "gpu_out_of_memory", a8.OOM_MESSAGE, oom,
                                    detail={"update": 13, "phase": "forward"})
        flipped = run.trainer_returned(record)
        body = json.loads(flipped[art.FAILURE_PATH])
        body["failure_class"] = "NUMERIC"
        flipped[art.FAILURE_PATH] = canonical(body)
        refused("class_flipped_to_numeric", self.place(flipped))
        refused("identity_differs", self.place(returned), identity(run, attempt="another_q1r1001"))
        with patch.object(art, "FAILURE_RECORD_CAP", 64):
            refused("record_over_cap", self.place(returned))
        training = self.place(returned)
        (training / "prefix" / ".failure_record.json.pending").write_bytes(b"{}")
        refused("stray_pending_prefix_file", training)
        training = self.place(returned)
        (training / "checkpoint.pt").write_bytes(b"not a product")
        refused("checkpoint_never_written", training)
        training = self.place(returned)
        record_path = training.parent / art.FAILURE_PATH
        target = training.parent / "elsewhere.json"
        target.write_bytes(record_path.read_bytes())
        record_path.unlink()
        os.symlink(target, record_path)
        refused("symlinked_record", training)
        RESULTS["refusals"] = out


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"status": "PASS" if program.result.wasSuccessful() else "FAIL",
                      "tests_run": program.result.testsRun, "results": RESULTS}, indent=1, default=str))
    sys.exit(0 if program.result.wasSuccessful() else 1)
