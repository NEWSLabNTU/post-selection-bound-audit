# -*- coding: utf-8 -*-
"""Stage v18 `classify_failure` on real failure evidence (server, CPU only). Suite `stage18c`.

The records come from the real writers through test_artifacts7_v1.produce (trainer v7, PrefixWriter, recorder):
- a NUMERIC failure (non-finite loss) must give NUMERIC_FAILURE;
- an OTHER failure (GPU OOM) must give OTHER_FAILURE;
- so must: no record; a tampered record (class flipped to NUMERIC with OTHER evidence); a record that belongs to
  another run (identity differs); a record over its cap.
"""
from __future__ import annotations

import os

os.environ["CUDA_VISIBLE_DEVICES"] = ""

import json  # noqa: E402
import sys  # noqa: E402
import tempfile  # noqa: E402
import unittest  # noqa: E402
from pathlib import Path  # noqa: E402
from unittest.mock import patch  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import test_artifacts7_v1 as a7  # noqa: E402  (helpers and paths; its TestCases are not collected here)
import a4_remote_stage_v18 as stage  # noqa: E402
import stabilization_artifacts_v7 as art  # noqa: E402
import torch  # noqa: E402
from a4_action_wire_v3 import canonical  # noqa: E402

RESULTS = {}


def identity(spec, attempt="t7"):
    return {"attempt_id": attempt, "training": spec, "preregistration_sha256": a7.PREREG, "codec": None}


class Classify(unittest.TestCase):
    def produce(self, *patches):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        for item in patches:
            item.start()
        try:
            run = a7.produce(a7.formal(), tmp.name)
        finally:
            for item in patches:
                item.stop()
        self.assertEqual(run["outcome"], "FAILED")
        return Path(tmp.name) / "training", run["spec"]

    def test_real_records(self):
        out = {}
        numeric_dir, spec = self.produce(a7.nth_loss(3, lambda m, v: v * float("nan")))
        status, evidence = stage.classify_failure(numeric_dir, identity(spec))
        self.assertEqual((status, evidence["failure_kind"]), ("NUMERIC_FAILURE", "nonfinite_loss"))
        out["numeric"] = evidence
        oom = torch.cuda.OutOfMemoryError("CUDA out of memory")

        def raise_oom(model, value):
            raise oom
        other_dir, _ = self.produce(a7.nth_loss(3, raise_oom))
        status, evidence = stage.classify_failure(other_dir, identity(spec))
        self.assertEqual((status, evidence["failure_kind"]), ("OTHER_FAILURE", "gpu_out_of_memory"))
        out["other"] = evidence["failure_kind"]
        with tempfile.TemporaryDirectory() as empty:
            self.assertEqual(stage.classify_failure(Path(empty), identity(spec)),
                             ("OTHER_FAILURE", {"record": "MISSING"}))
        out["missing"] = "OTHER_FAILURE"
        record_path = other_dir / art.FAILURE
        record = json.loads(record_path.read_bytes())
        record["failure_class"] = "NUMERIC"
        record_path.write_bytes(canonical(record))
        status, evidence = stage.classify_failure(other_dir, identity(spec))
        self.assertEqual((status, evidence["record"]), ("OTHER_FAILURE", "INVALID"))
        out["tampered"] = evidence["error"][:80]
        status, evidence = stage.classify_failure(numeric_dir, identity(spec, attempt="another"))
        self.assertEqual((status, evidence["record"]), ("OTHER_FAILURE", "INVALID"))
        out["identity_differs"] = evidence["error"][:80]
        with patch.object(art, "FAILURE_RECORD_CAP", 64):
            status, evidence = stage.classify_failure(numeric_dir, identity(spec))
        self.assertEqual((status, evidence["record"]), ("OTHER_FAILURE", "INVALID"))
        out["over_cap"] = evidence["error"][:80]
        RESULTS["classify_failure_real_records"] = out


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"status": "PASS" if program.result.wasSuccessful() else "FAIL",
                      "tests_run": program.result.testsRun, "results": RESULTS}, indent=1, default=str))
    sys.exit(0 if program.result.wasSuccessful() else 1)
