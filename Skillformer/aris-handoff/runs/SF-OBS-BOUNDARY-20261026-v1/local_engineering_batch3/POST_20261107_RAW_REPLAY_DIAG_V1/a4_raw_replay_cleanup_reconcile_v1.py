"""Preview the one historical occupancy reconciliation on a local policy copy."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_readback_attempt2_v1 as attempt2
import a4_detached_accept_v6 as accept
from a4_action_wire_v3 import canonical, digest, instant, read_file, require

c = attempt2.c
TARGET = "a4_raw_replay_task_20261107_v2"
PLAN = attempt2.pin(HERE / "READBACK_ATTEMPT2_BINDING_V1/REPLAY_READBACK_ATTEMPT2_FINAL_V1.json",
                    "1adae4582bdec51666835a392066b9c80b5a3044d62869ce4c6e7de12c26303f")
READBACK = attempt2.pin(HERE / "READBACK_ATTEMPT2_EXECUTION_V1/ACCEPTANCE_V1.json",
                        "bb112ea9442a5b3863fc7601c1b846b27b07e98fdd5d5f26c677998f6d6b3591")
LAUNCH = attempt2.pin(HERE / "LAUNCH_EXECUTION_V2/ACCEPTANCE_V1.json",
                      "c2abd92f1ff1f91657ce32b13b72ac31d3fb343efcea6544a74a1bd6844fd551")
AUDIT_SCHEMA = "skillformer_a4_replay_cleanup_reconcile_preview_v1"
FIELD = "cleanup_reconciled_by_evidence"


def cleanup_proof(wire, target, target_plan, files):
    """Verify clearance and file completeness without inventing a terminal receipt."""
    require(wire["outcome"] == "UNRESOLVED" and wire["terminal"] is None
            and wire["terminal_sha256"] is None, "historical readback outcome differs")
    require(accept.validate_census(wire["census"]), "independent ATTEMPT2 scan is not 0/0/0")
    state, launch, watchdog = (wire[key] for key in ("state", "launch", "watchdog"))
    accept.validate_state(state, target)
    require(state["status"] == "CLEANUP_UNVERIFIED"
            and digest(canonical(state)) == wire["state_sha256"], "historical supervisor state differs")
    accept.remote.bind(launch, target)
    accept.remote.bind(watchdog, target)
    require(launch["schema"] == accept.remote.LAUNCH_SCHEMA
            and launch["remote_root"] == target["remote_root"]
            and digest(canonical(launch)) == wire["launch_sha256"] == attempt2.LAUNCH_SHA
            and launch["limits"] == target_plan["limits"]
            and launch["timeouts"] == accept.timeouts(target_plan["limits"]), "launch evidence differs")
    limits = accept.proc.times(launch["origin"], launch["timeouts"])
    require(watchdog["schema"] == accept.sup.WATCHDOG_SCHEMA and watchdog["status"] == "CLEARED"
            and launch["origin"] <= watchdog["written_monotonic"] < limits["hard"]
            and watchdog["scans"], "watchdog CLEARED proof is missing or out of budget")
    identity = watchdog["watchdog"]
    proof = watchdog["scans"][-1]["census"]
    accept.validate_census(proof)
    require(identity["pid"] == identity["session"] and accept.proc.same_instance(identity, state["watchdog"])
            and accept.proc.clear(proof, (identity,)), "watchdog last scan does not prove clearance")
    require(instant(watchdog["written_at_utc"]) <= instant(wire["started_at_utc"]),
            "ATTEMPT2 did not follow watchdog clearance")
    worker = json.loads(files["stdout.bin"])
    c.exact(worker, {"status", "replay_sha256", "gpu_checks_sha256"}, "worker stdout fields")
    shas = {name: digest(files[name]) for name in accept.FILES}
    require(worker["status"] == "REPLAY_COMPLETE" and worker["replay_sha256"] == shas,
            "worker REPLAY_COMPLETE or replay SHA differs")
    return {"watchdog_sha256": digest(canonical(watchdog)), "watchdog_status": "CLEARED",
            "census_counts": {"matches": 0, "unreadable": 0, "unknown": 0},
            "worker_stdout_sha256": digest(files["stdout.bin"]), "replay_sha256": shas}


def verify_registered(policy):
    plan = attempt2.load_plan(PLAN)
    target_plan, marker = attempt2.target_for(policy, plan)
    target = attempt2.v13.target_identity(plan, target_plan, PLAN["sha256"], marker)
    row, readback = policy[TARGET], policy[attempt2.ENTRY]
    launch, acceptance = c.json_pin(LAUNCH), c.json_pin(READBACK)
    require(target["entry"] == TARGET and attempt2.locked(row)
            and row["status"] == "LAUNCHED" and row["active_action"] is None
            and row.get("terminal_by_readback") is None and FIELD not in row
            and launch["entry"] == TARGET and launch["attempt_number"] == 1
            and launch["marker"] == marker and launch["launch_result"] == row["launch_result"]
            and launch["status"] == "LAUNCHED" and row["hold_released_by_gate"] is launch["hold_released"] is False,
            "registered launch is not the locked historical replay")
    require(attempt2.locked(readback) and readback["active_action"] is None
            and readback["plan"] == PLAN and readback["attempt_number"] == readback["attempts_started"] == 2
            and readback["completed_action"] == attempt2.ACTION and readback["status"] == acceptance["status"] == "READBACK_PASS"
            and readback["readback_result"] == acceptance["readback_result"]
            and readback["result_summary_sha256"] == acceptance["runner_summary"]["sha256"]
            and readback["hold_released_by_gate"] is acceptance["hold_released"] is False
            and acceptance["attempt_number"] == 2 and acceptance["entry"] == attempt2.ENTRY
            and acceptance["ssh_exit"] == 0 and acceptance["target_entry"] == TARGET
            and acceptance["target_marker"] == marker and acceptance["outcome"] == "UNRESOLVED"
            and acceptance["reconcile_audit"] is None, "registered ATTEMPT2 evidence differs")
    for record in (launch, acceptance):
        for field in ("close_audit", "result_audit", "runner_summary"):
            c.read_pin(record[field])
    record = attempt2.record_path(PLAN, c.LIVE_POLICY.resolve())
    raw = read_file(record / "stdout.bin", plan["limits"]["return_bytes"])
    require(len(raw) == acceptance["return_bytes"] and digest(raw) == acceptance["receipt_sha256"],
            "registered ATTEMPT2 receipt differs")
    status, result = attempt2.verified_result(record, plan, PLAN, target_plan, marker,
                                               acceptance["runner_summary"])
    require(status == readback["status"] and result == readback["readback_result"],
            "ATTEMPT2 wire revalidation differs")
    wire = json.loads(raw)
    _, _, files, _ = attempt2.v13.validate(raw, plan, PLAN["sha256"], target_plan, marker, 0,
                                             launch_sha=attempt2.LAUNCH_SHA)
    for name in accept.FILES:
        pin = acceptance["diagnostics"][name]
        require(pin["size_bytes"] == len(files[name]) and pin["sha256"] == digest(files[name]),
                "ATTEMPT2 diagnostic acceptance differs")
    return dict(cleanup_proof(wire, target, target_plan, files), marker=marker,
                launch_acceptance=LAUNCH, readback_acceptance=READBACK,
                readback_receipt_sha256=digest(raw), readback_attempt=2, outcome_preserved="UNRESOLVED",
                occupancy_only=True, hold_id=c.HOLD, hold_released=False,
                eligible_for_u=False, unlocks_output_only=False)


def preview(policy_path, audit_path, expected_sha):
    root = (HERE / "test-evidence").resolve()
    policy_path, audit_path = policy_path.resolve(strict=True), audit_path.resolve()
    require(policy_path != c.LIVE_POLICY.resolve() and policy_path.is_relative_to(root)
            and audit_path.parent == policy_path.parent and audit_path != policy_path,
            "this preview writes only a policy copy and audit under test-evidence")
    policy, sha = c.read_policy(policy_path)
    require(sha == expected_sha, "policy copy SHA differs")
    proof = verify_registered(policy)
    writer = c.load_exact(c.TOOLS / "update_execution_policy_gate_v8.py", c.GATE_WRITER_SHA,
                          "_a4_cleanup_preview_writer")
    writer.POLICY_ENTRY, writer.AUDIT_SCHEMA, writer.AUTHORIZATION_SWITCHES = TARGET, AUDIT_SCHEMA, c.ALL_AUTH

    def build(before):
        require(before == policy[TARGET], "target policy changed during verification")
        return dict(before, remote_occupancy="RELEASED", **{FIELD: proof}), {
            "preview_only": True, "hold_released": False, "evidence": proof}

    return writer.write_entry(policy_path, audit_path, expected_sha, "cleanup-reconcile-preview", build)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--policy", type=Path, required=True)
    parser.add_argument("--before-sha256", required=True)
    parser.add_argument("--audit", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        audit = preview(args.policy, args.audit, args.before_sha256)
        print(audit["policy_sha256_after"])
        return 0
    except (OSError, ValueError, KeyError, TypeError, IndexError) as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
