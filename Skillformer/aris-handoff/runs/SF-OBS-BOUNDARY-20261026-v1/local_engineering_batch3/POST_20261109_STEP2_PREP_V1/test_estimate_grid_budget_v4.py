# -*- coding: utf-8 -*-
"""Tests for estimate_grid_budget_v4 (run on the server: run_server_tests_v1.py ... estimate4). Synthetic only."""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import estimate_grid_budget_v4 as eb  # noqa: E402

D = "2026-11-09T"


def adm(a, b):
    return {"started_at_utc": D + a + "+00:00", "finished_at_utc": D + b + "+00:00"}


# run -> (class, training seconds or None, admission)
FIXTURE = {
    "lraw1001": ("COMPLETE", 3600.0, adm("00:00:00", "01:30:00")),   # e2e 5400, fixed 1800
    "lout1001": ("COMPLETE", 6000.0, adm("02:00:00", "04:00:00")),   # e2e 7200, fixed 1200
    "qraw1001": ("COMPLETE", 7200.0, adm("04:00:00", "06:30:00")),   # e2e 9000, fixed 1800 (other candidate)
    "qout1001": ("COMPLETE", 7200.0, adm("06:30:00", "09:00:00")),   # e2e 9000, fixed 1800
    "braw1001": ("FAILED", None, adm("09:00:00", "10:00:00")),
}


def make(root, *, selected="L", outcome="COMPLETE"):
    attempt = Path(root) / "ATTEMPT1"
    ret = attempt / "RETURNED"
    rows, runs = {}, {}
    for run_id, (klass, seconds, span) in FIXTURE.items():
        rows[run_id] = {"class": klass}
        if klass == "FAILED":
            rows[run_id]["prefix_evidence"] = {"status": "FAILURE_PREFIX_EVIDENCE"}
        else:
            (ret / run_id).mkdir(parents=True)
            (ret / run_id / "provenance_summary.json").write_text(json.dumps(
                {"provenance_without_record_ids": {"result": {"training_seconds": seconds, "actual_updates": 19200}}}))
        runs[run_id] = {"admissions": [span]}
    (ret / "batch").mkdir(parents=True)
    (ret / "batch" / "batch_state.json").write_text(json.dumps(
        {"started_at_utc": "2026-11-08T22:00:00+00:00", "runs": runs}))
    (attempt / "SUMMARY.json").write_text(json.dumps({"status": "READBACK_PASS", "verified": {
        "outcome": outcome, "runs": rows, "selection": {"selected": selected}}}))
    return attempt


class Estimate(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.out = self.root / "E.json"

    def tearDown(self):
        self.tmp.cleanup()

    def load(self):
        return json.loads(self.out.read_text(encoding="utf-8"))

    def test_L_primary_uses_selected_only(self):
        self.assertEqual(eb.main(str(make(self.root)), "L", "11520", "8", str(self.out)), 0)
        r = self.load()
        self.assertEqual(r["selected_candidate_runs"], ["lout1001", "lraw1001"])
        m = r["scenarios"]["selected_candidate"]["L"]["11520"]["median"]
        raw = m["per_run_hours"]["raw_waypoint"]
        self.assertAlmostEqual(raw["lower_hours"], (1800 + 3600 * 0.6) / 3600)   # L only
        self.assertAlmostEqual(raw["upper_hours"], 1.5)
        e = m["E_segments_run_hours"]
        self.assertEqual(len(e), 1)
        out_low = (1200 + 6000 * 0.6) / 3600
        self.assertAlmostEqual(e[0][0], 9 * 1.1 + 14 * out_low)  # 9 raw + (9 out + 5 joint)
        s = r["scenarios"]["sensitivity_all_candidates"]["L"]["11520"]["median"]["per_run_hours"]["raw_waypoint"]
        self.assertAlmostEqual(s["upper_hours"], ((1800 + 3600) + (1800 + 7200)) / 2 / 3600)  # median of L and Q
        self.assertEqual(sum(sum(seg.values()) for seg in r["E_variants"]["L"]), 23)
        self.assertEqual(r["E_aux_actions_gpu_hours_assumed"], {"E_det_determinism_probe": 1.0, "E_nf_v0_nonfinite_check": 1.0})
        self.assertAlmostEqual(m["E_wall_days_one_running_observed_waiting"][0],
                               (e[0][0] / (1 - r["shared_use"]["no_admission_share"]) + 2.0) / 24)
        self.assertEqual(sum(r["grid_runs"].values()), 72)

    def test_Q_two_segments_both_variants(self):
        eb.main(str(make(self.root, selected="Q")), "Q", "19200", "0", str(self.out))
        r = self.load()
        sizes = {v: [sum(seg.values()) for seg in segs] for v, segs in r["E_variants"].items()}
        self.assertEqual(sizes, {"Q-a": [6, 15], "Q-b": [6, 21]})
        heads = {h: sum(seg[h] for seg in r["E_variants"]["Q-a"]) for h in r["E_variants"]["Q-a"][0]}
        self.assertEqual(heads, {"raw_waypoint": 9, "output_only_frozen_D": 9, "joint_original": 3})
        m = r["scenarios"]["selected_candidate"]["Q-a"]["19200"]["median"]
        self.assertAlmostEqual(m["E_segments_run_hours"][0][1], 6 * 2.5)   # Q runs: 9000 s each
        self.assertAlmostEqual(m["E_segments_run_hours"][1][1], 15 * 2.5)
        mb = r["scenarios"]["selected_candidate"]["Q-b"]["19200"]["median"]
        self.assertAlmostEqual(mb["E_segments_run_hours"][1][1], 21 * 2.5)

    def test_occupancy_indicator(self):
        eb.main(str(make(self.root)), "L", "19200", "0", str(self.out))
        u = self.load()["shared_use"]
        # wall 22:00 -> 10:00 = 12 h; admissions back to back 00:00-01:30, 02:00-10:00 -> union 9.5 h
        self.assertAlmostEqual(u["no_admission_share"], 2.5 / 12)
        self.assertAlmostEqual(u["admission_occupancy_concurrency"], 1.0)
        self.assertNotIn("observed_concurrency", u)

    def test_refusals(self):
        with self.assertRaises(eb.EstimateError):
            eb.main(str(make(self.root)), "Q", "19200", "0", str(self.out))  # branch differs from selection
        with self.assertRaises(eb.EstimateError):
            eb.main(str(make(self.root / "a", outcome="UNRESOLVED")), "L", "19200", "0", str(self.out))
        with self.assertRaises(eb.EstimateError):
            eb.main(str(make(self.root / "b")), "X", "19200", "0", str(self.out))


if __name__ == "__main__":
    unittest.main(verbosity=2)
