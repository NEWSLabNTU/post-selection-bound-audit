"""Render the two user-authorized plans and verify the bounded finalization diff."""
import copy
import json
import math
import sys
import time
from datetime import timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
NATIVE = HERE.parent
SHARED = NATIVE.parent / "POST_20261106_SHARED_GPU_V1"
sys.path[:0] = [str(NATIVE), str(SHARED)]

import a4_action_common_v6 as c
import test_a4_native_prep_v1 as test
from a4_action_wire_v3 import instant, now
from prepare_a4_native_v1 import accepted_inputs, pin, save
from test_shared_gpu_v3_2_reuse_v1 import authorization

BASE_POLICY = "49a6a18a2f0a9b33d4836c625605e1935ee4b84d1ffa6221d7f3434220088081"
EXPIRY = instant("2026-11-07T08:00:00+08:00")
DEADLINE = instant("2026-11-06T21:30:00+08:00")
READY = "READY_FOR_SEPARATE_USER_APPROVAL"
UPLOAD = "a4_native_bundle_20261106_v2"
RAW = "a4_raw_task_20261106_v1"


def differences(old, new, prefix=""):
    rows = []
    for key in sorted(old.keys() | new.keys()):
        path = prefix + "/" + key
        if key in old and key in new and isinstance(old[key], dict) and isinstance(new[key], dict):
            rows.extend(differences(old[key], new[key], path))
        elif key not in old or key not in new or old[key] != new[key]:
            rows.append({"field": path, "before_present": key in old, "after_present": key in new,
                         "before": old.get(key), "after": new.get(key)})
    return rows


def tag(rows, expected):
    assert {row["field"] for row in rows} == set(expected), rows
    return [dict(row, category=expected[row["field"]]) for row in rows]


