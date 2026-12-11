"""Validate a phased A4 design and the exact predecessor bytes for native runs."""
from __future__ import annotations

import hashlib
import json

from formal_a4_calibration_plan_gate_v1 import (
    A4PlanError, CONTRACT_ID, DESIGN_STATUS, U_SELECTION_RULE,
    _exact, _positive_number, _sha, require,
)

PLAN_SCHEMA = "skillformer_a4_calibration_gate_plan_v3"
STAGES = {"codec-1": ("codec-1",), "native": ("raw", "output_only")}
MANIFEST_KEYS = tuple(f"{role}_{kind}_manifest_sha256"
                      for role in ("D0", "V0") for kind in ("inputs", "targets"))
INHERITED = ("data_scope", "k_freeze", "u_rule", "preregistration_sha256")
APPROVAL_BOUNDARY = {
    "authorization_key": "calibration_pilot",
    "purpose": "A4_calibration_only",
    "not_confirmatory": True,
    "engineering_mode": False,
    "server_actions_require_separate_approval": True,
    "formal_training_unlock_supplied": False,
}
EXECUTION = {
    "max_parallel_runs": 1,
    "queue_authorized": False,
    "automatic_retry": False,
    "code_review_required": True,
    "cross_model_review_required": True,
    "gpu_start_rule": "shared_capacity_v1",
    "gpu_free_margin_mib": 2048,
    "per_task_time_limit_required": True,
    "per_task_user_approval_required": True,
    "total_gpu_hours_cap": None,
    "report_full_grid_days_after_pilot": True,
    "user_confirmation_before_full_grid": True,
}
PREDECESSOR_KEYS = ("codec_plan", "codec_completion", "codec_producer_request")


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def check_data_artifacts(plan, request):
    artifacts = request["data_artifacts"]
    _exact(artifacts, ("D0", "V0"), "A4 request data roles")
    for role, parts in artifacts.items():
        _exact(parts, ("inputs", "targets"), "A4 request data kinds")
        for kind, item in parts.items():
            require(item["sha256"] == plan["data_scope"][f"{role}_{kind}_manifest_sha256"],
                    "final manifest differs from plan")


def check_request(plan, plan_sha, request, stage):
    require(request.get("a4_plan_sha256") == plan_sha
            and request.get("a4_plan_phase") == plan["phase"]
            and request.get("preregistration_sha256") == plan["preregistration_sha256"]
            and request.get("calibration_stage") == stage
            and request.get("not_confirmatory") is True, "A4 request/plan identity differs")
    item = next((item for item in plan["stages"] if item["stage"] == stage), None)
    require(item is not None, "A4 requested task is outside its phase")
    training = request["training"]
    require(all(training.get(key) == value for key, value in item["training"].items()
                if key != "codec_reference_sha256"), "task/plan parameters differ")
    require(request["limits"] == item["limits"]
            and type(request["limits"]["gpu_memory_cap_mib"]) is int, "task/plan limits differ")
    check_data_artifacts(plan, request)
    return item


def validate_predecessor(plan, evidence):
    link = plan["predecessor"]
    _exact(link, tuple(key + "_sha256" for key in PREDECESSOR_KEYS)
           + ("codec_checkpoint_sha256",), "A4 predecessor")
    for key, digest in link.items():
        _sha(digest, key)
    _exact(evidence, PREDECESSOR_KEYS, "A4 predecessor bytes")
    for key in PREDECESSOR_KEYS:
        require(isinstance(evidence[key], bytes) and sha(evidence[key]) == link[key + "_sha256"],
                "A4 predecessor SHA differs: " + key)
    previous, completion, producer = (json.loads(evidence[key]) for key in PREDECESSOR_KEYS)
    require(previous.get("phase") == "codec-1", "A4 predecessor must be the codec-1 plan")
    validate_plan(previous)
    for key in INHERITED:
        require(plan[key] == previous[key], "A4 phases differ: " + key)
    check_request(previous, link["codec_plan_sha256"], producer, "codec-1")
    require(completion.get("schema") == "skillformer_training_completion_v3"
            and completion.get("contract_id") == CONTRACT_ID
            and completion.get("status") == "ACCEPTED_BY_PARENT_SUPERVISOR"
            and completion.get("parent_supervision") == "SUCCESS"
            and type(completion.get("child_exit_code")) is int
            and completion["child_exit_code"] == 0,
            "codec-1 predecessor was not accepted by its parent supervisor")
    require(isinstance(producer.get("attempt_id"), str) and producer["attempt_id"].strip()
            and completion.get("attempt_id") == producer["attempt_id"]
            and completion.get("request_sha256") == link["codec_producer_request_sha256"],
            "codec-1 completion does not bind the stage-one producer request")
    _sha(completion.get("freeze_sha256"), "codec-1 completion role freeze")
    _sha(completion.get("provenance_sha256"), "codec-1 completion provenance")
    require(completion.get("checkpoint_sha256") == link["codec_checkpoint_sha256"]
            and all(stage["training"]["codec_reference_sha256"] == link["codec_checkpoint_sha256"]
                    for stage in plan["stages"]), "codec-1 checkpoint SHA differs")
    return completion, producer


