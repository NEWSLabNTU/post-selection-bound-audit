# -*- coding: utf-8 -*-
"""classify_run of supervisor v14 for runs the scheduler never admitted (no run directory) and for refused admissions.
usage: python -I -B test_supervisor14_classify_wsl_v1.py
"""
import json
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
for extra in (HERE, HERE.parent / "POST_20261108_STABILIZED_DEPLOY_V1/DEPLOY_DRAFTS_V5/bundle",
              HERE.parent / "POST_20261108_RAW_STAB_DIAG_V1", HERE.parent / "POST_20261108_STABILIZED_DEPLOY_V1",
              HERE.parent / "POST_20261106_DETACHED_LAUNCH_V1", HERE.parent / "POST_20261106_SHARED_GPU_V1"):
    sys.path.append(str(extra))
import a4_detached_supervisor_v14 as sup  # noqa: E402


class Classify(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "runs"
        self.root.mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def test_never_admitted(self):
        row = sup.classify_run(self.root / "lout1003", "NOT_STARTED_DEADLINE", "output_only_frozen_D")
        self.assertEqual(row, {"status": "NOT_STARTED_DEADLINE", "files": {}, "gpu_evidence": {}, "child_logs": {}})

    def test_missing_directory_with_other_status_fails(self):
        for status in ("CHILD_EXIT0", "CHILD_FAILED", "TERMINATED_AT_BATCH_DEADLINE", None):
            with self.assertRaises(Exception):
                sup.classify_run(self.root / "braw1001", status, "raw_waypoint")

    def test_refused_admissions_keep_their_evidence(self):
        run = self.root / "qraw1002"
        (run / "gpu_checks_a1").mkdir(parents=True)
        (run / "gpu_checks_a1/startup.json").write_text(json.dumps({"decision": "INSUFFICIENT"}))
        (run / "child_a1_stdout.bin").write_bytes(b"x")
        (run / "child_a1_stderr.bin").write_bytes(b"")
        row = sup.classify_run(run, "NOT_STARTED_GPU", "raw_waypoint")
        self.assertEqual(row["status"], "NOT_STARTED_GPU")
        self.assertEqual(sorted(row["gpu_evidence"]), ["gpu_checks_a1/startup.json"])
        self.assertEqual(sorted(row["child_logs"]), ["child_a1_stderr.bin", "child_a1_stdout.bin"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
