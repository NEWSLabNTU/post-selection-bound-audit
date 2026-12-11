from __future__ import annotations

import math
import unittest

from audit_headroom_alignment import ContractError, align_headroom_and_policy


CTX = {
    "model_name": "fake-model", "checkpoint_sha256": "c" * 64, "K": 2,
    "loss_definition": "ego_top1_ADE_first_3s",
    "action_set_version": "A_all-v1", "sample_census_version": "census-v1",
    "action_manifest_sha256": "a" * 64,
}
SEEDS = (20261006, 20261007, 20261008)


def day(name):
    return {"model": "fake-model", "city": "fake-city", "vehicle_day": name}


def window(d, r, w, count, eligible=True):
    return {**day(d), "recording_id": r, "window_id": w,
            "supervised_eligible": eligible, "legal_action_count": count}


def policy(d, r, w, losses, policy_id="p", states=("action",) * 3, s0=10.0):
    return {"policy_id": policy_id, **day(d), "recording_id": r, "window_id": w,
            "seed_ids": SEEDS, "loss_s0": s0, "loss_bstar": s0,
            **{f"loss_policy_seed_{s}": v for s, v in zip(SEEDS, losses)},
            **{f"action_state_seed_{s}": v for s, v in zip(SEEDS, states)}}


def oracle(d, r, w, h, count, s0=10.0):
    return {**day(d), "recording_id": r, "window_id": w, "H": h,
            "loss_s0": s0,
            "enumerated_action_count": count,
            "action_manifest_sha256": CTX["action_manifest_sha256"]}


def run(inventory, policies, oracles, roster=None, context=CTX, oracle_context=CTX,
        policy_contexts=None, policy_roster=("p",), complete=True):
    if roster is None:
        roster = sorted({x["vehicle_day"] for x in inventory})
        roster = [day(value) for value in roster]
    if policy_contexts is None:
        policy_contexts = {name: context for name in policy_roster}
    return align_headroom_and_policy(
        registered_context=context, oracle_context=oracle_context,
        policy_contexts=policy_contexts, policy_roster=policy_roster,
        day_roster=roster, window_inventory=inventory,
        policy_result_rows=policies, oracle_rows=oracles,
        inventory_complete=complete,
    )


