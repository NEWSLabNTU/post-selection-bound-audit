"""Independent hand fixtures plus fixed-seed exhaustive-small-ledger properties."""
from copy import deepcopy
from fractions import Fraction as Q
import json
from pathlib import Path
import random
import unittest

import estimands as e


ROOT = Path(__file__).resolve().parents[1]
FIXTURE = json.loads((ROOT / "fixtures/handcomputed.json").read_text())
CONFIG = json.loads((ROOT / "RUN_CONFIG.json").read_text())
PROPERTY_SEED = CONFIG["fixed_seed"]
PROPERTY_LEDGERS = CONFIG["property_ledgers"]
PROPERTY_BATCH_SIZE = CONFIG["aggregate_batch_size"]


def small_window(gate=1, swaps=None, deletions=None, selected=None, wid="small"):
    if swaps is None:
        swaps = [("A", "x", -3)]
    if deletions is None:
        deletions = [("A", -2)]
    if selected is None and swaps:
        selected = swaps[0][:2]
    return {
        "id": wid, "unit": "abstract_utility", "gate": gate,
        "deletions": [{"outgoing": o, "gain": str(d)} for o, d in deletions],
        "swaps": [{"outgoing": o, "incoming": i, "gain": str(s)} for o, i, s in swaps],
        "selected": {"outgoing": selected[0], "incoming": selected[1]} if selected else None,
    }


