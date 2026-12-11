from __future__ import annotations

import copy
import json
import sys
import unittest
from collections import Counter
from dataclasses import replace
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT))

from action_semantics import (  # noqa: E402
    PAD_ID,
    AgentRecord,
    SemanticError,
    SlotBatch,
    append_external,
    delete_outgoing,
    no_op_roundtrip,
    registered_truncation_swap,
    single_swap,
)
from generate_fixture import build_fixture  # noqa: E402


def load_fixture() -> dict:
    path = ROOT / "fixtures" / "fixture_seed_20261024.json"
    return json.loads(path.read_text(encoding="utf-8"))


def first_k(population: SlotBatch, k: int) -> SlotBatch:
    raw = population.to_dict()
    for field in (
        "ids",
        "occupied",
        "history",
        "history_mask",
        "future",
        "future_mask",
        "static",
    ):
        raw[field] = raw[field][:k]
    return SlotBatch.from_dict(raw)


class FixtureAndValidationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.fixture = load_fixture()
        self.population = SlotBatch.from_dict(self.fixture["population"])

    def test_deterministic_fixture_same_seed(self) -> None:
        """The fixed seed generates byte-equivalent logical fixtures."""
        self.assertEqual(build_fixture(20261024), build_fixture(20261024))
        self.assertEqual(build_fixture(20261024), self.fixture)

    def test_no_op_roundtrip_is_exact(self) -> None:
        """A no-op serialization roundtrip preserves every value exactly."""
        clone = no_op_roundtrip(self.population)
        self.assertEqual(clone, self.population)
        self.assertEqual(clone.to_dict(), self.population.to_dict())

    def test_duplicate_occupied_ids_rejected(self) -> None:
        """Duplicate real IDs are never accepted."""
        raw = self.population.to_dict()
        raw["ids"][1] = raw["ids"][0]
        with self.assertRaisesRegex(SemanticError, "unique"):
            SlotBatch.from_dict(raw)

    def test_schema_leading_axis_mismatch_rejected(self) -> None:
        """All representative arrays must have the same explicit agent axis."""
        raw = self.population.to_dict()
        raw["future"] = raw["future"][:-1]
        with self.assertRaisesRegex(SemanticError, "agent axis"):
            SlotBatch.from_dict(raw)

    def test_nontrailing_padding_rejected(self) -> None:
        """Occupied members cannot appear after a padding slot."""
        raw = self.population.to_dict()
        raw["ids"][1] = PAD_ID
        raw["occupied"][1] = False
        raw["history"][1] = [[0, 0, 0] for _ in range(4)]
        raw["history_mask"][1] = [False] * 4
        raw["future"][1] = [[0, 0] for _ in range(3)]
        raw["future_mask"][1] = [False] * 3
        raw["static"][1] = [0, 0, 0]
        with self.assertRaisesRegex(SemanticError, "compact prefix"):
            SlotBatch.from_dict(raw)


class PrimitiveSwapTests(unittest.TestCase):
    def setUp(self) -> None:
        self.fixture = load_fixture()
        self.population = SlotBatch.from_dict(self.fixture["population"])
        self.s0 = first_k(self.population, 4)
        self.incoming = self.population.record("delta")

    def test_full_k_swap_identity_multiset_order_and_ego(self) -> None:
        """Full-K swap deletes, compacts, appends, and tracks the moved ego ID."""
        result = single_swap(self.s0, "alpha", self.incoming)
        self.assertEqual(result.ids, ("zero_real", "ego", "gamma", "delta"))
        expected = Counter(self.s0.ids)
        expected.subtract(["alpha"])
        expected.update(["delta"])
        self.assertEqual(Counter(result.ids), +expected)
        self.assertNotIn("alpha", result.ids)
        self.assertIn("ego", result.ids)
        self.assertEqual(result.ego_index, 1)
        self.assertEqual(result.slot_count, 4)
        self.assertEqual(result.active_count, 4)

    def test_all_per_agent_fields_and_masks_move_together(self) -> None:
        """History, future, masks, and static values retain ID alignment."""
        result = single_swap(self.s0, "alpha", self.incoming)
        for agent_id in result.ids:
            with self.subTest(agent_id=agent_id):
                self.assertEqual(result.record(agent_id), self.population.record(agent_id))

    def test_tied_values_do_not_trigger_resort(self) -> None:
        """A tied static score does not change delete/append order."""
        self.assertEqual(self.s0.record("alpha").static[1], self.s0.record("gamma").static[1])
        result = single_swap(self.s0, "alpha", self.incoming)
        self.assertEqual(result.ids, ("zero_real", "ego", "gamma", "delta"))

    def test_ego_deletion_rejected(self) -> None:
        """The protected ego cannot be selected as outgoing."""
        with self.assertRaisesRegex(SemanticError, "ego"):
            single_swap(self.s0, "ego", self.incoming)

    def test_fully_masked_zero_real_is_eligible_outgoing(self) -> None:
        """An occupied all-zero/all-masked real member can be removed."""
        zero = self.s0.record("zero_real")
        self.assertFalse(any(zero.history_mask))
        self.assertFalse(any(zero.future_mask))
        self.assertTrue(all(v == 0 for row in zero.history for v in row))
        result = single_swap(self.s0, "zero_real", self.incoming)
        self.assertEqual(result.ids, ("alpha", "ego", "gamma", "delta"))

    def test_incoming_must_be_external_to_original_s0(self) -> None:
        """The outgoing member cannot be reintroduced as the incoming member."""
        with self.assertRaisesRegex(SemanticError, "external to S0"):
            single_swap(self.s0, "alpha", self.s0.record("alpha"))

    def test_invalid_outgoing_rejected(self) -> None:
        """A missing ID is not a legal outgoing member."""
        with self.assertRaisesRegex(SemanticError, "not occupied"):
            single_swap(self.s0, "not_present", self.incoming)

    def test_padding_cannot_be_selected_or_received(self) -> None:
        """PAD_ID is neither an outgoing candidate nor a valid incoming ID."""
        padded = delete_outgoing(self.s0, "alpha")
        with self.assertRaisesRegex(SemanticError, "padding cannot"):
            delete_outgoing(padded, PAD_ID)
        pad_shaped = AgentRecord(
            agent_id=PAD_ID,
            history=self.incoming.history,
            history_mask=self.incoming.history_mask,
            future=self.incoming.future,
            future_mask=self.incoming.future_mask,
            static=self.incoming.static,
        )
        with self.assertRaisesRegex(SemanticError, "non-padding"):
            append_external(padded, pad_shaped)

    def test_incoming_schema_mismatch_rejected(self) -> None:
        """Incoming arrays with a wrong feature width are rejected."""
        bad = replace(self.incoming, history=tuple(row[:-1] for row in self.incoming.history))
        with self.assertRaisesRegex(SemanticError, "history shape"):
            single_swap(self.s0, "alpha", bad)