class HeadroomAlignmentTests(unittest.TestCase):
    def test_context_fields_checkpoint_k_and_other_identity_must_match(self):
        inv = [window("d1", "r1", "w1", 1)]
        p = [policy("d1", "r1", "w1", (9, 9, 9))]
        o = [oracle("d1", "r1", "w1", 1, 1)]
        for field, bad in (("checkpoint_sha256", "bad"), ("K", 3),
                           ("loss_definition", "other"), ("action_set_version", "other"),
                           ("sample_census_version", "other")):
            wrong = dict(CTX); wrong[field] = bad
            with self.subTest(field=field), self.assertRaisesRegex(ContractError, "context"):
                run(inv, p, o, oracle_context=wrong)

    def test_missing_extra_duplicate_oracle_and_missing_policy_are_rejected(self):
        inv = [window("d1", "r1", "w1", 1)]
        p = [policy("d1", "r1", "w1", (9, 9, 9))]
        with self.assertRaisesRegex(ContractError, "missing oracle"):
            run(inv, p, [])
        with self.assertRaisesRegex(ContractError, "extra oracle"):
            run(inv, p, [oracle("d1", "r1", "w1", 1, 1), oracle("d1", "r2", "ghost", 1, 1)])
        same = oracle("d1", "r1", "w1", 1, 1)
        with self.assertRaisesRegex(ContractError, "duplicate oracle"):
            run(inv, p, [same, dict(same)])
        with self.assertRaisesRegex(ContractError, "missing result"):
            run(inv, [], [same])

    def test_oracle_h_negative_nan_count_and_manifest_are_rejected(self):
        inv = [window("d1", "r1", "w1", 2)]
        p = [policy("d1", "r1", "w1", (9, 9, 9))]
        for h in (-1, math.nan):
            with self.subTest(h=h), self.assertRaisesRegex(ContractError, "finite and nonnegative"):
                run(inv, p, [oracle("d1", "r1", "w1", h, 2)])
        with self.assertRaisesRegex(ContractError, "count"):
            run(inv, p, [oracle("d1", "r1", "w1", 1, 1)])
        bad = oracle("d1", "r1", "w1", 1, 2); bad["action_manifest_sha256"] = "wrong"
        with self.assertRaisesRegex(ContractError, "manifest"):
            run(inv, p, [bad])

    def test_structural_noop_h_zero_and_active_abstain_h_positive(self):
        inv = [window("d0", "r0", "w0", 0), window("d1", "r1", "w1", 2)]
        p = [
            policy("d0", "r0", "w0", (10, 10, 10), states=("structural_noop",) * 3),
            policy("d1", "r1", "w1", (10, 10, 10), states=("voluntary_abstain",) * 3),
        ]
        out = run(inv, p, [oracle("d0", "r0", "w0", 0, 0), oracle("d1", "r1", "w1", 3, 2)])
        h = {row["vehicle_day"]: row["H"] for row in out["day_h"]}
        u = {row["vehicle_day"]: row["U"] for row in out["day_u"]}
        self.assertEqual(h, {"d0": 0.0, "d1": 3.0})
        self.assertEqual(u, {"d0": 0.0, "d1": 0.0})

    def test_structural_noop_positive_h_is_rejected(self):
        inv = [window("d0", "r0", "w0", 0)]
        p = [policy("d0", "r0", "w0", (10, 10, 10), states=("structural_noop",) * 3)]
        with self.assertRaisesRegex(ContractError, "H=0"):
            run(inv, p, [oracle("d0", "r0", "w0", 0.1, 0)])

    def test_h_greater_than_s0_ade_is_rejected(self):
        inv = [window("d1", "r1", "w1", 2)]
        p = [policy("d1", "r1", "w1", (0.5, 0.5, 0.5), s0=1.0)]
        with self.assertRaisesRegex(ContractError, "exceeds its recorded S0 ADE"):
            run(inv, p, [oracle("d1", "r1", "w1", 1.1, 2, s0=1.0)])

    def test_oracle_s0_must_match_policy_s0_even_when_h_fits_both(self):
        inv = [window("d1", "r1", "w1", 2)]
        p = [policy("d1", "r1", "w1", (9, 9, 9), s0=10.0)]
        with self.assertRaisesRegex(ContractError, "oracle and policy S0 ADE differ"):
            run(inv, p, [oracle("d1", "r1", "w1", 1.0, 2, s0=11.0)])

    def test_context_model_name_must_match_every_data_row(self):
        inv = [window("d1", "r1", "w1", 2)]
        p = [policy("d1", "r1", "w1", (9, 9, 9))]
        o = [oracle("d1", "r1", "w1", 1, 2)]
        roster = [day("d1")]
        for rows in (roster, inv, p, o):
            for row in rows:
                row["model"] = "other-model"
        with self.assertRaisesRegex(ContractError, "model does not match"):
            run(inv, p, o, roster=roster)

    def test_per_seed_u_exceeds_h_even_when_mean_does_not(self):
        inv = [window("d1", "r1", "w1", 2)]
        # U seeds are 3,0,0; mean U=1 <= H=2, but one seed violates U<=H.
        p = [policy("d1", "r1", "w1", (7, 10, 10))]
        with self.assertRaisesRegex(ContractError, "per-seed"):
            run(inv, p, [oracle("d1", "r1", "w1", 2, 2)])

    def test_h_and_u_use_same_recording_weight_and_no_window_max(self):
        inv = [window("d1", "rA", "a1", 2), window("d1", "rA", "a2", 2),
               window("d1", "rB", "b1", 2)]
        p = [policy("d1", "rA", "a1", (9, 9, 9)),
             policy("d1", "rA", "a2", (7, 7, 7)),
             policy("d1", "rB", "b1", (6, 6, 6))]
        o = [oracle("d1", "rA", "a1", 2, 2), oracle("d1", "rA", "a2", 4, 2),
             oracle("d1", "rB", "b1", 8, 2)]
        out = run(inv, p, o)
        self.assertEqual(out["day_h"][0]["H"], 5.5)  # ((2+4)/2 + 8)/2
        self.assertEqual(out["day_u"][0]["U"], 3.0)  # ((1+3)/2 + 4)/2
        self.assertNotEqual(out["day_h"][0]["H"], 8.0)  # not max(window H)
        self.assertEqual(out["oracle_records"], o)
        self.assertEqual(out["h_aggregation_channel"], "NUMERIC_CARRIER_H_MINUS_ZERO_NOT_PREDICTION_LOSS")

    def test_incomplete_inventory_stays_incomplete_without_oracle_alignment(self):
        out = run([], [], [], roster=[day("d1")], complete=False)
        self.assertEqual(out["status"], "INCOMPLETE")
        self.assertEqual(out["day_h"], [])
        self.assertEqual(out["day_u"], [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
