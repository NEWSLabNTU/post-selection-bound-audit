from __future__ import annotations

import math
import unittest

from audit_input_contract import ContractError, audit_and_aggregate


def day(name):
    return {"model": "wayformer", "city": "fake-city", "vehicle_day": name}


def window(day_name, recording, window_id, eligible, count, state=None):
    return {
        **day(day_name), "recording_id": recording, "window_id": window_id,
        "supervised_eligible": eligible, "legal_action_count": count,
    }


def result(day_name, recording, window_id, s0, bstar, seeds, policy_id="p1",
           seed_ids=(20261006, 20261007, 20261008), states=("action", "action", "action")):
    return {
        "policy_id": policy_id, **day(day_name), "recording_id": recording, "window_id": window_id,
        "seed_ids": seed_ids,
        "loss_s0": s0, "loss_bstar": bstar,
        "loss_policy_seed_20261006": seeds[0],
        "loss_policy_seed_20261007": seeds[1],
        "loss_policy_seed_20261008": seeds[2],
        "action_state_seed_20261006": states[0],
        "action_state_seed_20261007": states[1],
        "action_state_seed_20261008": states[2],
    }


class AuditInputContractTests(unittest.TestCase):
    def test_complete_calendar_structural_noop_na_and_recording_weight(self):
        roster = [day("d-noop"), day("d-na"), day("d-weight")]
        inventory = [
            window("d-noop", "r0", "w0", True, 0, "structural_noop"),
            window("d-na", "rn", "wn", False, 0, "ineligible"),
            window("d-weight", "rA", "a1", True, 2, "action"),
            window("d-weight", "rA", "a2", True, 2, "action"),
            window("d-weight", "rA", "a3", True, 2, "action"),
            window("d-weight", "rB", "b1", True, 2, "action"),
        ]
        results = [
            result("d-noop", "r0", "w0", 4, 4, (4, 4, 4), states=("structural_noop",) * 3),
            result("d-weight", "rA", "a1", 10, 10, (9, 9, 9)),
            result("d-weight", "rA", "a2", 10, 10, (7, 7, 7)),
            result("d-weight", "rA", "a3", 10, 10, (5, 5, 5)),
            result("d-weight", "rB", "b1", 10, 10, (1, 1, 1)),
        ]
        out = audit_and_aggregate(
            policy_roster=["p1"], day_roster=roster, window_inventory=inventory, result_rows=results,
            inventory_complete=True,
        )
        statuses = {r["vehicle_day"]: r["status"] for r in out["calendar"]}
        self.assertEqual(statuses, {
            "d-na": "NA_NO_ELIGIBLE_WINDOWS", "d-noop": "OBSERVED", "d-weight": "OBSERVED"
        })
        s0 = {(r["vehicle_day"], r["comparison"]): r for r in out["aggregated"]}
        self.assertEqual(s0[("d-noop", "S0")]["D"], 0.0)
        self.assertEqual(s0[("d-weight", "S0")]["D"], 6.0)
        self.assertNotIn(("d-na", "S0"), s0)
        noop = next(r for r in out["window_audit"] if r["window_id"] == "w0")
        self.assertEqual((noop["structural_noop_h"], noop["structural_noop_u"]), (0.0, 0.0))

    def test_incomplete_inventory_is_unknown_not_na(self):
        out = audit_and_aggregate(
            policy_roster=["p1"], day_roster=[day("d1")], window_inventory=[], result_rows=[], inventory_complete=False
        )
        self.assertEqual(out["status"], "INCOMPLETE")
        self.assertEqual(out["calendar"][0]["status"], "UNKNOWN_INCOMPLETE_INVENTORY")
        self.assertEqual(out["aggregated"], [])

    def test_missing_expected_result_is_rejected(self):
        with self.assertRaisesRegex(ContractError, "missing result rows"):
            audit_and_aggregate(
                policy_roster=["p1"], day_roster=[day("d1")],
                window_inventory=[window("d1", "r1", "w1", True, 1, "action")],
                result_rows=[], inventory_complete=True,
            )

    def test_duplicate_and_unknown_identities_are_rejected(self):
        with self.assertRaisesRegex(ContractError, "duplicate day"):
            audit_and_aggregate(policy_roster=["p1"], day_roster=[day("d1"), day("d1")], window_inventory=[], result_rows=[], inventory_complete=True)
        with self.assertRaisesRegex(ContractError, "duplicate window"):
            w = window("d1", "r1", "w1", False, 0, "ineligible")
            audit_and_aggregate(policy_roster=["p1"], day_roster=[day("d1")], window_inventory=[w, dict(w)], result_rows=[], inventory_complete=True)
        with self.assertRaisesRegex(ContractError, "unknown window"):
            audit_and_aggregate(policy_roster=["p1"], day_roster=[day("d1")], window_inventory=[], result_rows=[result("d1", "r1", "ghost", 1, 1, (1, 1, 1))], inventory_complete=True)

    def test_negative_action_count_and_contradictory_state_are_rejected(self):
        with self.assertRaisesRegex(ContractError, "nonnegative integer"):
            audit_and_aggregate(
                policy_roster=["p1"], day_roster=[day("d1")], window_inventory=[window("d1", "r1", "w1", True, -1, "action")],
                result_rows=[], inventory_complete=True,
            )
        with self.assertRaisesRegex(ContractError, "contradict legal_action_count"):
            audit_and_aggregate(
                policy_roster=["p1"], day_roster=[day("d1")], window_inventory=[window("d1", "r1", "w1", True, 0, "action")],
                result_rows=[result("d1", "r1", "w1", 1, 1, (1, 1, 1))], inventory_complete=True,
            )

    def test_missing_mixed_or_nonfinite_losses_are_rejected(self):
        inv = [window("d1", "r1", "w1", True, 1, "action")]
        missing = result("d1", "r1", "w1", 1, 1, (1, 1, 1)); del missing["loss_policy_seed_20261008"]
        with self.assertRaisesRegex(ContractError, "missing fields"):
            audit_and_aggregate(policy_roster=["p1"], day_roster=[day("d1")], window_inventory=inv, result_rows=[missing], inventory_complete=True)
        mixed = result("d1", "r1", "w1", 1, 1, (1, 1, 1)); mixed["loss_policy_seed_999"] = 1
        with self.assertRaisesRegex(ContractError, "registered seeds"):
            audit_and_aggregate(policy_roster=["p1"], day_roster=[day("d1")], window_inventory=inv, result_rows=[mixed], inventory_complete=True)
        bad = result("d1", "r1", "w1", 1, 1, (1, math.inf, 1))
        with self.assertRaisesRegex(ContractError, "non-finite"):
            audit_and_aggregate(policy_roster=["p1"], day_roster=[day("d1")], window_inventory=inv, result_rows=[bad], inventory_complete=True)

    def test_structural_noop_loss_mismatch_is_rejected_exactly(self):
        inv = [window("d1", "r1", "w1", True, 0, "structural_noop")]
        with self.assertRaisesRegex(ContractError, "identical finite losses"):
            audit_and_aggregate(
                policy_roster=["p1"], day_roster=[day("d1")], window_inventory=inv,
                result_rows=[result("d1", "r1", "w1", 2, 2, (2, 2, 2.0000000001), states=("structural_noop",) * 3)],
                inventory_complete=True,
            )

    def test_legal_action_policy_abstain_has_zero_u_without_forcing_zero_h(self):
        inv = [window("d1", "r1", "w1", True, 3, "policy_abstain")]
        out = audit_and_aggregate(
            policy_roster=["p1"], day_roster=[day("d1")], window_inventory=inv,
            result_rows=[result("d1", "r1", "w1", 5, 4, (5, 5, 5), states=("voluntary_abstain",) * 3)], inventory_complete=True,
        )
        s0 = next(r for r in out["aggregated"] if r["comparison"] == "S0")
        self.assertEqual(s0["D"], 0.0)
        audit = out["window_audit"][0]
        self.assertEqual(audit["policy_abstain_u"], 0.0)
        self.assertEqual(audit["headroom_constraint"], "UNCONSTRAINED_CAN_BE_POSITIVE")
        self.assertNotIn("structural_noop_h", audit)

    def test_missing_one_policy_row_is_incomplete_not_inner_joined_away(self):
        inv = [window("d1", "r1", "w1", True, 2, "action")]
        with self.assertRaisesRegex(ContractError, "missing result rows"):
            audit_and_aggregate(
                policy_roster=["p1", "p2"], day_roster=[day("d1")], window_inventory=inv,
                result_rows=[result("d1", "r1", "w1", 5, 5, (4, 4, 4), policy_id="p1")],
                inventory_complete=True,
            )

    def test_seed_identity_a_a_c_is_rejected(self):
        inv = [window("d1", "r1", "w1", True, 2, "action")]
        with self.assertRaisesRegex(ContractError, "unique seeds"):
            audit_and_aggregate(
                policy_roster=["p1"], day_roster=[day("d1")], window_inventory=inv,
                result_rows=[result("d1", "r1", "w1", 5, 5, (4, 4, 4), seed_ids=(20261006, 20261006, 20261008))],
                inventory_complete=True,
            )

    def test_s0_baseline_must_match_across_policies(self):
        inv = [window("d1", "r1", "w1", True, 2, "action")]
        with self.assertRaisesRegex(ContractError, "S0 baseline differs"):
            audit_and_aggregate(
                policy_roster=["p1", "p2"], day_roster=[day("d1")], window_inventory=inv,
                result_rows=[
                    result("d1", "r1", "w1", 5, 5, (4, 4, 4), policy_id="p1"),
                    result("d1", "r1", "w1", 6, 5, (4, 4, 4), policy_id="p2"),
                ], inventory_complete=True,
            )

    def test_composite_window_identity_negative_u_empty_recording_and_order(self):
        roster = [day("d1"), day("d2"), day("d3")]
        inventory = [
            window("d1", "rA", "local-1", True, 1, "action"),
            window("d1", "rA", "local-2", True, 1, "action"),
            window("d1", "rB", "local-1", True, 1, "action"),
            window("d1", "rEmpty", "empty", False, 0, "ineligible"),
            window("d2", "rC", "noop", True, 0, "structural_noop"),
            window("d3", "rD", "none", False, 0, "ineligible"),
            window("d1", "rNeg", "negative", True, 1, "action"),
        ]
        results = [
            result("d1", "rA", "local-1", 10, 10, (8, 8, 8)),
            result("d1", "rA", "local-2", 10, 10, (6, 6, 6)),
            result("d1", "rB", "local-1", 10, 10, (1, 1, 1)),
            result("d2", "rC", "noop", 10, 10, (10, 10, 10), states=("structural_noop",) * 3),
            result("d1", "rNeg", "negative", 10, 10, (12, 12, 12)),
        ]
        out1 = audit_and_aggregate(policy_roster=["p1"], day_roster=roster, window_inventory=inventory, result_rows=results, inventory_complete=True)
        out2 = audit_and_aggregate(policy_roster=["p1"], day_roster=list(reversed(roster)), window_inventory=list(reversed(inventory)), result_rows=list(reversed(results)), inventory_complete=True)
        self.assertEqual(out1, out2)
        values = {(r["vehicle_day"], r["comparison"]): r["D"] for r in out1["aggregated"]}
        # rA=(2+4)/2=3, rB=9, rNeg=-2; rEmpty is not injected => d1=(3+9-2)/3.
        self.assertAlmostEqual(values[("d1", "S0")], 10.0 / 3.0)
        self.assertEqual(values[("d2", "S0")], 0.0)
        self.assertNotIn(("d3", "S0"), values)
        # The requested two-day illustrative mean (before adding the explicit negative-U recording) is (6+0)/2=3.
        self.assertEqual((6.0 + values[("d2", "S0")]) / 2.0, 3.0)

    def test_same_window_policies_and_seeds_may_have_independent_states(self):
        inv = [window("d1", "r1", "w1", True, 3)]
        out = audit_and_aggregate(
            policy_roster=["acts", "abstains"], day_roster=[day("d1")], window_inventory=inv,
            result_rows=[
                result("d1", "r1", "w1", 10, 10, (8, 10, 12), policy_id="acts",
                       states=("action", "voluntary_abstain", "action")),
                result("d1", "r1", "w1", 10, 10, (10, 10, 10), policy_id="abstains",
                       states=("voluntary_abstain",) * 3),
            ], inventory_complete=True,
        )
        values = {(r["policy_id"], r["comparison"]): r["D"] for r in out["aggregated"]}
        self.assertEqual(values[("acts", "S0")], 0.0)  # real aggregator averages 8/10/12
        self.assertEqual(values[("abstains", "S0")], 0.0)
        audits = {r["policy_id"]: r for r in out["window_audit"]}
        self.assertEqual(audits["acts"]["per_seed_action_state"]["20261007"], "voluntary_abstain")
        self.assertNotIn("policy_abstain_u", audits["acts"])
        self.assertEqual(audits["abstains"]["policy_abstain_u"], 0.0)

    def test_negative_loss_rejected_but_negative_gain_preserved(self):
        inv = [window("d1", "r1", "w1", True, 2)]
        with self.assertRaisesRegex(ContractError, "negative ADE loss"):
            audit_and_aggregate(
                policy_roster=["p1"], day_roster=[day("d1")], window_inventory=inv,
                result_rows=[result("d1", "r1", "w1", 1, 1, (-1, 1, 1))], inventory_complete=True,
            )
        out = audit_and_aggregate(
            policy_roster=["p1"], day_roster=[day("d1")], window_inventory=inv,
            result_rows=[result("d1", "r1", "w1", 1, 1, (2, 2, 2))], inventory_complete=True,
        )
        self.assertEqual(next(r for r in out["aggregated"] if r["comparison"] == "S0")["D"], -1.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
