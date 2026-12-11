import unittest

import rchar_formula_v2_draft as draft


class RcharFormulaV2DraftTests(unittest.TestCase):
    def test_descriptor_is_inactive_and_coefficient_is_unset(self):
        value = draft.descriptor()
        self.assertIs(value["formula_activated"], False)
        self.assertEqual(value["coefficient_status"], "UNSET_PENDING_FIRST_A")
        self.assertIsNone(value["record_term_bytes_per_record"])
        self.assertEqual(value["record_budget_binding"], "pre_run_pinned_max_records")
        self.assertEqual(value["calib04_status"], "LOCKED_PENDING_REVIEWED_FORMULA")

    def test_unset_coefficient_fails_closed(self):
        with self.assertRaisesRegex(draft.DraftInactiveError, "UNSET_PENDING_FIRST_A"):
            draft.candidate_rchar_limit_bytes(100, 200, 10)

    def test_current_base_is_exact(self):
        self.assertEqual(
            draft.current_rchar_base_bytes(100, 200),
            4 * (100 + 200) + 512 * (1 << 20),
        )

    def test_synthetic_record_term_is_exact_and_monotone(self):
        low = draft.candidate_rchar_limit_bytes(100, 200, 10, 7)
        high = draft.candidate_rchar_limit_bytes(100, 200, 11, 7)
        self.assertEqual(low, 4 * 300 + 512 * (1 << 20) + 70)
        self.assertEqual(high - low, 7)
        self.assertGreater(high, low)

    def test_candidate_never_reduces_current_base(self):
        base = draft.current_rchar_base_bytes(1, 1)
        candidate = draft.candidate_rchar_limit_bytes(1, 1, 1, 1)
        self.assertGreater(candidate, base)

    def test_invalid_budget_or_coefficient_is_rejected(self):
        invalid = (None, True, False, 0, -1, 1.0, "1")
        for value in invalid:
            with self.subTest(record_budget=value):
                with self.assertRaises(ValueError):
                    draft.candidate_rchar_limit_bytes(100, 200, value, 1)
            with self.subTest(coefficient=value):
                expected = draft.DraftInactiveError if value is None else ValueError
                with self.assertRaises(expected):
                    draft.candidate_rchar_limit_bytes(100, 200, 10, value)

    def test_invalid_shard_or_map_size_is_rejected(self):
        for value in (None, True, 0, -1, 1.5, "1"):
            with self.subTest(shard_bytes=value):
                with self.assertRaises(ValueError):
                    draft.current_rchar_base_bytes(value, 1)
            with self.subTest(map_bytes=value):
                with self.assertRaises(ValueError):
                    draft.physical_read_limit_bytes(1, value)

    def test_physical_read_formula_is_unchanged(self):
        expected = 100 + 200 + 2 * (1 << 30)
        self.assertEqual(draft.physical_read_limit_bytes(100, 200), expected)
        descriptor = draft.descriptor()["physical_read"]
        self.assertIs(descriptor["unchanged"], True)
        self.assertEqual(descriptor["fixed_bytes"], 2 * (1 << 30))

    def test_io_gates_are_unchanged_v11_values(self):
        self.assertEqual(
            draft.IO_GATES,
            {
                "start_io_some_avg60_max": 2.0,
                "start_io_full_avg60_max": 1.0,
                "consecutive_start_samples": 2,
                "hard_io_some_avg60_max": 10.0,
                "hard_io_full_avg60_max": 5.0,
            },
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
