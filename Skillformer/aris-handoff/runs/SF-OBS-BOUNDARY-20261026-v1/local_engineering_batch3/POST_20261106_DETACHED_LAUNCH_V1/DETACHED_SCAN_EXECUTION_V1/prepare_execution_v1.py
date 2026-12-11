"""Finalize one authorized action locally after its recorded network preflight."""
from datetime import timedelta
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
HERE = ROOT.parent
sys.path.insert(0, str(HERE))
import a4_action_common_v10 as c
from a4_action_wire_v3 import canonical, instant
from prepare_a4_detached_r1_drafts_v1 import READY, save

REVIEW = {
    "CLAUDE_DETACHED_SCAN_REVIEW_V1.md": "d063fb8b4c14cd060a52a36570c5e7877b5b04d7861a563cefa49b842a431cfb",
    "CLAUDE_DETACHED_LAUNCH_DELIVERY_REVIEW_V1.md": "90298864fd181369ffbc0bb8454c90133a4597b264f270c98e889e83fc6830d2",
    "CLAUDE_DETACHED_R1_AND_DRAFTS_REVIEW_V1.md": "f0751b9804f1e2eac3f029c152a801f9ba3cc7f1083568834e2e04bf72147ce5",
}
DRAFTS = {
    "READBACK": ("LEGACY_READBACK", "b9387d7eecf72f4db2f062e0d68d84b1e73957a0ec86fa09b428da2bdbd5113a",
                 "e63c27e80d9b06811ff411ee05da84744eae0514403301612d950573031ba592"),
    "UPLOAD": ("DIAGNOSTIC_BUNDLE_UPLOAD", "540c52994b73820538e3f92115e9fdd269033fa4191b08f7d700c989f2f99830",
               "b887c3cf0aee455557e7ef927d96706f8806e73cd5cd9c8251b613b1d617876d"),
    "LAUNCH": ("DIAGNOSTIC_RAW_LAUNCH", "7be6c9825ac0deb9341bfdfa19bee923b7921fe2681349b0376d5010203d3a61",
               "212b6f5c6d19da4f8fc97576ab22853167ed8b47a34a9216be09243c668ded18"),
}
CLOCK_PATH = HERE.parent / "CLOCK_GENERIC_V1/scaleout_clock_remeasure_a4up1106b/CLOCK_MEASURE_ATTEMPT1/clock_measurement.json"
CLOCK_SHA = "425f368f272f4951c519a95ae228881c51b773f68a65d7a00da6cee454b15d3f"
EXPIRY = instant("2026-11-07T12:00:00+08:00")


def pin(path, expected=None):
    sha = c.sha(path)
    c.require(expected is None or expected == sha, "pin differs: " + path.name)
    return {"path": str(path.resolve()), "sha256": sha}


def require_previous(policy, stage):
    if stage == "READBACK":
        c.require(policy["a4_raw_legacy_readback_20261106_v1"]["readback_result"]["outcome"] == "UNRESOLVED",
                  "historical readback differs")
        return
    raw = policy[c.LEGACY_RAW]
    c.require(raw["status"] == "FAILED_NO_RETRY" and raw.get("remote_occupancy") == "RELEASED"
              and raw.get("terminal_by_readback", {}).get("readback_entry") == "a4_raw_legacy_readback_20261106_v2"
              and raw["terminal_by_readback"]["outcome"] == "FAILED_CONFIRMED_BY_READBACK", "legacy not reconciled")
    if stage == "LAUNCH":
        c.require(policy.get("a4_raw_diag_bundle_20261106_v1", {}).get("status") == "PASS",
                  "diagnostic static upload not passed")


