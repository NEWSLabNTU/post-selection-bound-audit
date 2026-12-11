"""Independent contract tests for the real pretraining stat_inference candidate.

No candidate source is copied or modified.  The module is imported directly
from its recorded absolute path.
"""

from __future__ import annotations

import importlib.util
import sys
import unittest
from pathlib import Path


CANDIDATE = Path(
    r"D:\Codex\NewsLab RTX5090\数据集\pretraining_readiness_2026-10-21\code\stat_inference.py"
)
SPEC = importlib.util.spec_from_file_location("real_candidate_stat_inference", CANDIDATE)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError(f"cannot import candidate: {CANDIDATE}")
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


def row(day, recording, window, *, s0, bstar, seeds, eligible="true"):
    return {
        "model": "wayformer",
        "city": "fixture-city",
        "vehicle_day": day,
        "recording_id": recording,
        "window_id": window,
        "eligible": eligible,
        "loss_s0": str(s0),
        "loss_bstar": str(bstar),
        "loss_policy_seed_20261006": str(seeds[0]),
        "loss_policy_seed_20261007": str(seeds[1]),
        "loss_policy_seed_20261008": str(seeds[2]),
    }


def effect(output, comparison, day):
    return next(
        item
        for item in output
        if item["comparison"] == comparison and item["vehicle_day"] == day
    )


class RealCandidateAggregationContracts(unittest.TestCase):
    def test_three_seed_losses_are_averaged_not_best_seed_selected(self):
        # mean policy loss=(9+3+6)/3=6, hence U against S0 is 10-6=4.
        # Selecting the best seed would incorrectly produce 10-3=7.
        output = MODULE.aggregate_window_rows(
            [row("d-seed", "r1", "w1", s0=10, bstar=8, seeds=(9, 3, 6))]
        )
        self.assertAlmostEqual(effect(output, "S0", "d-seed")["D"], 4.0)
        self.assertNotAlmostEqual(effect(output, "S0", "d-seed")["D"], 7.0)

    def test_window_to_recording_then_equal_recording_day_weight(self):
        # Recording A has three window gains 1,3,5 => recording gain 3.
        # Recording B has one window gain 9 => recording gain 9.
        # Equal-recording day gain=(3+9)/2=6, not window-pooled 4.5.
        rows = [
            row("d-weight", "rA", "a1", s0=10, bstar=10, seeds=(9, 9, 9)),
            row("d-weight", "rA", "a2", s0=10, bstar=10, seeds=(7, 7, 7)),
            row("d-weight", "rA", "a3", s0=10, bstar=10, seeds=(5, 5, 5)),
            row("d-weight", "rB", "b1", s0=10, bstar=10, seeds=(1, 1, 1)),
        ]
        output = MODULE.aggregate_window_rows(rows)
        result = effect(output, "S0", "d-weight")
        self.assertAlmostEqual(result["D"], 6.0)
        self.assertNotAlmostEqual(result["D"], 4.5)
        self.assertAlmostEqual(result["B"], 10.0)

    def test_structural_no_action_zero_is_observed_but_no_eligible_day_is_absent(self):
        # The interface can express a supervised-eligible structural no-action
        # row only when the producer supplies finite equal baseline/policy loss.
        zero_output = MODULE.aggregate_window_rows(
            [row("d-zero", "r0", "w0", s0=4, bstar=4, seeds=(4, 4, 4))]
        )
        self.assertAlmostEqual(effect(zero_output, "S0", "d-zero")["D"], 0.0)
        self.assertAlmostEqual(effect(zero_output, "Bstar", "d-zero")["D"], 0.0)

        # An entire day with no eligible window contributes no output row;
        # downstream code must retain this as NA/absent, not synthesize zero.
        na_output = MODULE.aggregate_window_rows(
            [row("d-na", "rN", "wN", s0=4, bstar=4, seeds=(4, 4, 4), eligible="false")]
        )
        self.assertEqual(na_output, [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