def main():
    live, live_sha = c.read_policy(c.LIVE_POLICY)
    assert live_sha == BASE_POLICY and now() < DEADLINE
    c.conflict(live, {"entry": RAW})
    assert all(name not in live and not (SHARED / "A4_ACTIONS" / name).exists() for name in (UPLOAD, RAW))
    assert all(live[name]["status"] == "PASS" and live[name]["execution_forbidden"] is True for name in
               ("a4_roles_d0_20261106_v1", "a4_roles_v0_20261106_v1", "a4_codec1_task_20261106_v4"))
    assert pin(c.LIVE_POLICY.parent / "preregistration.json")["sha256"] == (
        "d9d617a75a55c6161451d46f799bd632b14bcb7080d90b3b821051d6fff99809")
    clock_dir = NATIVE.parent / "CLOCK_GENERIC_V1" / "scaleout_clock_remeasure_a4up1106b"
    clock = pin(clock_dir / "CLOCK_MEASURE_ATTEMPT1" / "clock_measurement.json",
                "425f368f272f4951c519a95ae228881c51b773f68a65d7a00da6cee454b15d3f")
    clock_row = c.json_pin(clock, canonical_required=False)
    assert live[clock_dir.name]["status"] == "RESULT_PASS_RECORDED"
    assert 0 <= (now() - instant(clock_row["local_before_utc"])).total_seconds() <= 86400
    assert clock_row["round_trip_seconds"] <= 10 and clock_row["server_clock_offset_seconds"] == -159
    server_expiry = EXPIRY + timedelta(seconds=clock_row["server_clock_offset_seconds"])
    margin = math.ceil(clock_row["round_trip_seconds"]) + 330
    basis = {
        "fix2_review": pin(NATIVE / "CLAUDE_A4_NATIVE_E2_FIX2_REVIEW_RESPONSE_V1.md",
                           "2192c668e080e66e14034f4d592bc85012c398867e6c96e592ab3edd06e91913"),
        "native_review": pin(NATIVE / "CLAUDE_A4_NATIVE_PREP_REVIEW_RESPONSE_V1.md",
                             "bf3daf8df9bcdf1c673369d7ff7ef815a0663349d6a255cf02286c265d990c9b"),
        "e1_e2_review": pin(NATIVE / "CLAUDE_A4_NATIVE_E1_E2_REVIEW_RESPONSE_V1.md",
                            "a71b86b6d1eb807363bcac1c3103c5508e7c68f198596a2aaf595d5a9663d204"),
        "codec_acceptance": pin(NATIVE.parent / "POST_20261106_CODEC1_ACCEPTANCE_V1" /
                                "CLAUDE_CODEC1_ACCEPTANCE_AND_REUSE_CHECK_V1.md",
                                "ce3ba71ce52f5f27ea542a2da470d3844434c3390470d7fee9585d2b5de924ae"),
        "delivery_request": pin(NATIVE / "A4_NATIVE_E2_FIX2_DELIVERY_REQUEST_V1.md",
                                "de1c6b6c225e74ec5b6cc279a2111f5491adfd179d655b87c425482e3d361486"),
        "manifest": pin(NATIVE / "A4_NATIVE_E2_FIX2_MANIFEST_V1.json",
                        "a259c2f0b205e9883e9103527b2da75a58d74c72ffacfc4f0c951c16bd611944"),
        "verbatim": pin(HERE / "USER_APPROVAL_VERBATIM_V1.md"),
    }
    old_up = c.json_pin(pin(NATIVE / "DRAFTS_V3/upload_plan.json",
                            "e715dd32d90debf83e4762c34ddf9da4ed78a3c53de7d34d7a7e14b29b58a89e"))
    old_raw = c.json_pin(pin(NATIVE / "DRAFTS_V3/raw/task_plan.json",
                             "655ce3d914cabf1005d211d6642caa02165acc5a56db2af1c53b792fee365ed7"))
    assert old_up["status"] == old_raw["status"] == "DRAFT"
    assert old_up["chain_sha256"] == old_raw["chain_sha256"] == c.chain_pins()
    assert (old_up["entry"], old_raw["entry"]) == (UPLOAD, RAW)
    assert old_raw["payload"]["bundle"]["files"] == old_up["payload"]["files"]
    assert len(old_up["payload"]["files"]) == 31
    up = dict(old_up, status=READY)
    raw = copy.deepcopy(old_raw)
    raw["status"] = READY
    old_files = old_raw["payload"]["files"]
    spec = c.json_pin(old_files["task_spec.json"])
    old_spec = copy.deepcopy(spec)
    request = c.json_pin(old_files["training_request.json"])
    old_policy = c.json_pin(old_files["task_policy.json"])
    assert spec["status"] == "DRAFT" and spec["per_task_user_execution_authorized"] is False
    assert old_policy["calibration_pilot"]["authorized"] is False
    assert raw["limits"] == {"action_seconds": 36000, "output_bytes": 44 << 20,
                             "return_bytes": 60 << 20, "gate_overhead_seconds": 60}
    assert request["limits"] == {"seconds": 36000, "output_bytes": 44 << 20, "gpu_memory_cap_mib": 7168}
    projection = authorization(live, request, spec["controls"], old_files["training_request.json"]["sha256"])
    projection["calibration_pilot"]["expires_at"] = (server_expiry - timedelta(seconds=margin)).isoformat()
    assert set(projection) == {"role_freeze", "calibration_pilot"}
    assert projection["role_freeze"] == live["role_freeze"]
    assert projection["calibration_pilot"]["limits"] == request["limits"]
    assert projection["calibration_pilot"]["request_sha256"] == old_files["training_request.json"]["sha256"]
    projection_pin = save(HERE / "RAW_TASK_POLICY_FINAL_V1.json", projection)
    spec.update(status=READY, per_task_user_execution_authorized=True)
    spec["controls"]["policy"]["sha256"] = projection_pin["sha256"]
    spec_pin = save(HERE / "RAW_TASK_SPEC_FINAL_V1.json", spec)
    raw["payload"]["files"].update({"task_spec.json": spec_pin, "task_policy.json": projection_pin})
    assert raw["payload"]["files"]["training_request.json"] == old_files["training_request.json"]
    diff = {
        "upload_plan": tag(differences(old_up, up), {"/status": "b"}),
        "raw_plan": tag(differences(old_raw, raw), {
            "/status": "b", **{f"/payload/files/{name}/{key}": "d"
                              for name in ("task_spec.json", "task_policy.json") for key in ("path", "sha256")}}),
        "raw_spec": tag(differences(old_spec, spec), {
            "/status": "b", "/per_task_user_execution_authorized": "c", "/controls/policy/sha256": "d"}),
        "raw_task_policy_projection": [dict(row, category="c") for row in differences(old_policy, projection)],
        "training_request": [],
    }
    diff_pin = save(HERE / "FIELD_DIFF_B_C_D_V1.json", diff)
    c.validate_plan(up)
    c.validate_plan(raw)
    assert (EXPIRY - now()).total_seconds() > c.action_seconds(raw) + margin
    up_pin = save(HERE / "UPLOAD_PLAN_FINAL_V1.json", up)
    raw_pin = save(HERE / "RAW_TASK_PLAN_FINAL_V1.json", raw)
    _, _, previous, producer, results, _ = accepted_inputs()
    pre_dir = NATIVE / "test-evidence" / ("LIVE_RAW_PRE_" + str(time.time_ns()))
    local_spec, local_request = test.localize(pre_dir, raw, live, previous, producer, results)
    test.preflight(pre_dir, local_spec, local_request, live, "accepted")
    assert c.read_policy(c.LIVE_POLICY)[1] == live_sha
    prepared = {
        "basis": basis, "clock": clock, "clock_row": clock_row, "field_diff": diff_pin,
        "raw_preflight": pin(pre_dir / "accepted_result.json"), "upload_plan": up_pin, "raw_plan": raw_pin,
        "raw_spec": spec_pin, "projection": projection_pin, "training_request": old_files["training_request.json"],
        "before_policy_sha256": live_sha, "expires_at": EXPIRY.isoformat(),
        "server_expires_at": server_expiry.isoformat(), "raw_open_deadline": DEADLINE.isoformat(),
        "projection_expires_at": projection["calibration_pilot"]["expires_at"],
        "raw_minimum_quiet_seconds": c.action_seconds(raw) + margin,
    }
    print(json.dumps(save(HERE / "LOCAL_PREPARATION_V1.json", prepared)))


if __name__ == "__main__":
    main()
