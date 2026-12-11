"""Existing A4 result checks, bound to detached stage v7 task configuration."""
import json
import math

import a4_action_common_v8 as c
from a4_action_runner_v7 import decode_artifacts
from a4_action_wire_v3 import (
    GPU_OBSERVATION_CAP, GPU_PHASES, GPU_SUCCESS_FIELDS, canonical, digest,
    gpu_artifact_name, require, validate_gpu_observation, validate_gpu_sequence,
)


def returned_gpu_checks(value, plan):
    _, request, _ = c.task_config(plan)
    cap = request["limits"]["gpu_memory_cap_mib"]
    phases = [phase for phase in GPU_PHASES if gpu_artifact_name(phase) in value["artifacts"]]
    artifacts = decode_artifacts(value["artifacts"], {gpu_artifact_name(p) for p in phases},
                                 len(GPU_PHASES) * GPU_OBSERVATION_CAP)
    observations = {}
    for phase in phases:
        raw = artifacts[gpu_artifact_name(phase)]
        require(len(raw) <= GPU_OBSERVATION_CAP, "GPU observation exceeds byte cap")
        obs = validate_gpu_observation(json.loads(raw), phase, cap)
        require(raw == canonical(obs), "GPU observation is not canonical")
        observations[phase] = obs
    validate_gpu_sequence(observations, value["child_started_at"], value["child_finished_at"])
    return observations, artifacts


def validate_training(value, plan, artifacts):
    spec, request, _ = c.task_config(plan)
    details, status = value["details"], value["child_exit"]
    require(type(status) is int and status == 0 and details["status"] == "COMPLETE"
            and value["child_started_at"] is not None, "task completion status differs")
    c.exact(details, GPU_SUCCESS_FIELDS, "task completion details")
    require(details["kind"] == request["training"]["kind"]
            and details["producer_attempt_id"] == request["attempt_id"]
            and details["producer_request_sha256"] == spec["controls"]["request"]["sha256"]
            and type(details["artifact_bytes"]) is int
            and details["artifact_bytes"] == len(artifacts["checkpoint.pt"]) + len(artifacts["provenance.json"]),
            "task completion details do not bind producer artifacts")
    completion = json.loads(artifacts["completion.json"])
    provenance = json.loads(artifacts["provenance.json"])
    require(artifacts["completion.json"] == canonical(completion)
            and artifacts["provenance.json"] == canonical(provenance), "training result format differs")
    require(completion["schema"] == "skillformer_training_completion_v3"
            and completion["contract_id"] == c.CONTRACT and completion["status"] == "ACCEPTED_BY_PARENT_SUPERVISOR"
            and completion["parent_supervision"] == "SUCCESS"
            and type(completion["child_exit_code"]) is int and completion["child_exit_code"] == 0
            and completion["attempt_id"] == request["attempt_id"]
            and completion["request_sha256"] == spec["controls"]["request"]["sha256"]
            and completion["freeze_sha256"] == spec["controls"]["freeze"]["sha256"]
            and completion["checkpoint_sha256"] == details["checkpoint_sha256"] == digest(artifacts["checkpoint.pt"])
            and completion["provenance_sha256"] == details["provenance_sha256"] == digest(artifacts["provenance.json"])
            and details["completion_sha256"] == digest(artifacts["completion.json"]),
            "accepted completion/request/artifact binding differs")
    require(provenance["schema"] == "skillformer_training_provenance_v3"
            and provenance["status"] == "PENDING_PARENT_ACCEPTANCE"
            and provenance["authorization_key"] == "calibration_pilot"
            and all(provenance[key] == completion[key] for key in
                    ("attempt_id", "request_sha256", "contract_id", "freeze_sha256", "checkpoint_sha256"))
            and provenance["input_control_sha256"] == {name: item["sha256"] for name, item in spec["controls"].items()}
            and provenance["training_request"] == request["training"]
            and provenance["code_sha256"] == request["training_code_sha256"]
            and provenance["R03_code_sha256"] == request["code_sha256"]
            and provenance["model_sources"] == request["model_sources"]
            and provenance["data_sha256"] == {
                role: {kind: pin["sha256"] for kind, pin in group.items()}
                for role, group in request["data_artifacts"].items()},
            "training provenance/data/code binding differs")
    cap = request["limits"]["gpu_memory_cap_mib"]
    c.exact(provenance["gpu_checks"], GPU_PHASES, "training provenance GPU observations")
    checks = {phase: validate_gpu_observation(provenance["gpu_checks"][phase], phase, cap) for phase in GPU_PHASES}
    validate_gpu_sequence(checks, value["child_started_at"], value["child_finished_at"])
    allocated, reserved = provenance["peak_allocated_bytes"], provenance["peak_reserved_bytes"]
    require(all(obs["decision"] == "PASS" for obs in checks.values())
            and details["gpu_checks_sha256"] == {phase: digest(canonical(obs)) for phase, obs in checks.items()}
            and type(provenance["gpu_memory_cap_mib"]) is int and provenance["gpu_memory_cap_mib"] == cap
            and type(allocated) is int and type(reserved) is int and 0 <= allocated <= reserved <= cap * (1 << 20)
            and provenance["shared_resource_timing"] is True, "training GPU evidence differs")
    if spec["stage"] == "codec-1":
        result = provenance["result"]
        history = result["history"]
        require(result["codec_id"] == "codec-1" and result["seed"] == 1 and result["epochs"] == 400
                and result["training_role"] == result["normalization_role"] == "D0"
                and result["selection_role"] == "V0" and len(history) == 400
                and [item["epoch"] for item in history] == list(range(1, 401))
                and all(type(item["V0_ADE"]) in (float, int) and math.isfinite(item["V0_ADE"])
                        for item in history), "codec-1 400-epoch provenance differs")
        best = min(history, key=lambda item: item["V0_ADE"])
        require(best["epoch"] == result["best_epoch"] and best["V0_ADE"] == result["best_V0_ADE"]
                and result["selection"] == "posterior_mean_reconstruction_record_weighted_ADE_meters",
                "codec-1 best epoch/criterion differs")
