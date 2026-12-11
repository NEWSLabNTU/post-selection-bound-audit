# -*- coding: utf-8 -*-
"""Tests for estimate_grid_budget_v2 (run on the server: run_server_tests_v1.py ... estimate2). Synthetic only."""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import estimate_grid_budget_v2 as eb  # noqa: E402

D = "2026-11-09T"


def adm(a, b):
    return {"started_at_utc": D + a + "+00:00", "finished_at_utc": D + b + "+00:00"}


def make(root, *, outcome="COMPLETE", drop_out=False, overlap=False):
    attempt = Path(root) / "ATTEMPT1"
    ret = attempt / "RETURNED"
    rows = {"lraw1001": {"class": "COMPLETE"}, "lout1001": {"class": "COMPLETE"},
            "braw1001": {"class": "FAILED", "prefix_evidence": {"status": "FAILURE_PREFIX_EVIDENCE"}},
            "qraw1001": {"class": "NOT_STARTED_GPU"}}
    if drop_out:
        rows["lout1001"] = {"class": "FAILED", "prefix_evidence": {"status": "FAILURE_PREFIX_EVIDENCE"}}
    for run_id, seconds in (("lraw1001", 3600.0), ("lout1001", 6000.0)):
        (ret / run_id).mkdir(parents=True)
        (ret / run_id / "provenance_summary.json").write_text(json.dumps(
            {"provenance_without_record_ids": {"result": {"training_seconds": seconds, "actual_updates": 19200}}}))
    (ret / "batch").mkdir()
    state = {"started_at_utc": "2026-11-08T23:00:00+00:00", "runs": {
        "lraw1001": {"admissions": [adm("00:00:00", "01:30:00")]},
        "lout1001": {"admissions": [adm("01:00:00" if overlap else "02:00:00", "04:00:00" if not overlap else "03:00:00")]},
        "braw1001": {"admissions": [adm("04:00:00", "05:00:00")]},
        "qraw1001": {"admissions": []}}}
    (ret / "batch" / "batch_state.json").write_text(json.dumps(state))
    (attempt / "SUMMARY.json").write_text(json.dumps({"status": "READBACK_PASS",
                                                      "verified": {"outcome": outcome, "runs": rows}}))
    return attempt


class Estimate(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.out = self.root / "E.json"

    def tearDown(self):
        self.tmp.cleanup()

    def test_numbers(self):
        self.assertEqual(eb.main(str(make(self.root)), "11520,19200", "8", str(self.out)), 0)
        r = json.loads(self.out.read_text(encoding="utf-8"))
        self.assertEqual(sum(r["E_batch_runs"].values()), 21)
        self.assertEqual(sum(r["grid_runs"].values()), 72)
        # lraw: e2e 5400, training 3600 -> fixed 1800; lout: e2e 7200, training 6000 -> fixed 1200
        m = r["scenarios"]["11520"]["median"]
        raw, out = m["per_run_hours"]["raw_waypoint"], m["per_run_hours"]["output_only_frozen_D"]
        self.assertAlmostEqual(raw["lower_hours"], (1800 + 3600 * 0.6) / 3600)
        self.assertAlmostEqual(raw["upper_hours"], 1.5)
        self.assertAlmostEqual(out["lower_hours"], (1200 + 6000 * 0.6) / 3600)
        self.assertAlmostEqual(out["upper_hours"], 2.0)
        self.assertEqual(m["per_run_hours"]["joint_original"], out)
        low, high = 27 * 1.1 + 45 * (4800 / 3600), 27 * 1.5 + 45 * 2.0
        self.assertAlmostEqual(m["grid_run_hours"][0], low)
        self.assertAlmostEqual(m["grid_run_hours"][1], high)
        # wall 23:00 -> 05:00 = 6 h; busy union 1.5 + 2 + 1 = 4.5 h; waiting share 0.25; concurrency 1
        self.assertAlmostEqual(r["shared_use"]["waiting_share"], 0.25)
        self.assertAlmostEqual(r["shared_use"]["observed_concurrency"], 1.0)
        self.assertAlmostEqual(m["wall_days_one_running_no_waiting"][0], (low + 8) / 24)
        self.assertAlmostEqual(m["wall_days_one_running_observed_waiting"][0], (low / 0.75 + 8) / 24)
        self.assertAlmostEqual(m["wall_days_two_running_observed_waiting"][1], (high / 2 / 0.75 + 8) / 24)
        full = r["scenarios"]["19200"]["median"]["per_run_hours"]["raw_waypoint"]
        self.assertAlmostEqual(full["lower_hours"], full["upper_hours"])  # at U = H both bounds are the measurement
        self.assertEqual([f["run_id"] for f in r["failure_samples"]], ["braw1001"])
        self.assertFalse(r["failure_samples"][0]["used_for_rates"])

    def test_overlap_concurrency(self):
        eb.main(str(make(self.root, overlap=True)), "19200", "0", str(self.out))
        r = json.loads(self.out.read_text(encoding="utf-8"))
        # spans 00:00-01:30, 01:00-03:00, 04:00-05:00: union 3 h + 1 h = 4 h; sum 1.5 + 2 + 1 = 4.5 h
        self.assertAlmostEqual(r["shared_use"]["busy_union_seconds"], 4 * 3600)
        self.assertAlmostEqual(r["shared_use"]["observed_concurrency"], 4.5 / 4)

    def test_union(self):
        t = lambda s: datetime.fromisoformat(D + s)  # noqa: E731
        self.assertEqual(eb.union_seconds([(t("00:00:00"), t("01:00:00")), (t("00:30:00"), t("00:45:00"))]), 3600)

    def test_refusals(self):
        with self.assertRaises(eb.EstimateError):
            eb.main(str(make(self.root, outcome="RUNNING_BY_READBACK")), "19200", "8", str(self.out))
        with self.assertRaises(eb.EstimateError):
            eb.main(str(make(self.root / "a", drop_out=True)), "19200", "8", str(self.out))  # no complete output_only
        with self.assertRaises(eb.EstimateError):
            eb.main(str(make(self.root / "b")), "9600", "8", str(self.out))  # not a registered t_k
        self.out.write_text("x")
        with self.assertRaises(eb.EstimateError):
            eb.main(str(make(self.root / "c")), "19200", "8", str(self.out))
        self.assertEqual(self.out.read_text(), "x")


if __name__ == "__main__":
    unittest.main(verbosity=2)