def finalize(stage):
    directory = ROOT / stage
    network = pin(directory / "NETWORK_PREFLIGHT_V1.json")
    net = c.json_pin(network)
    c.require(net["status"] == "PASS" and net["host_ping"]["reply_count"] > 0, "network preflight missing")
    vpn = net["vpn_evidence"]
    clock = pin(CLOCK_PATH, CLOCK_SHA)
    clock_data = c.json_pin(clock, canonical_required=False)
    server_expiry = EXPIRY + timedelta(seconds=clock_data["server_clock_offset_seconds"])
    cutoff = server_expiry - timedelta(seconds=math.ceil(clock_data["round_trip_seconds"]) + 330)
    policy, before = c.read_policy(c.LIVE_POLICY)
    require_previous(policy, stage)
    reviews = [pin(HERE / name, sha) for name, sha in REVIEW.items()]
    stem, draft_sha, request_sha = DRAFTS[stage]
    draft = pin(HERE / "SCAN_DRAFTS_V1" / (stem + "_PLAN_DRAFT_V2.json"), draft_sha)
    request = pin(HERE / "SCAN_DRAFTS_V1" / (stem + "_APPROVAL_REQUEST_DRAFT_V2.md"), request_sha)
    plan = c.json_pin(draft)
    c.require(plan["status"] == "DRAFT" and plan["entry"] not in policy, "draft or policy entry already consumed")
    plan["status"] = READY
    authorized = []
    if stage == "LAUNCH":
        files = plan["payload"]["files"]
        projection = c.json_pin(files["task_policy.json"])
        spec = c.json_pin(files["task_spec.json"])
        train = c.json_pin(files["training_request.json"])
        c.require(train.get("diagnostic_observation") is True and train["limits"] == {
            "seconds": 36000, "output_bytes": 44 << 20, "gpu_memory_cap_mib": 7168}
            and plan["limits"]["return_bytes"] == 60 << 20, "diagnostic limits differ")
        a = projection["calibration_pilot"]
        c.require(a["authorized"] is False and a["gpu_startup_queries_and_run_authorized"] is False
                  and a["expires_at"] is None and spec["status"] == "DRAFT"
                  and spec["per_task_user_execution_authorized"] is False, "non-draft authorization")
        a.update(authorized=True, gpu_startup_queries_and_run_authorized=True, expires_at=cutoff.isoformat())
        files["task_policy.json"] = save(directory / "TASK_POLICY_FINAL_V1.json", projection)
        spec.update(status=READY, per_task_user_execution_authorized=True)
        spec["controls"]["policy"]["sha256"] = files["task_policy.json"]["sha256"]
        files["task_spec.json"] = save(directory / "TASK_SPEC_FINAL_V1.json", spec)
        authorized = ["task_policy.calibration_pilot.authorized",
                      "task_policy.calibration_pilot.gpu_startup_queries_and_run_authorized",
                      "task_policy.calibration_pilot.expires_at", "task_spec.status",
                      "task_spec.per_task_user_execution_authorized", "task_spec.controls.policy.sha256",
                      "plan.payload.files.task_policy.json pin", "plan.payload.files.task_spec.json pin"]
    c.validate_plan(plan)
    c.conflict(policy, plan)
    c.dependencies(policy, plan)
    final = save(directory / "PLAN_FINAL_V1.json", plan)
    approval_record = [pin(ROOT / name) for name in ("USER_APPROVAL_VERBATIM_V1.md", "USER_APPROVAL_FOLLOWUP_V1.md")]
    # Store the original request and the complete question/answer record,
    # distinguishing words in the question from the user's confirmation.
    verbatim = "\n\n".join(Path(record["path"]).read_text(encoding="utf-8").rstrip() for record in approval_record)
    approval = {"schema": c.APPROVAL_SCHEMA, "contract_id": c.CONTRACT, "entry": plan["entry"],
        "action": plan["action"], "attempt_number": 1, "plan_sha256": final["sha256"],
        "request_document_sha256": request_sha, "review_status": "PASS", "review_response": reviews[0],
        "user_approval_verbatim": verbatim, "occupancy_window_id": c.HOLD, "occupancy_hold_user_guaranteed": True,
        "occupancy_released_user_confirmed": False, "vpn_connected_user_confirmed": True, "vpn_evidence": vpn,
        "local_awake_user_confirmed": True, "K_mainline_mutex_released_user_confirmed": True,
        "expires_at": EXPIRY.isoformat(), "server_expires_at": server_expiry.isoformat(), "clock_measurement": clock,
        c.QUIET: int((EXPIRY - c.now()).total_seconds() // 60), c.RUNNING: False, c.GPU_QUIET: False,
        **{name: None for name in c.COEXISTENCE}}
    c.require(c.validate_approval(approval, plan, final["sha256"], request_sha, at_open=True) == cutoff,
              "approval cutoff differs")
    ap = save(directory / "APPROVAL_V1.json", approval)
    binding = {"policy_before_sha256": before, "draft": draft, "final": final, "request": request,
               "reviews": reviews, "user_approval": approval_record, "clock": clock, "network": network,
               "approval": ap, "allowed_changes_applied": ["plan.status", *authorized],
               "server_cutoff": cutoff.isoformat(), "runner_require_escalated": True, "max_runner_invocations": 1,
               "runner_argv": ["python.exe", "-I", "-B", str(HERE / "a4_action_runner_v10.py"),
                               "--policy", str(c.LIVE_POLICY.resolve()), "--plan", final["path"],
                               "--plan-sha256", final["sha256"]]}
    save(directory / "EXECUTION_BINDINGS_V1.json", binding)
    return binding


if __name__ == "__main__":
    print(json.dumps(finalize(sys.argv[1]), indent=2))
