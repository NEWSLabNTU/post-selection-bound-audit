# -*- coding: utf-8 -*-
"""Tests for estimate_grid_budget_v1 (run on the server: run_server_tests_v1.py ... estimate). Synthetic only."""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import estimate_grid_budget_v1 as eb  # noqa: E402


def gpu(at, decision="PASS"):
    return {"checked_at_utc": at, "decision": decision}


def make(root, *, status="READBACK_PASS"):
    attempt = Path(root) / "ATTEMPT1"
    ret = attempt / "RETURNED"
    runs = {
        # 19,200 updates in 3,840 s -> 0.2 s/update; load 600 s
        "lraw1001": ("COMPLETE", {"provenance_without_record_ids": {"result": {"training_seconds": 3840.0,
                                                                               "actual_updates": 19200}}},
                     "2026-11-09T00:00:00+00:00", "2026-11-09T00:10:00+00:00"),
        # 19,200 updates in 5,760 s -> 0.3 s/update; load 300 s
        "lout1001": ("COMPLETE", {"provenance_without_record_ids": {"result": {"training_seconds": 5760.0,
                                                                               "actual_updates": 19200}}},
                     "2026-11-09T02:00:00+00:00", "2026-11-09T02:05:00+00:00"),
        # failed: 4,000 updates in 1,600 s -> 0.4 s/update; load 900 s
        "braw1001": ("FAILED", {"training_seconds": 1600.0, "last_completed_update": 4000},
                     "2026-11-09T04:00:00+00:00", "2026-11-09T04:15:00+00:00"),
    }
    rows = {}
    for run_id, (klass, body, start, post) in runs.items():
        folder = ret / run_id
        folder.mkdir(parents=True)
        name = "provenance_summary.json" if klass == "COMPLETE" else "failure_record.json"
        (folder / name).write_text(json.dumps(body))
        (folder / "gpu_checks_a1_startup.json").write_text(json.dumps(gpu(start)))
        (folder / "gpu_checks_a1_post_load.json").write_text(json.dumps(gpu(post)))
        rows[run_id] = {"class": klass}
    rows["qraw1001"] = {"class": "NOT_STARTED_GPU"}
    (ret / "batch").mkdir()
    state = {"runs": {
        "lraw1001": {"admissions": [{"started_at_utc": "2026-11-09T00:00:00+00:00", "finished_at_utc": "2026-11-09T01:00:00+00:00"}]},
        "lout1001": {"admissions": [{"started_at_utc": "2026-11-09T02:00:00+00:00", "finished_at_utc": "2026-11-09T03:00:00+00:00"}]},
        "braw1001": {"admissions": [{"started_at_utc": "2026-11-09T03:00:00+00:00", "finished_at_utc": "2026-11-09T04:00:00+00:00"}]},
        "qraw1001": {"admissions": []}}}
    (ret / "batch" / "batch_state.json").write_text(json.dumps(state))
    (attempt / "SUMMARY.json").write_text(json.dumps({"status": status, "verified": {"runs": rows}}))
    return attempt


class Estimate(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.out = self.root / "E.json"

    def tearDown(self):
        self.tmp.cleanup()

    def test_numbers(self):
        self.assertEqual(eb.main(str(make(self.root)), "9600", "8", str(self.out)), 0)
        r = json.loads(self.out.read_text(encoding="utf-8"))
        self.assertEqual(r["grid_runs"], {"raw_waypoint": 27, "output_only_frozen_D": 36, "joint_original": 9})
        s = r["scenarios"]["median"]
        # raw rates 0.2, 0.4 -> median 0.3; out rate 0.3; loads 600, 300, 900 -> median 600
        self.assertAlmostEqual(s["seconds_per_update"]["raw_waypoint"], 0.3)
        self.assertAlmostEqual(s["load_seconds"], 600)
        per_run = (600 + 9600 * 0.3) / 3600  # hours
        self.assertAlmostEqual(s["total_run_hours"], 72 * per_run + 8)
        slow = r["scenarios"]["slowest"]
        self.assertAlmostEqual(slow["seconds_per_update"]["raw_waypoint"], 0.4)
        self.assertAlmostEqual(slow["load_seconds"], 900)
        # busy 3 h over wall 4 h
        self.assertAlmostEqual(r["batch_utilization"]["utilization"], 0.75)
        self.assertAlmostEqual(s["wall_days_at_measured_utilization"], s["total_run_hours"] / 24 / 0.75)
        self.assertEqual(len(r["measured_runs"]), 3)

    def test_refusals(self):
        with self.assertRaises(eb.EstimateError):
            eb.main(str(make(self.root, status="READBACK_FAILED")), "9600", "8", str(self.out))
        with self.assertRaises(eb.EstimateError):
            eb.main(str(make(self.root / "b")), "9610", "8", str(self.out))
        self.out.write_text("x")
        with self.assertRaises(eb.EstimateError):
            eb.main(str(make(self.root / "c")), "9600", "8", str(self.out))
        self.assertEqual(self.out.read_text(), "x")


if __name__ == "__main__":
    unittest.main(verbosity=2)
