#!/usr/bin/env python3

import csv
import tempfile
import unittest
from pathlib import Path

from seven_a_tools import load_windows, summarize, throughput_sample


class SevenATests(unittest.TestCase):
    def make_csv(self, path: Path) -> None:
        fields = ["model", "window_id", "vehicle_day", "recording_id", "city", "split", "eligible", "N", "exclusion_reason"]
        rows = []
        for model, k in (("wayformer", 31), ("autobot", 14)):
            for i in range(12):
                rows.append({
                    "model": model, "window_id": f"{model}-w{i:02d}", "vehicle_day": f"d{i // 2}",
                    "recording_id": f"r{i // 2}", "city": "x", "split": "development_v2_full",
                    "eligible": "true", "N": str(k - 1 + i), "exclusion_reason": "",
                })
            rows.append({
                "model": model, "window_id": f"{model}-bad", "vehicle_day": "bad", "recording_id": "bad",
                "city": "x", "split": "development_v2_full", "eligible": "false", "N": str(k + 100),
                "exclusion_reason": "missing_future",
            })
        with path.open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
            writer.writeheader(); writer.writerows(rows)

    def test_action_formula_and_ineligible(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "windows.csv"
            self.make_csv(path)
            rows = load_windows(path)
            wf = [r for r in rows if r["model"] == "wayformer"]
            self.assertEqual(wf[0]["A"], 0)       # N=30<K
            self.assertEqual(wf[1]["A"], 0)       # N=31=K
            self.assertEqual(wf[2]["A"], 31)      # N=32
            self.assertEqual(wf[-1]["A"], 0)      # ineligible never creates actions
            self.assertFalse(wf[-1]["legal_swap"])

    def test_sample_is_deterministic_and_stratified(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "windows.csv"
            self.make_csv(path)
            rows = [r for r in load_windows(path) if r["model"] == "autobot"]
            a = throughput_sample(rows)
            b = throughput_sample(rows)
            self.assertEqual(a, b)
            self.assertEqual({r["stratum"] for r in a}, {0, 1, 2, 3})
            self.assertEqual(len({r["window_id"] for r in a}), len(a))
            self.assertTrue(all(r["A"] == r["K"] * r["L"] for r in a))
            sizes = [sum(r["stratum"] == s for r in a) for s in range(4)]
            self.assertEqual(sizes, [3, 3, 2, 2])

    def test_summary_counts_days_not_recordings(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "windows.csv"
            self.make_csv(path)
            report = summarize(load_windows(path))
            self.assertEqual(report["wayformer"]["vehicle_days_eligible"], 6)
            self.assertEqual(report["wayformer"]["windows_legal_swap"], 10)
            self.assertEqual(report["wayformer"]["ineligible_reasons"], {"missing_future": 1})


if __name__ == "__main__":
    unittest.main(verbosity=2)
