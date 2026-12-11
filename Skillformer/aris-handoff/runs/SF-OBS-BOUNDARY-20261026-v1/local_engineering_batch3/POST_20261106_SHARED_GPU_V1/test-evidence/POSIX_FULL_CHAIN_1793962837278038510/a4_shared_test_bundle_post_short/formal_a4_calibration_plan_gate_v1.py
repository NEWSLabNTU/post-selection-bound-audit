"""Standard-library validator for an A4 calibration *plan*, not an executor.

The validator is deliberately unable to read data, launch training, use a GPU,
or authorize a server action.  It checks that a future request package keeps
the already registered A4 boundary before that package is submitted for its
own code review and per-action user approvals.
"""
from __future__ import annotations

import math
import re


CONTRACT_ID = "SF-OBS-BOUNDARY-20261026-v1"
PLAN_SCHEMA = "skillformer_a4_calibration_gate_plan_v1"
DESIGN_STATUS = "LOCAL_DESIGN_VALIDATED_NOT_EXECUTION_AUTHORIZATION"
SHA256 = re.compile(r"[0-9a-f]{64}")
STAGE_ORDER = ("codec-1", "raw", "output_only")
U_SELECTION_RULE = (
    "smallest_U_where_both_A4_runs_improve_V0_record_weighted_ADE_"
    "by_less_than_1_percent_over_last_25_percent_capped_by_stage2_budget"
)


class A4PlanError(ValueError):
    """A future A4 plan crosses or omits a registered boundary."""


def require(condition, message):
    if not condition:
        raise A4PlanError(message)


def _exact(value, keys, label):
    require(isinstance(value, dict) and set(value) == set(keys),
            label + " fields differ")


def _sha(value, label):
    require(isinstance(value, str) and SHA256.fullmatch(value) is not None,
            label + " SHA-256 differs")


def _positive_number(value, label):
    require(type(value) in {int, float} and math.isfinite(value) and value > 0,
            label + " must be finite and positive")


def _stage_limits(stage):
    limits = stage.get("limits")
    _exact(limits, {"seconds", "output_bytes"}, "A4 task limits")
    _positive_number(limits["seconds"], "A4 task seconds")
    require(type(limits["output_bytes"]) is int and limits["output_bytes"] > 0,
            "A4 task output limit must be a positive integer")


def _validate_stage(stage, expected, provisional_updates):
    _exact(stage, {
        "stage", "training", "limits", "approval_state", "retry",
    }, "A4 stage")
    require(stage["stage"] == expected, "A4 stage order differs")
    require(stage["approval_state"] == "NOT_APPROVED"
            and stage["retry"] is False,
            "A4 plan cannot pre-authorize or retry a task")
    _stage_limits(stage)
    training = stage["training"]
    if expected == "codec-1":
        _exact(training, {"kind", "seed", "epochs"}, "A4 codec-1 training")
        require(training["kind"] == "codec-1" and training["seed"] == 1,
                "A4 codec-1 kind/seed differs")
        require(type(training["epochs"]) is int
                and 1 <= training["epochs"] <= 400,
                "A4 codec-1 epochs differ")
        return
    _exact(training, {
        "kind", "q", "head", "seed", "learning_rate", "codec_id",
        "codec_reference_sha256", "updates",
    }, "A4 S6 training")
    expected_head = {
        "raw": "raw_waypoint",
        "output_only": "output_only_frozen_D",
    }[expected]
    require(training["kind"] == "s6" and training["q"] == "full"
            and training["head"] == expected_head,
            "A4 S6 kind/q/head differs")
    require(training["seed"] == 1001
            and training["learning_rate"] == 3e-4
            and training["codec_id"] == "codec-1",
            "A4 S6 seed/rate/codec differs")
    _sha(training["codec_reference_sha256"], "A4 codec reference")
    require(type(training["updates"]) is int
            and training["updates"] == provisional_updates,
            "A4 stages must use the same explicit provisional updates")


