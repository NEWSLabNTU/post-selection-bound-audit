from __future__ import annotations

import csv
import hashlib
import json
import unittest
from pathlib import Path

import rchar_formula_v3_candidate as candidate


HERE = Path(__file__).resolve().parent


def workspace_root():
    for parent in HERE.parents:
        if (parent / "aris-handoff").is_dir():
            return parent
    raise RuntimeError("workspace root not found")


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


class RcharFormulaV3CandidateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = workspace_root()
        cls.input = json.loads((HERE / "RCHAR_SEVEN_POINT_COEFFICIENT_INPUT_V1.json")
                               .read_text(encoding="utf-8"))
        cls.points = cls.input["points"]

    def test_source_csv_and_all_request_pins_are_exact(self):
        source = self.input["source_points_csv"]
        source_path = self.root / source["path"]
        self.assertEqual(sha(source_path), source["sha256"])
        with source_path.open("r", encoding="utf-8", newline="") as handle:
            csv_rows = {row["parent_log"]: row for row in csv.DictReader(handle)}
        self.assertEqual(len(csv_rows), 7)
        for point in self.points:
            row = csv_rows[point["parent_log"]]
            for name in ("records", "rchar", "shard_bytes", "map_bytes"):
                self.assertEqual(int(row[name]), point[name])
            self.assertEqual(row["role"], point["role"])
            request_path = self.root / point["request"]["path"]
            self.assertEqual(sha(request_path), point["request"]["sha256"])
            request = json.loads(request_path.read_text(encoding="utf-8"))
            self.assertEqual(request["parent_logs"], [point["parent_log"]])
            self.assertEqual(request["max_records"], point["max_records"])

    def test_exact_rule_derives_twelve_mib(self):
        self.assertEqual(candidate.derive_empirical_coefficient(self.points), 12 << 20)
        self.assertEqual(candidate.RECORD_TERM_BYTES_PER_MAX_RECORD, 12 << 20)

    def test_each_observation_is_below_record_term_and_candidate_limit(self):
        for point in self.points:
            with self.subTest(parent=point["parent_log"]):
                self.assertLessEqual(
                    point["rchar"],
                    candidate.RECORD_TERM_BYTES_PER_MAX_RECORD * point["records"],
                )
                self.assertGreaterEqual(point["max_records"], point["records"])
                limit = candidate.candidate_rchar_limit_bytes(
                    point["shard_bytes"], point["map_bytes"], point["max_records"])
                self.assertGreater(limit, point["rchar"])

    def test_candidate_is_base_plus_exact_max_records_term(self):
        self.assertEqual(
            candidate.candidate_rchar_limit_bytes(100, 200, 3),
            4 * 300 + 512 * (1 << 20) + 3 * 12 * (1 << 20),
        )
        self.assertEqual(
            candidate.candidate_rchar_limit_bytes(100, 200, 4)
            - candidate.candidate_rchar_limit_bytes(100, 200, 3),
            12 << 20,
        )

    def test_physical_read_and_io_gates_are_unchanged(self):
        self.assertEqual(candidate.physical_read_limit_bytes(100, 200),
                         100 + 200 + 2 * (1 << 30))
        self.assertEqual(candidate.IO_GATES, {
            "start_io_some_avg60_max": 2.0,
            "start_io_full_avg60_max": 1.0,
            "consecutive_start_samples": 2,
            "hard_io_some_avg60_max": 10.0,
            "hard_io_full_avg60_max": 5.0,
        })

    def test_descriptor_cannot_be_mistaken_for_activation(self):
        value = candidate.descriptor()
        self.assertIs(value["formula_activated"], False)
        self.assertEqual(value["activation_status"], "REVIEW_CANDIDATE_NOT_ACTIVATED")
        self.assertIs(value["production_wiring"], False)
        self.assertEqual(value["a_conservativeness"],
                         "HYPOTHESIS_TO_CHECK_AFTER_FIRST_A_NOT_PROVEN")
        self.assertIn("LOCKED", value["calib04_status"])

    def test_strict_positive_non_boolean_inputs(self):
        bad = (None, True, False, 0, -1, 1.5, "1")
        for value in bad:
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    candidate.candidate_rchar_limit_bytes(value, 1, 1)
                with self.assertRaises(ValueError):
                    candidate.candidate_rchar_limit_bytes(1, value, 1)
                with self.assertRaises(ValueError):
                    candidate.candidate_rchar_limit_bytes(1, 1, value)

    def test_derivation_rejects_wrong_point_count_and_bad_values(self):
        with self.assertRaises(ValueError):
            candidate.derive_empirical_coefficient(self.points[:6])
        bad = [dict(row) for row in self.points]
        bad[0]["records"] = True
        with self.assertRaises(ValueError):
            candidate.derive_empirical_coefficient(bad)


if __name__ == "__main__":
    unittest.main(verbosity=2)