class PaddedPrimitiveTests(unittest.TestCase):
    def setUp(self) -> None:
        population = SlotBatch.from_dict(load_fixture()["population"])
        self.population = population
        self.s0 = first_k(population, 4)
        self.padded = delete_outgoing(self.s0, "alpha")

    def test_delete_compacts_and_zero_pads_tail(self) -> None:
        """Deletion keeps relative order and creates one canonical trailing pad."""
        result = self.padded
        self.assertEqual(result.ids, ("zero_real", "ego", "gamma", PAD_ID))
        self.assertEqual(result.occupied, (True, True, True, False))
        self.assertEqual(result.ego_index, 1)
        self.assertTrue(all(v == 0 for row in result.history[-1] for v in row))
        self.assertFalse(any(result.history_mask[-1]))
        self.assertTrue(all(v == 0 for row in result.future[-1] for v in row))
        self.assertFalse(any(result.future_mask[-1]))
        self.assertTrue(all(v == 0 for v in result.static[-1]))

    def test_primitive_swap_is_legal_for_padded_n_less_than_k(self) -> None:
        """Primitive swap may operate on padded slots while retaining active N and K."""
        result = single_swap(self.padded, "gamma", self.population.record("delta"))
        self.assertEqual(result.ids, ("zero_real", "ego", "delta", PAD_ID))
        self.assertEqual(result.slot_count, 4)
        self.assertEqual(result.active_count, 3)

    def test_occupied_zero_values_are_not_padding(self) -> None:
        """K/occupancy uses explicit flags and IDs, never a numeric zero sentinel."""
        self.assertEqual(self.padded.ids[0], "zero_real")
        self.assertTrue(self.padded.occupied[0])
        self.assertEqual(self.padded.ids[-1], PAD_ID)
        self.assertFalse(self.padded.occupied[-1])

    def test_append_is_last_occupied_and_full_append_rejected(self) -> None:
        """Append fills only the trailing free slot and refuses a full batch."""
        filled = append_external(self.padded, self.population.record("delta"))
        self.assertEqual(filled.ids[-1], "delta")
        with self.assertRaisesRegex(SemanticError, "no free slot"):
            append_external(filled, self.population.record("epsilon"))


class RegisteredPopulationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.fixture = load_fixture()
        self.population = SlotBatch.from_dict(self.fixture["population"])

    def test_registered_swap_applies_only_with_active_n_greater_than_k(self) -> None:
        """The registered population operation uses truncation N>K and external suffix."""
        case = self.fixture["registered_case"]
        result = registered_truncation_swap(
            self.population,
            case["slot_count"],
            case["outgoing_id"],
            case["incoming_id"],
        )
        self.assertEqual(list(result.ids), case["expected_ids"])
        self.assertEqual(result.ego_index, case["expected_ego_index"])
        self.assertEqual(result.record("delta"), self.population.record("delta"))

    def test_registered_swap_rejects_n_less_than_or_equal_to_k(self) -> None:
        """A padded/non-truncation population is not mislabeled as a registered swap."""
        small_population = first_k(self.population, 4)
        with self.assertRaisesRegex(SemanticError, "active N > K"):
            registered_truncation_swap(small_population, 4, "alpha", "delta")
        padded_n_less_than_k = delete_outgoing(small_population, "alpha")
        with self.assertRaisesRegex(SemanticError, "active N > K"):
            registered_truncation_swap(padded_n_less_than_k, 4, "zero_real", "delta")

    def test_registered_incoming_must_be_in_external_population_suffix(self) -> None:
        """Registered incoming must exist after S0, not merely be an arbitrary ID."""
        with self.assertRaisesRegex(SemanticError, "active external"):
            registered_truncation_swap(self.population, 4, "alpha", "outside")
        with self.assertRaisesRegex(SemanticError, "external to S0"):
            registered_truncation_swap(self.population, 4, "alpha", "gamma")


if __name__ == "__main__":
    unittest.main()

