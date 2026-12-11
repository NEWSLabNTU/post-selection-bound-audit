"""Bind recorded network preflight and explicit user approval to one final plan."""
import json
import re
import sys
from datetime import timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from prepare_native_execution_v1 import HERE, NATIVE, SHARED, DEADLINE, EXPIRY, c, now, pin, save


def main(label):
    assert label in ("UPLOAD", "RAW")
    prep = c.json_pin(pin(HERE / "LOCAL_PREPARATION_V1.json",
                          "5b1e91c5b56a3a7c034053d07843424152972db55ec628fb436361d34c12cc95"))
    plan_pin = prep["upload_plan" if label == "UPLOAD" else "raw_plan"]
    plan = c.load_plan(plan_pin)
    net_pin = pin(HERE / (label + "_NETWORK_INPUT_V1.json"))
    net = json.loads(c.read_pin(net_pin))
    dial = net["rasdial"]
    ping = net["first_ping"] if net["refresh"] is None else net["refresh"]["second_ping"]
    assert net["status"] == "PASS" and dial["exit_code"] == 0 and dial["argv"] == ["rasdial"]
    assert re.search(r"(?m)^\s*NEWSLAB442\s*$", dial["output"])
    assert ping["argv"] == ["ping", "-n", "4", "10.4.42.243"]
    assert re.search(r"(?im)^Reply from 10\.4\.42\.243:.*\bTTL=\d+", ping["output"])
    vpn = save(HERE / (label + "_VPN_EVIDENCE_V1.json"), {
        "argv": ["rasdial"], "exit_code": 0, "stdout": dial["output"], "require_escalated": True,
        "observed_at_utc": dial["after"]["current_time"].replace(" ", "T", 1).replace(" UTC", "+00:00"),
        "method_sha256": c.VPN_METHOD_SHA,
    })
    live, current = c.read_policy(c.LIVE_POLICY)
    assert plan["entry"] not in live and not c.record_path(plan, plan_pin, c.LIVE_POLICY.resolve()).exists()
    c.conflict(live, plan)
    if label == "UPLOAD":
        assert current == prep["before_policy_sha256"]
        assert "a4_raw_task_20261106_v1" not in live
    else:
        assert now() < DEADLINE
        c.dependencies(live, plan)
    quiet = int((EXPIRY - now()).total_seconds() // 60)
    request = prep["basis"]["delivery_request"]
    review = prep["basis"]["fix2_review"]
    verbatim = c.read_pin(prep["basis"]["verbatim"]).decode("utf-8").rstrip("\r\n")
    approval = {
        "schema": c.APPROVAL_SCHEMA, "contract_id": c.CONTRACT, "attempt_number": 1,
        "entry": plan["entry"], "action": plan["action"], "plan_sha256": plan_pin["sha256"],
        "request_document_sha256": request["sha256"], "review_status": "PASS", "review_response": review,
        "user_approval_verbatim": verbatim, "occupancy_window_id": "read2-final-20261105-hold",
        "occupancy_hold_user_guaranteed": True, "occupancy_released_user_confirmed": False,
        "vpn_connected_user_confirmed": True, "vpn_evidence": vpn, "local_awake_user_confirmed": True,
        "K_mainline_mutex_released_user_confirmed": True, "expires_at": prep["expires_at"],
        "server_expires_at": prep["server_expires_at"], "clock_measurement": prep["clock"], c.QUIET: quiet,
        c.RUNNING: False, c.GPU_QUIET: False, **{key: None for key in c.COEXISTENCE},
    }
    cutoff = c.validate_approval(approval, plan, plan_pin["sha256"], request["sha256"], at_open=True)
    approval_pin = save(HERE / (label + "_APPROVAL_V1.json"), approval)
    argv = [sys.executable, "-I", "-B", str(SHARED / "a4_action_runner_v6.py"), "--policy", str(c.LIVE_POLICY),
            "--plan", plan_pin["path"], "--plan-sha256", plan_pin["sha256"]]
    method = {
        "entry": plan["entry"], "action": plan["action"], "attempt": 1, "argv": argv, "require_escalated": True,
        "gate": pin(SHARED / "a4_action_gate_v6.py"), "runner": pin(SHARED / "a4_action_runner_v6.py"),
        "policy": {"path": str(c.LIVE_POLICY), "sha256": current}, "plan": plan_pin, "approval": approval_pin,
        "request": request, "basis": prep["basis"], "clock": prep["clock"], "network": net_pin, "vpn": vpn,
        "field_diff": prep["field_diff"], "raw_preflight": prep["raw_preflight"], "quiet_minutes": quiet,
        "created_at_utc": now().astimezone(timezone.utc).isoformat(), "expires_at": prep["expires_at"],
        "server_cutoff": cutoff.isoformat(), "raw_open_deadline": prep["raw_open_deadline"],
        "retry": False, "cleanup": False, "automatic_reconnect": False, "hold_released": False,
    }
    if label == "RAW":
        method.update(spec=prep["raw_spec"], projection=prep["projection"], training_request=prep["training_request"],
                      upload_record_result=pin(HERE / "UPLOAD_RECORD_RESULT_AUDIT_V1.json"))
    print(json.dumps(save(HERE / (label + "_EXECUTION_METHOD_V1.json"), method)))


if __name__ == "__main__":
    main(sys.argv[1])