def _stage_limits(stage):
    limits = stage["limits"]
    _exact(limits, ("seconds", "output_bytes", "gpu_memory_cap_mib"), "A4 stage limits")
    _positive_number(limits["seconds"], "A4 stage seconds")
    require(type(limits["output_bytes"]) is int and limits["output_bytes"] > 0,
            "A4 stage output bytes must be a positive integer")
    cap = limits["gpu_memory_cap_mib"]
    require(type(cap) is int and 256 <= cap <= 32768
            and (stage["stage"] != "codec-1" or cap == 4096),
            "A4 stage GPU memory cap differs")
    return limits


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


def validate_plan(plan, evidence=None):
    _exact(plan, ("schema", "contract_id", "status", "phase", "preregistration_sha256",
                  "authorization_boundary", "data_scope", "k_freeze", "stages",
                  "u_rule", "execution", "predecessor"), "A4 plan")
    require(plan["schema"] == PLAN_SCHEMA and plan["contract_id"] == CONTRACT_ID
            and plan["status"] == DESIGN_STATUS and plan["phase"] in STAGES,
            "A4 plan schema/contract/status/phase differs")
    _sha(plan["preregistration_sha256"], "A4 preregistration")
    _exact(plan["authorization_boundary"], APPROVAL_BOUNDARY, "A4 authorization boundary")
    require(plan["authorization_boundary"] == APPROVAL_BOUNDARY,
            "A4 dedicated authorization boundary differs")
    data = plan["data_scope"]
    _exact(data, ("roles", "forbidden_roles", "future_or_B_access") + MANIFEST_KEYS, "A4 data scope")
    require(data["roles"] == ["D0", "V0"] and data["forbidden_roles"] == ["A", "B"]
            and data["future_or_B_access"] is False, "A4 permits only D0/V0 and no A/B access")
    for key in MANIFEST_KEYS:
        _sha(data[key], key)
    freeze = plan["k_freeze"]
    freeze_pins = ("freeze_record_sha256", "selection_receipt_sha256", "user_decision_record_sha256")
    _exact(freeze, ("status", "actual_K_frozen") + freeze_pins, "A4 K freeze")
    require(freeze["status"] == "FROZEN" and freeze["actual_K_frozen"] is True,
            "A4 requires an actual reviewed user-frozen K")
    for key in freeze_pins:
        _sha(freeze[key], "A4 K " + key)
    rule = plan["u_rule"]
    _exact(rule, ("updates_are_provisional", "updates", "validation_intervals",
                  "identical_updates_for_raw_and_output_only", "selection_rule",
                  "stage2_budget_cap_required", "automatic_U_freeze"), "A4 U rule")
    updates = rule["updates"]
    require(rule["updates_are_provisional"] is True and type(updates) is int and updates >= 20
            and updates % 20 == 0 and rule["validation_intervals"] == 20
            and rule["identical_updates_for_raw_and_output_only"] is True
            and rule["selection_rule"] == U_SELECTION_RULE
            and rule["stage2_budget_cap_required"] is True and rule["automatic_U_freeze"] is False,
            "A4 provisional U/convergence rule differs")
    expected = STAGES[plan["phase"]]
    stages = plan["stages"]
    require(isinstance(stages, list) and len(stages) == len(expected), "A4 phase stage count differs")
    for stage, name in zip(stages, expected):
        _validate_stage(stage, name, updates)
    _exact(plan["execution"], EXECUTION, "A4 execution")
    require(plan["execution"] == EXECUTION, "A4 resource/review execution boundary differs")
    if plan["phase"] == "codec-1":
        require(plan["predecessor"] is None and evidence is None, "codec-1 cannot have a predecessor")
        require(stages[0]["training"]["epochs"] == 400, "A4 codec-1 requires all 400 epochs")
        predecessor = None
    else:
        predecessor = validate_predecessor(plan, evidence)
    return {"validated_stage_order": list(expected), "provisional_updates": updates,
            "execution_authorized": False, "formal_training_unlocked": False,
            "actual_U_frozen": False, "predecessor": predecessor}
