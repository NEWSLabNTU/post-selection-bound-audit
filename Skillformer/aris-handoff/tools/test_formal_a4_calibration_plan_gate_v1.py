"""Pure synthetic tests for the non-executing A4 plan gate."""
from __future__ import annotations

import copy
import sys
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))

import formal_a4_calibration_plan_gate_v1 as subject


def stage(name, updates=200):
    limits = {"seconds": 3600, "output_bytes": 1 << 30}
    if name == "codec-1":
        training = {"kind": "codec-1", "seed": 1, "epochs": 20}
    else:
        training = {
            "kind": "s6",
            "q": "full",
            "head": {
                "raw": "raw_waypoint",
                "output_only": "output_only_frozen_D",
            }[name],
            "seed": 1001,
            "learning_rate": 3e-4,
            "codec_id": "codec-1",
            "codec_reference_sha256": "6" * 64,
            "updates": updates,
        }
    return {
        "stage": name,
        "training": training,
        "limits": limits,
        "approval_state": "NOT_APPROVED",
        "retry": False,
    }


def valid_plan():
    return {
        "schema": subject.PLAN_SCHEMA,
        "contract_id": subject.CONTRACT_ID,
        "status": subject.DESIGN_STATUS,
        "authorization_boundary": {
            "authorization_key": "calibration_pilot",
            "purpose": "A4_calibration_only",
            "not_confirmatory": True,
            "engineering_mode": False,
            "server_actions_require_separate_approval": True,
            "formal_training_unlock_supplied": False,
        },
        "data_scope": {
            "roles": ["D0", "V0"],
            "forbidden_roles": ["A", "B"],
            "D0_inputs_manifest_sha256": "1" * 64,
            "D0_targets_manifest_sha256": "2" * 64,
            "V0_inputs_manifest_sha256": "3" * 64,
            "V0_targets_manifest_sha256": "4" * 64,
            "future_or_B_access": False,
        },
        "k_freeze": {
            "status": "FROZEN",
            "actual_K_frozen": True,
            "freeze_record_sha256": "7" * 64,
            "selection_receipt_sha256": "8" * 64,
            "user_decision_record_sha256": "9" * 64,
        },
        "stages": [stage("codec-1"), stage("raw"), stage("output_only")],
        "u_rule": {
            "updates_are_provisional": True,
            "updates": 200,
            "validation_intervals": 20,
            "identical_updates_for_raw_and_output_only": True,
            "selection_rule": subject.U_SELECTION_RULE,
            "stage2_budget_cap_required": True,
            "automatic_U_freeze": False,
        },
        "execution": {
            "max_parallel_runs": 1,
            "queue_authorized": False,
            "automatic_retry": False,
            "code_review_required": True,
            "cross_model_review_required": True,
            "gpu_idle_requires_no_other_compute_process": True,
            "gpu_memory_used_below_mib": 1024,
            "per_task_time_limit_required": True,
            "per_task_user_approval_required": True,
            "total_gpu_hours_cap": None,
            "report_full_grid_days_after_pilot": True,
            "user_confirmation_before_full_grid": True,
        },
    }


class A4PlanGateTests(unittest.TestCase):
    def test_valid_design_returns_no_execution_or_formal_unlock(self):
        result = subject.validate_plan(valid_plan())
        self.assertEqual(result["status"], subject.DESIGN_STATUS)
        self.assertFalse(result["execution_authorized"])
        self.assertFalse(result["formal_training_unlocked"])
        self.assertFalse(result["actual_U_frozen"])
        self.assertEqual(result["validated_stage_order"],
                         ["codec-1", "raw", "output_only"])

    def test_engineering_or_formal_permission_cannot_replace_a4_scope(self):
        for key, value in (
            ("authorization_key", "formal_training"),
            ("purpose", "engineering"),
            ("engineering_mode", True),
            ("formal_training_unlock_supplied", True),
        ):
            with self.subTest(key=key):
                plan = valid_plan()
                plan["authorization_boundary"][key] = value
                with self.assertRaises(subject.A4PlanError):
                    subject.validate_plan(plan)

    def test_a_or_b_role_and_future_access_are_rejected(self):
        for roles, future in ((["D0", "V0", "A"], False),
                              (["D0", "V0", "B"], False),
                              (["D0", "V0"], True)):
            plan = valid_plan()
            plan["data_scope"]["roles"] = roles
            plan["data_scope"]["future_or_B_access"] = future
            with self.assertRaisesRegex(subject.A4PlanError,
                                       "only D0/V0"):
                subject.validate_plan(plan)

    def test_actual_reviewed_k_freeze_is_required(self):
        for key, value in (("status", "PENDING"),
                           ("actual_K_frozen", False),
                           ("selection_receipt_sha256", "bad")):
            with self.subTest(key=key):
                plan = valid_plan()
                plan["k_freeze"][key] = value
                with self.assertRaises(subject.A4PlanError):
                    subject.validate_plan(plan)

    def test_stage_order_parameters_and_no_preapproval_are_enforced(self):
        changes = (
            lambda p: p["stages"].reverse(),
            lambda p: p["stages"][1]["training"].update(seed=1002),
            lambda p: p["stages"][2].update(approval_state="APPROVED"),
            lambda p: p["stages"][0].update(retry=True),
        )
        for change in changes:
            plan = valid_plan()
            change(plan)
            with self.assertRaises(subject.A4PlanError):
                subject.validate_plan(plan)

    def test_provisional_u_is_shared_divisible_and_not_auto_frozen(self):
        for key, value in (("updates", 201),
                           ("validation_intervals", 19),
                           ("automatic_U_freeze", True)):
            plan = valid_plan()
            plan["u_rule"][key] = value
            with self.assertRaises(subject.A4PlanError):
                subject.validate_plan(plan)
        plan = valid_plan()
        plan["stages"][2]["training"]["updates"] = 220
        with self.assertRaisesRegex(subject.A4PlanError, "same explicit"):
            subject.validate_plan(plan)

    def test_resource_review_and_one_at_a_time_rules_are_exact(self):
        for key, value in (("max_parallel_runs", 2),
                           ("queue_authorized", True),
                           ("automatic_retry", True),
                           ("cross_model_review_required", False),
                           ("gpu_memory_used_below_mib", 2048),
                           ("per_task_user_approval_required", False)):
            with self.subTest(key=key):
                plan = valid_plan()
                plan["execution"][key] = value
                with self.assertRaisesRegex(subject.A4PlanError,
                                           "execution boundary"):
                    subject.validate_plan(plan)


if __name__ == "__main__":
    unittest.main(verbosity=2)
