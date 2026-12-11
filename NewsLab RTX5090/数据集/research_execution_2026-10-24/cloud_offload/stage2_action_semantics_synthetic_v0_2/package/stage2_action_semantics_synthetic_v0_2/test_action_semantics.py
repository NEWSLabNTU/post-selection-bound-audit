"""Focused unit tests; the 2,000-window run is performed by run_validation.py."""

import unittest

from action_semantics import Action, InvalidAction, enumerate_actions, swap_object
from fixture_generator import make_example_case
from run_validation import Tracker, check_action, check_roundtrip, targeted_properties


class ActionSemanticsTests(unittest.TestCase):
    def test_targeted_properties(self) -> None:
        tracker = Tracker()
        details = targeted_properties(tracker)
        self.assertGreaterEqual(len(details["invalid_cases"]), 10)
        self.assertTrue(all(count >= 0 for count in tracker.checks.values()))

    def test_roundtrip_and_every_example_action(self) -> None:
        case = make_example_case()
        tracker = Tracker()
        check_roundtrip(tracker, case.window)
        actions = enumerate_actions(case.window, case.candidates)
        self.assertEqual(4, sum(action.kind == "delete" for action in actions))
        self.assertEqual(8, sum(action.kind == "swap" for action in actions))
        for action in actions:
            check_action(tracker, case, action)

    def test_swap_is_delete_then_append_not_replacement(self) -> None:
        case = make_example_case()
        result = swap_object(case.window, case.candidates, "all_masked", case.candidates[0]["candidate_id"])
        self.assertEqual(
            ["alpha", "ego", "delta", "epsilon", case.candidates[0]["candidate_id"]],
            result.state["slot_ids"],
        )
        with self.assertRaises(InvalidAction):
            swap_object(case.window, case.candidates, "ego", case.candidates[0]["candidate_id"])


if __name__ == "__main__":
    unittest.main()

