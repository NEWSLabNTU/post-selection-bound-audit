"""Finalize one authorized action locally after its recorded network preflight."""
from datetime import timedelta
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
HERE = ROOT.parent
sys.path.insert(0, str(HERE))
import a4_action_common_v11 as c
from a4_action_wire_v3 import canonical, instant
from prepare_a4_detached_r1_drafts_v1 import READY, save

REVIEW = {
    "CLAUDE_PIDFD_COMPAT_REVIEW_V1.md": "54004391f30601603c2b153ad339a99c7f8ca421dbe4fe8ed19ec080eaf5b640",
    "CLAUDE_DETACHED_SCAN_REVIEW_V1.md": "d063fb8b4c14cd060a52a36570c5e7877b5b04d7861a563cefa49b842a431cfb",
    "CLAUDE_DETACHED_LAUNCH_DELIVERY_REVIEW_V1.md": "90298864fd181369ffbc0bb8454c90133a4597b264f270c98e889e83fc6830d2",
    "CLAUDE_DETACHED_R1_AND_DRAFTS_REVIEW_V1.md": "f0751b9804f1e2eac3f029c152a801f9ba3cc7f1083568834e2e04bf72147ce5",
}
DRAFTS = {
    "UPLOAD": ("DIAGNOSTIC_BUNDLE_UPLOAD", "29f42bc577215c9f6ba3b19133d6f1da986c2db03a2e82473fa14bdd5c5e53d1",
               "d35c418113d2f33c93a31b286de7552210024f343acf552e21fae685ff0ab7af"),
    "LAUNCH": ("DIAGNOSTIC_RAW_LAUNCH", "7f915958aa211e0e6d0dd6daeb61117c87f0b939c476576aad11ca444258c9b6",
               "48a43b34a09eb7a25f943178b32cafb8c166206e2b633ab3bd5c3c21908b66dc"),
}
CLOCK_PATH = HERE.parent / "CLOCK_GENERIC_V1/scaleout_clock_remeasure_a4up1106b/CLOCK_MEASURE_ATTEMPT1/clock_measurement.json"
CLOCK_SHA = "425f368f272f4951c519a95ae228881c51b773f68a65d7a00da6cee454b15d3f"
EXPIRY = instant("2026-11-07T12:00:00+08:00")


def pin(path, expected=None):
    sha = c.sha(path)
    c.require(expected is None or expected == sha, "pin differs: " + path.name)
    return {"path": str(path.resolve()), "sha256": sha}


def require_previous(policy, stage, before_sha):
    decision = c.json_pin(pin(ROOT / "DISPOSITION_ACCEPTANCE_V1.json"))
    old = policy["a4_raw_diag_task_20261106_v1"]
    c.require(decision["status"] == "PASS" and old["status"] == "LAUNCH_REFUSED"
              and old["remote_occupancy"] == "RELEASED_NEVER_STARTED_BY_CODE_PATH"
              and old["remote_occupancy_release_basis"]["review"]["sha256"] == REVIEW["CLAUDE_PIDFD_COMPAT_REVIEW_V1.md"],
              "old diagnostic occupancy disposition differs")
    if stage == "UPLOAD":
        c.require(before_sha == decision["policy_sha256"], "policy changed after local disposition")
    else:
        c.require(policy.get("a4_raw_diag_bundle_20261106_v2", {}).get("status") == "PASS",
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
    require_previous(policy, stage, before)
    reviews = [pin(HERE / name, sha) for name, sha in REVIEW.items()]
    stem, draft_sha, request_sha = DRAFTS[stage]
    draft = pin(HERE / "PIDFD_DRAFTS_V1" / (stem + "_PLAN_DRAFT_V3.json"), draft_sha)
    request = pin(HERE / "PIDFD_DRAFTS_V1" / (stem + "_APPROVAL_REQUEST_DRAFT_V3.md"), request_sha)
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
    approval_record = [
        pin(ROOT / "USER_APPROVAL_VERBATIM_V1.md"),
        pin(HERE / "DETACHED_SCAN_EXECUTION_V1/USER_APPROVAL_FOLLOWUP_V1.md",
            "95640771078e7cd9fb563a667293055f65902abc038513e3505151f3c3eed408"),
    ]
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
               "runner_argv": ["python.exe", "-I", "-B", str(HERE / "a4_action_runner_v11.py"),
                               "--policy", str(c.LIVE_POLICY.resolve()), "--plan", final["path"],
                               "--plan-sha256", final["sha256"]]}
    save(directory / "EXECUTION_BINDINGS_V1.json", binding)
    return binding


if __name__ == "__main__":
    print(json.dumps(finalize(sys.argv[1]), indent=2))