def validate_plan(plan):
    """Return a bounded design summary; never an execution authorization."""
    _exact(plan, {
        "schema", "contract_id", "status", "authorization_boundary",
        "data_scope", "k_freeze", "stages", "u_rule", "execution",
    }, "A4 plan")
    require(plan["schema"] == PLAN_SCHEMA
            and plan["contract_id"] == CONTRACT_ID
            and plan["status"] == DESIGN_STATUS,
            "A4 plan schema/contract/status differs")

    auth = plan["authorization_boundary"]
    _exact(auth, {
        "authorization_key", "purpose", "not_confirmatory",
        "engineering_mode", "server_actions_require_separate_approval",
        "formal_training_unlock_supplied",
    }, "A4 authorization boundary")
    require(auth == {
        "authorization_key": "calibration_pilot",
        "purpose": "A4_calibration_only",
        "not_confirmatory": True,
        "engineering_mode": False,
        "server_actions_require_separate_approval": True,
        "formal_training_unlock_supplied": False,
    }, "A4 dedicated authorization boundary differs")

    data = plan["data_scope"]
    _exact(data, {
        "roles", "forbidden_roles", "D0_inputs_manifest_sha256",
        "D0_targets_manifest_sha256", "V0_inputs_manifest_sha256",
        "V0_targets_manifest_sha256", "future_or_B_access",
    }, "A4 data scope")
    require(data["roles"] == ["D0", "V0"]
            and data["forbidden_roles"] == ["A", "B"]
            and data["future_or_B_access"] is False,
            "A4 permits only D0/V0 and no A/B access")
    for key in ("D0_inputs_manifest_sha256", "D0_targets_manifest_sha256",
                "V0_inputs_manifest_sha256", "V0_targets_manifest_sha256"):
        _sha(data[key], key)

    freeze = plan["k_freeze"]
    _exact(freeze, {
        "status", "actual_K_frozen", "freeze_record_sha256",
        "selection_receipt_sha256", "user_decision_record_sha256",
    }, "A4 K freeze")
    require(freeze["status"] == "FROZEN"
            and freeze["actual_K_frozen"] is True,
            "A4 requires an actual reviewed user-frozen K")
    for key in ("freeze_record_sha256", "selection_receipt_sha256",
                "user_decision_record_sha256"):
        _sha(freeze[key], "A4 K " + key)

    u_rule = plan["u_rule"]
    _exact(u_rule, {
        "updates_are_provisional", "updates", "validation_intervals",
        "identical_updates_for_raw_and_output_only", "selection_rule",
        "stage2_budget_cap_required", "automatic_U_freeze",
    }, "A4 U rule")
    updates = u_rule["updates"]
    require(u_rule["updates_are_provisional"] is True
            and type(updates) is int and updates >= 20
            and updates % 20 == 0
            and u_rule["validation_intervals"] == 20
            and u_rule["identical_updates_for_raw_and_output_only"] is True
            and u_rule["selection_rule"] == U_SELECTION_RULE
            and u_rule["stage2_budget_cap_required"] is True
            and u_rule["automatic_U_freeze"] is False,
            "A4 provisional U/convergence rule differs")

    stages = plan["stages"]
    require(isinstance(stages, list) and len(stages) == 3,
            "A4 requires exactly three ordered stages")
    for stage, expected in zip(stages, STAGE_ORDER):
        _validate_stage(stage, expected, updates)

    execution = plan["execution"]
    _exact(execution, {
        "max_parallel_runs", "queue_authorized", "automatic_retry",
        "code_review_required", "cross_model_review_required",
        "gpu_idle_requires_no_other_compute_process",
        "gpu_memory_used_below_mib", "per_task_time_limit_required",
        "per_task_user_approval_required", "total_gpu_hours_cap",
        "report_full_grid_days_after_pilot",
        "user_confirmation_before_full_grid",
    }, "A4 execution")
    require(execution == {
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
    }, "A4 resource/review execution boundary differs")

    return {
        "schema": "skillformer_a4_calibration_plan_validation_v1",
        "contract_id": CONTRACT_ID,
        "status": DESIGN_STATUS,
        "validated_stage_order": list(STAGE_ORDER),
        "roles": ["D0", "V0"],
        "provisional_updates": updates,
        "execution_authorized": False,
        "formal_training_unlocked": False,
        "actual_U_frozen": False,
    }