class ReferenceTests(unittest.TestCase):
    def assertExpectedSubset(self, actual, expected):
        for key, value in expected.items():
            if isinstance(value, dict):
                self.assertExpectedSubset(actual[key], value)
            else:
                self.assertEqual(actual[key], Q(value), key)

    def assertIdentities(self, result):
        c = result.get("components", result.get("zero_extended"))
        self.assertEqual(c["utility"], c["deletion"] + c["fill"])
        self.assertEqual(c["excess"], c["utility"] - c["matched_random"])
        self.assertEqual(c["excess"], c["deletion_selection"] + c["outgoing_fill_selection"] + c["fill_excess"])
        self.assertLessEqual(c["utility"], result["oracles"]["swap"])
        self.assertLessEqual(c["fill"], result["oracles"]["row_fill"])
        self.assertLessEqual(c["deletion"], result["oracles"]["fixed_gate_deletion"])

    def test_handcomputed_all_policies_and_unequal_weights(self):
        w1, w2 = FIXTURE["windows"]
        cases = [(e.analyze_window(w1), "w1"), (e.analyze_window(w2), "w2_historical"),
                 (e.analyze_window(w2, "forced"), "w2_forced")]
        cases += [(e.aggregate([w1, w2], FIXTURE["weights"], p), "aggregate_" + p)
                  for p in ("historical", "random", "forced")]
        for result, name in cases:
            with self.subTest(case=name):
                self.assertExpectedSubset(result, FIXTURE["expected"][name])
                self.assertIdentities(result)

    def test_uniform_pairs_not_uniform_outgoing(self):
        w = deepcopy(FIXTURE["windows"][0])
        default = e.analyze_window(w)
        self.assertEqual(list(default["joint_probabilities"].values()), [Q(1, 3)] * 3)
        w["joint_probabilities"] = [dict(outgoing=s["outgoing"], incoming=s["incoming"], probability=p)
                                      for s, p in zip(w["swaps"], ["1/4", "1/4", "1/2"])]
        alternate = e.analyze_window(w)
        self.assertEqual(alternate["random_reference"], Q(5, 2))
        self.assertEqual(default["random_reference"], 2)
        self.assertEqual(alternate["components"]["excess"], Q(1, 2))
        self.assertIdentities(default)
        self.assertIdentities(alternate)
        mixed_sum = sum(alternate["components"][k] for k in
                        ("deletion_selection", "outgoing_fill_selection", "fill_excess"))
        self.assertEqual(default["components"]["excess"] - mixed_sum, Q(1, 2))

    def test_explicit_joint_nonuniform_conditional(self):
        w = deepcopy(FIXTURE["windows"][0])
        w["joint_probabilities"] = [dict(outgoing=s["outgoing"], incoming=s["incoming"], probability=p)
                                      for s, p in zip(w["swaps"], ["1/2", "1/6", "1/3"])]
        result = e.analyze_window(w)
        self.assertEqual(result["row_mean_fill"]["A"], -3)
        self.assertEqual(result["random_reference"], Q(8, 3))
        self.assertEqual(result["components"]["excess"], Q(1, 3))
        self.assertEqual(result["components"]["fill_excess"], 1)
        self.assertIdentities(result)

    def test_negative_fill_positive_fill_excess(self):
        result = e.analyze_window(FIXTURE["windows"][0])
        self.assertEqual(result["components"]["fill"], -2)
        self.assertEqual(result["components"]["fill_excess"], 2)

    def test_all_abstain_and_zero_action_undefined(self):
        windows = deepcopy(FIXTURE["windows"])
        for w in windows:
            w["gate"] = 0
            w["selected"] = None
        result = e.aggregate(windows, [1, 3])
        self.assertEqual(result["action_rate"], 0)
        self.assertTrue(all(v == 0 for v in result["zero_extended"].values()))
        self.assertTrue(all(v is None for v in result["action_conditional"].values()))
        # Unrestricted swap oracle may be positive on historical abstention windows.
        self.assertEqual(result["oracles"]["swap"], 1)

    def test_no_actions_forces_zero_without_conditional_construction(self):
        w = small_window(gate=1, swaps=[], deletions=[("unused", 99)])
        for p in ("historical", "forced", "random"):
            result = e.analyze_window(w, p)
            self.assertEqual(result["effective_gate"], 0)
            self.assertEqual(result["random_reference"], 0)
            self.assertTrue(all(v == 0 for v in result["components"].values()))
            self.assertTrue(all(v == 0 for v in result["oracles"].values()))
            self.assertTrue(all(v is None for v in e.aggregate([w], [7], p)["action_conditional"].values()))
        w["joint_probabilities"] = []
        self.assertEqual(e.analyze_window(w)["random_reference"], 0)

    def test_singleton_row_and_negative_oracles_without_noop(self):
        result = e.analyze_window(small_window())
        self.assertEqual(result["components"]["fill_excess"], 0)
        self.assertEqual(result["oracles"], {"swap": 0, "row_fill": -1, "fixed_gate_deletion": -2})
        self.assertIdentities(result)

    def test_component_oracles_must_not_be_summed(self):
        w = small_window(swaps=[("A", "x", 11), ("B", "y", 9)],
                         deletions=[("A", 10), ("B", 0)], selected=("B", "y"))
        result = e.analyze_window(w)
        self.assertEqual(result["oracles"]["swap"], 11)
        self.assertEqual(result["oracles"]["row_fill"] + result["oracles"]["fixed_gate_deletion"], 19)

    def test_gate_correlation_requires_mean_of_gate_times_R(self):
        result = e.aggregate(FIXTURE["windows"], [1, 3])
        self.assertEqual(result["zero_extended"]["matched_random"], Q(1, 2))
        self.assertEqual(result["action_rate"] * result["random_reference_mean"], Q(-15, 16))
        self.assertNotEqual(result["zero_extended"]["matched_random"],
                            result["action_rate"] * result["random_reference_mean"])

    def test_random_policy_uses_exact_expectation_not_historical_choice(self):
        w = deepcopy(FIXTURE["windows"][1])
        result = e.analyze_window(w, "random")
        self.assertEqual(result["effective_gate"], 1)
        self.assertEqual(result["components"]["utility"], Q(-17, 3))
        self.assertNotEqual(result["components"]["utility"], -6)
        self.assertEqual(result["components"]["excess"], 0)
        self.assertIdentities(result)
        w["selected"] = None
        self.assertEqual(e.analyze_window(w, "random")["components"]["utility"], Q(-17, 3))

    def test_forced_uses_supplied_choice_not_maximum_and_no_mutation(self):
        w = deepcopy(FIXTURE["windows"][1])
        original = deepcopy(w)
        result = e.analyze_window(w, "forced")
        self.assertEqual(result["selected"], ("B", "z"))
        self.assertEqual(result["components"]["utility"], -6)  # Best legal swap is -3.
        self.assertEqual(w, original)
        w["selected"] = None
        with self.assertRaises(e.InputError):
            e.analyze_window(w, "forced")

    def test_explicit_probability_validation(self):
        base = deepcopy(FIXTURE["windows"][0])
        good = [dict(outgoing=s["outgoing"], incoming=s["incoming"], probability="1/3") for s in base["swaps"]]
        invalid = [good[:-1], good + [good[0]], [],
                   [dict(x, probability="1/4") for x in good],
                   [dict(good[0], probability="-1/3"), dict(good[1], probability="2/3"), dict(good[2], probability="2/3")],
                   [dict(good[0], incoming="illegal"), good[1], good[2]],
                   [dict(good[0], probability="NaN"), good[1], good[2]],
                   [dict(good[0], probability=float("inf")), good[1], good[2]]]
        for entries in invalid:
            with self.subTest(entries=entries), self.assertRaises(e.InputError):
                e.analyze_window(dict(base, joint_probabilities=entries))

    def test_zero_probability_rows_undefined_only_if_needed(self):
        w = deepcopy(FIXTURE["windows"][0])
        w["joint_probabilities"] = [dict(outgoing=s["outgoing"], incoming=s["incoming"], probability=p)
                                      for s, p in zip(w["swaps"], ["0", "0", "1"])]
        with self.assertRaises(e.UndefinedConditionalError):
            e.analyze_window(w)
        w["gate"] = 0
        result = e.analyze_window(w)
        self.assertIsNone(result["row_mean_fill"]["A"])
        self.assertTrue(all(v == 0 for v in result["components"].values()))
        with self.assertRaises(e.UndefinedConditionalError):
            e.analyze_window(w, "forced")
        self.assertEqual(e.analyze_window(w, "random")["components"]["utility"], 4)
        w["selected"] = {"outgoing": "B", "incoming": "z"}
        w["gate"] = 1
        self.assertIdentities(e.analyze_window(w))

    def test_zero_probability_individual_pair_can_be_historical_choice(self):
        w = deepcopy(FIXTURE["windows"][0])
        w["joint_probabilities"] = [dict(outgoing=s["outgoing"], incoming=s["incoming"], probability=p)
                                      for s, p in zip(w["swaps"], ["0", "1/2", "1/2"])]
        result = e.analyze_window(w)  # Selected A/x has p=0, but its A row has positive mass.
        self.assertEqual(result["components"]["fill_excess"], 4)
        self.assertIdentities(result)

    def test_selected_invalid_rejected_even_with_gate_zero(self):
        for gate in (0, 1):
            w = small_window(gate=gate)
            w["selected"]["incoming"] = "not_legal"
            with self.assertRaises(e.InputError):
                e.analyze_window(w)
        w = small_window()
        w["selected"] = None
        with self.assertRaises(e.InputError):
            e.analyze_window(w)

    def test_input_validation(self):
        mutations = [dict(gate=True), dict(gate=2), dict(gate=0.0), dict(unit="mm"), dict(extra=1),
                     dict(deletions=[]), dict(swaps="not a list"), dict(id="")]
        for mutation in mutations:
            for policy in ("historical", "forced", "random"):
                with self.subTest(mutation=mutation, policy=policy), self.assertRaises(e.InputError):
                    e.analyze_window(dict(small_window(), **mutation), policy)
        for bad in (True, None, "NaN", "Infinity", "1/0", float("nan"), float("-inf")):
            with self.subTest(number=bad), self.assertRaises(e.InputError):
                e.rational(bad)
        w = small_window()
        w["swaps"].append(deepcopy(w["swaps"][0]))
        with self.assertRaises(e.InputError):
            e.analyze_window(w)
        w = small_window()
        w["deletions"].append(deepcopy(w["deletions"][0]))
        with self.assertRaises(e.InputError):
            e.analyze_window(w)
        with self.assertRaises(e.InputError):
            e.analyze_window(small_window(), "optimize")

    def test_weight_validation_no_inferred_day_hierarchy(self):
        for weights in ([], [1], [0, 0], [-1, 2], [True, 2], [float("nan"), 1], None):
            with self.subTest(weights=weights), self.assertRaises(e.InputError):
                e.aggregate(FIXTURE["windows"], weights)
        with self.assertRaises(e.InputError):
            e.aggregate([], [])
        with self.assertRaises(e.InputError):
            e.aggregate([FIXTURE["windows"][0]] * 2, [1, 1])
        mixed = deepcopy(FIXTURE["windows"])
        mixed[1]["unit"] = "m"
        with self.assertRaises(e.InputError):
            e.aggregate(mixed, [1, 1])
        self.assertEqual(e.aggregate(FIXTURE["windows"], [1, 3]), e.aggregate(FIXTURE["windows"], [7, 21]))
        r = e.aggregate(FIXTURE["windows"], [0, 3])
        self.assertEqual(r["action_rate"], 0)
        self.assertIsNone(r["action_conditional"]["utility"])

    def test_common_weights_preserve_closure_but_mixed_weights_do_not(self):
        same = e.aggregate(FIXTURE["windows"], [1, 3])
        self.assertIdentities(same)
        other = e.aggregate(FIXTURE["windows"], [3, 1])
        mixed = same["zero_extended"]["deletion"] + other["zero_extended"]["fill"]
        self.assertEqual(mixed, Q(-1, 4))
        self.assertNotEqual(same["zero_extended"]["utility"], mixed)

    def test_action_conditional_ratio_uses_common_weighted_denominator(self):
        windows = deepcopy(FIXTURE["windows"])
        windows[1]["gate"] = 1
        windows.append(small_window(gate=0, wid="abstain"))
        r = e.aggregate(windows, [1, 3, 8])
        self.assertEqual(r["zero_extended"]["utility"], Q(-5, 4))
        self.assertEqual(r["action_rate"], Q(1, 3))
        self.assertEqual(r["action_conditional"]["utility"], Q(-15, 4))
        self.assertNotEqual(r["action_conditional"]["utility"], Q(3 - 6, 2))
        a = [Q(1, 4), Q(3, 4)]
        numerator, denominator = [2, 9], [1, 3]
        ratio_of_means = sum(w * n for w, n in zip(a, numerator)) / sum(w * d for w, d in zip(a, denominator))
        mean_of_ratios = sum(w * Q(n, d) for w, n, d in zip(a, numerator, denominator))
        self.assertEqual(ratio_of_means, Q(29, 10))
        self.assertEqual(mean_of_ratios, Q(11, 4))
        self.assertNotEqual(ratio_of_means, mean_of_ratios)

    def test_toy_day_equal_helper_is_not_production_hierarchy(self):
        toy = e.day_equal_window_equal(["d1", "d1", "d1", "d2"])
        self.assertEqual(toy, [Q(1, 6), Q(1, 6), Q(1, 6), Q(1, 2)])
        values = [0, 0, 12, 0]
        self.assertEqual(sum(a * x for a, x in zip(toy, values)), 2)
        alternate = [Q(1, 8), Q(1, 8), Q(1, 4), Q(1, 2)]
        self.assertEqual(sum(a * x for a, x in zip(alternate, values)), 3)
        self.assertEqual(sum(toy[:3]), sum(alternate[:3]))
        for invalid in ([], None, [1], [""]):
            with self.assertRaises(e.InputError):
                e.day_equal_window_equal(invalid)

    def test_exact_numbers_and_explicit_meter_display_scaling(self):
        self.assertEqual(e.rational("0.001"), Q(1, 1000))
        self.assertEqual(e.rational(0.1), Q(1, 10))
        w = small_window(swaps=[("A", "x", "0.001")], deletions=[("A", "0.0004")])
        w["unit"] = "m"
        result = e.analyze_window(w)
        self.assertEqual(1000 * result["components"]["utility"], 1)  # Explicit m -> mm display.
        self.assertEqual(e.jsonable({"x": Q(1, 3), "undefined": None}), {"x": "1/3", "undefined": None})

    def test_fixed_seed_6000_independent_small_ledgers(self):
        self.assertEqual(PROPERTY_LEDGERS % PROPERTY_BATCH_SIZE, 0)
        rng = random.Random(PROPERTY_SEED)
        batch, expected_batch, weights = [], [], []
        for index in range(PROPERTY_LEDGERS):
            deletions, swaps = [], []
            for row in range(rng.randrange(5)):
                o = f"o{row}"
                deletions.append((o, Q(rng.randrange(-24, 25), 4)))
                for incoming in range(rng.randrange(1, 5)):
                    swaps.append((o, f"i{incoming}", Q(rng.randrange(-40, 41), 4)))
            deletions.append(("outside_swap_projection", 1000))
            requested_gate = rng.randrange(2)
            selected = rng.choice(swaps)[:2] if swaps else None
            w = small_window(requested_gate, swaps, deletions, selected, f"ledger_{index}")
            masses = [rng.randrange(1, 8) for _ in swaps] if index % 2 else [1] * len(swaps)
            p = [Q(m, sum(masses)) for m in masses]
            if index % 2:
                w["joint_probabilities"] = [dict(outgoing=o, incoming=i, probability=str(prob))
                                              for (o, i, _), prob in zip(swaps, p)]
            # Independent explicit enumeration: does not call implementation helpers.
            d = dict(deletions)
            gate = requested_gate if swaps else 0
            R = sum((prob * s for (_, _, s), prob in zip(swaps, p)), Q(0))
            ED = sum((prob * d[o] for (o, _, _), prob in zip(swaps, p)), Q(0))
            EF = sum((prob * (s - d[o]) for (o, _, s), prob in zip(swaps, p)), Q(0))
            U = next((s for o, i, s in swaps if (o, i) == selected), Q(0)) if gate else Q(0)
            selected_del = d[selected[0]] if gate else Q(0)
            selected_fill = U - selected_del
            if gate:
                row_entries = [(prob, s - d[o]) for (o, _, s), prob in zip(swaps, p) if o == selected[0]]
                row_mean = sum(prob * f for prob, f in row_entries) / sum(prob for prob, _ in row_entries)
            else:
                row_mean = Q(0)
            expected = dict(utility=U, deletion=selected_del, fill=selected_fill,
                            matched_random=gate * R, excess=U - gate * R,
                            deletion_selection=selected_del - gate * ED,
                            outgoing_fill_selection=gate * (row_mean - EF),
                            fill_excess=selected_fill - gate * row_mean)
            oracle = {
                "swap": max([Q(0)] + [s for _, _, s in swaps]),
                "row_fill": max(s - d[o] for o, _, s in swaps if o == selected[0]) if gate else Q(0),
                "fixed_gate_deletion": max(d[o] for o, _, _ in swaps) if gate else Q(0),
            }
            result = e.analyze_window(w)
            self.assertEqual(result["components"], expected, index)
            self.assertEqual(result["oracles"], oracle, index)
            self.assertEqual(result["random_reference"], R, index)
            self.assertIdentities(result)
            random_result = e.analyze_window(w, "random")
            self.assertEqual(random_result["components"]["utility"], R, index)
            self.assertEqual(random_result["components"]["deletion"], ED, index)
            self.assertEqual(random_result["components"]["fill"], EF, index)
            self.assertEqual(random_result["components"]["excess"], 0, index)
            self.assertIdentities(random_result)
            forced = e.analyze_window(w, "forced")
            self.assertEqual(forced["effective_gate"], int(bool(swaps)), index)
            if swaps:
                selected_swap = next(s for o, i, s in swaps if (o, i) == selected)
                self.assertEqual(forced["components"]["utility"], selected_swap, index)
            self.assertIdentities(forced)
            batch.append(w)
            expected_batch.append((gate, expected, oracle))
            weights.append(rng.randrange(10))
            if len(batch) == PROPERTY_BATCH_SIZE:
                if sum(weights) == 0:
                    weights[0] = 1
                aggregate = e.aggregate(batch, weights)
                total = sum(weights)
                action = sum(Q(a, total) * g for a, (g, _, _) in zip(weights, expected_batch))
                self.assertEqual(aggregate["action_rate"], action)
                for key in e.COMPONENTS:
                    val = sum(Q(a, total) * c[key] for a, (_, c, _) in zip(weights, expected_batch))
                    self.assertEqual(aggregate["zero_extended"][key], val)
                    self.assertEqual(aggregate["action_conditional"][key], val / action if action else None)
                for key in e.ORACLES:
                    val = sum(Q(a, total) * oracle[key] for a, (_, _, oracle) in zip(weights, expected_batch))
                    self.assertEqual(aggregate["oracles"][key], val)
                self.assertIdentities(aggregate)
                batch, expected_batch, weights = [], [], []


if __name__ == "__main__":
    unittest.main(verbosity=2)
