"""Exercise the ATTEMPT2 entry point with policy copies and injected SSH."""
import ast
from datetime import timedelta
import json
from pathlib import Path
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_readback_attempt2_v1 as driver
from a4_readback_attempt2_v1 import c, v13
import a4_detached_remote_v6 as remote
from prepare_raw_replay_drafts_v2 import save

sys.path.insert(0, str(HERE.parent / "POST_20261106_A4_GAPS_V1"))
from test_a4_action_chain_v2 import FakePopen


def exercise(folder, live, *, failed):
    folder.mkdir()
    plan = driver.plan_for_attempt2()
    plan_pin = save(folder / "plan.json", plan)
    policy = folder / "copy.json"
    policy.write_bytes(live)
    original = json.loads(live)
    target, marker = driver.target_for(original, plan)
    old_plan = c.load_plan(driver.FIRST_PLAN)
    request = folder / "request.md"
    request.write_bytes(b"SYNTHETIC TEST ONLY\n")
    review = folder / "review.md"
    review.write_bytes(b"VERDICT: PASS\nSYNTHETIC TEST ONLY\n")
    stamp = c.now()
    expiry = (stamp + timedelta(minutes=20)).isoformat()
    clock = save(folder / "clock.json", {
        "schema": "skillformer_server_clock_offset_measurement_v1", "contract_id": c.CONTRACT,
        "round_trip_seconds": 1.0, "server_clock_offset_seconds": 0, "local_before_utc": stamp.isoformat(),
    })
    vpn = save(folder / "vpn.json", {"argv": ["rasdial"], "exit_code": 0, "method_sha256": c.VPN_METHOD_SHA,
        "require_escalated": True, "stdout": "Connected to\nNEWSLAB442\n", "observed_at_utc": stamp.isoformat()})
    approval_value = {
        "schema": c.APPROVAL_SCHEMA, "contract_id": c.CONTRACT, "attempt_number": 2,
        "action": driver.ACTION, "entry": driver.ENTRY, "plan_sha256": plan_pin["sha256"],
        "request_document_sha256": c.sha(request), "review_status": "PASS",
        "review_response": driver.pin(review, c.sha(review)),
        "user_approval_verbatim": "\n".join((f"SYNTHETIC `{driver.ENTRY}` ATTEMPT2",
            plan_pin["sha256"], driver.FIRST_ACCEPTANCE["sha256"], c.PROC_SCOPE, c.RETURN_SCOPE)),
        "occupancy_window_id": c.HOLD, "occupancy_hold_user_guaranteed": True,
        "occupancy_released_user_confirmed": False, "vpn_connected_user_confirmed": True, "vpn_evidence": vpn,
        "local_awake_user_confirmed": True, "K_mainline_mutex_released_user_confirmed": True,
        "expires_at": expiry, "server_expires_at": expiry, "clock_measurement": clock,
        c.QUIET: 60, c.RUNNING: False, c.GPU_QUIET: False, **{key: None for key in c.COEXISTENCE},
    }
    approval = save(folder / "approval.json", approval_value)
    argv = ["--policy", str(policy), "--plan", plan_pin["path"], "--plan-sha256", plan_pin["sha256"]]
    approval_args = ["--approval", approval["path"], "--approval-sha256", approval["sha256"]]
    prepare_args = ["--request", str(request), "--request-sha256", c.sha(request), *approval_args]

    def gate(mode, *extra, suffix=""):
        return driver.main([mode, *argv, "--before-sha256", c.sha(policy),
                            "--audit", str(folder / (mode + suffix + ".json")), *extra])

    wrong = save(folder / "wrong_approval.json", dict(approval_value, attempt_number=1))
    assert gate("prepare", *prepare_args[:4], "--approval", wrong["path"],
                "--approval-sha256", wrong["sha256"], suffix="-wrong") == 2
    assert policy.read_bytes() == live
    assert gate("prepare", *prepare_args) == 0
    assert gate("open", *approval_args) == 0
    assert driver.main(["run", *argv]) == 2  # copies require an injected Popen

    calls = []
    diagnostics = {"replay/steps.jsonl": b'{"step":14401}\n'}
    wire = c.canonical({
        "schema": remote.WIRE_SCHEMA, "entry": driver.ENTRY, "action": driver.ACTION,
        "plan_sha256": plan_pin["sha256"],
        "target": v13.target_identity(plan, target, plan_pin["sha256"], marker),
        "started_at_utc": stamp.isoformat(), "finished_at_utc": stamp.isoformat(),
        "outcome": "UNRESOLVED", "reason": "synthetic", "evidence": {},
        "diagnostic_evidence": {name: remote.base.encode_artifact(raw) for name, raw in diagnostics.items()},
    })

    def injected(argv, **kwargs):
        assert argv[-1] == v13.command(old_plan) and kwargs["shell"] is False
        calls.append(argv)

        def inspect(script):
            call = ast.parse(script).body[-1].exc.args[0]
            cfg = json.loads(ast.literal_eval(call.args[0].args[0]))
            baseline = v13.config_for(old_plan, driver.FIRST_PLAN["sha256"], c.instant(cfg["cutoff"]),
                                      target, marker, launch_sha=driver.LAUNCH_SHA)
            assert cfg == dict(baseline, plan_sha256=plan_pin["sha256"])
            assert script == v13.payload_for(old_plan, cfg)

        return FakePopen(b"" if failed else wire, b"synthetic SSH timeout\n" if failed else b"",
                         255 if failed else 0, inspect)

    assert driver.main(["run", *argv], popen=injected) == (2 if failed else 0)
    assert driver.main(["run", *argv], popen=injected) == 2 and len(calls) == 1
    assert gate("close", "--open-audit", str(folder / "open.json"),
                "--open-audit-sha256", c.sha(folder / "open.json"), "--execution-started", "yes") == 0
    assert gate("record-result") == 0
    assert gate("reconcile") == 2
    assert gate("prepare", *prepare_args, suffix="-again") == 2
    assert gate("open", *approval_args, suffix="-again") == 2
    after = c.read_policy(policy)[0]
    row = after.pop(driver.ENTRY)
    assert after == {key: value for key, value in original.items() if key != driver.ENTRY}
    assert row["prior_attempt"]["entry"] == original[driver.ENTRY]
    assert driver.locked(row) and row["attempts_started"] == 2 and row["hold_released_by_gate"] is False
    record = driver.record_path(plan_pin, policy)
    summary = c.json_pin(driver.pin(record / "SUMMARY.json", row["result_summary_sha256"]))
    assert summary["attempt_number"] == 2
    if failed:
        assert row["status"] == "READBACK_FAILED" and summary["ssh_exit"] == 255
    else:
        assert row["status"] == "READBACK_PASS" and row["readback_result"]["outcome"] == "UNRESOLVED"
        for name, raw in diagnostics.items():
            assert (record / "RETURNED" / name).read_bytes() == raw
    return {"status": row["status"], "ssh_calls": len(calls), "hold_released": False,
            "occupancy": after[target["entry"]]["remote_occupancy"]}


if __name__ == "__main__":
    live = c.LIVE_POLICY.read_bytes()
    first_summary = c.json_pin(driver.FIRST_ACCEPTANCE)["runner_summary"]
    root = HERE / "test-evidence" / f"RB2_{time.time_ns():x}"
    root.mkdir()
    result = {"synthetic_policy_copies": True,
              "ssh_timeout": exercise(root / "fail", live, failed=True),
              "unresolved": exercise(root / "read", live, failed=False)}
    c.read_pin(first_summary)
    assert c.LIVE_POLICY.read_bytes() == live
    print(json.dumps(save(root / "SUMMARY.json", result)))
