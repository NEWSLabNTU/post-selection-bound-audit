"""Test the formal raw ATTEMPT2 driver and v14 failure-log path without SSH."""
from __future__ import annotations

import ast
from datetime import timedelta
from io import BytesIO
import json
from pathlib import Path
import sys
import time
from types import SimpleNamespace
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import a4_readback_attempt2_v2 as driver
from a4_readback_attempt2_v2 import c, v14
import a4_detached_remote_v8 as remote
from prepare_raw_rerun_v1 import save
from raw_rerun_artifacts_v1 import FAILURE_LOG_CAP, LOG_PATH
from test_raw_rerun_bundle_v1 import fixtures

RAW_LOG = b'{"update":1}\n{"partial":'
EMPTY = {"matches":[],"unreadable":0,"unknown":0,"excluded":[]}


def returned_wire(config, first_wire, scenario, folder):
    """Run real v14 envelope/optional-log collection with a synthetic census and watchdog."""
    row = {key:first_wire[key] for key in (
        "outcome","census","state","state_sha256","watchdog","terminal","terminal_sha256",
        "evidence","completion_absent","launch","launch_sha256")}
    row["evidence"] = dict(row["evidence"])
    if scenario != "unresolved":
        ident = row["state"]["watchdog"]
        row.update(outcome="FAILED",census=dict(EMPTY),
                   watchdog={**config["target"],"attempt":1,"schema":remote.sup.WATCHDOG_SCHEMA,
                             "status":"CLEARED","watchdog":ident,
                             "scans":[{"census":dict(EMPTY,matches=[ident])}],
                             "written_monotonic":remote.proc.times(row["launch"]["origin"],
                                                                  row["launch"]["timeouts"])["hard"]-1})
        if scenario == "dirty":
            row["census"]["unknown"] = 1
        if scenario == "missing_watchdog":
            row["watchdog"] = None
    requested = []

    def snapshot(root,name,cap,deadline):
        assert root == folder and name == LOG_PATH
        assert cap == min(FAILURE_LOG_CAP,config["output_bytes"]) == 44 << 20
        assert time.monotonic() < deadline
        requested.append(name)
        return RAW_LOG

    stream = BytesIO()
    with patch.object(remote,"readback",return_value=row), \
            patch.object(remote.base,"own_root",return_value=folder), \
            patch.object(remote,"snapshot",side_effect=snapshot), \
            patch.object(remote.sys,"stdout",SimpleNamespace(buffer=stream)), \
            patch.dict(remote.os.environ,{"SF_A4_MONOTONIC_ORIGIN":str(time.monotonic())}):
        assert remote.run(config) == 0
    assert requested == ([] if scenario == "unresolved" else [LOG_PATH])
    return stream.getvalue()


def exercise(folder, live, scenario):
    folder.mkdir()
    plan = driver.plan_for_attempt2()
    plan_pin = save(folder / "plan.json",plan)
    policy = folder / "copy.json"
    policy.write_bytes(live)
    original = json.loads(live)
    target,marker = driver.target_for(original,plan)
    old_plan = c.load_plan(driver.FIRST_PLAN)
    first_record = c.record_path(old_plan,driver.FIRST_PLAN,c.LIVE_POLICY.resolve())
    first_wire = json.loads((first_record / "stdout.bin").read_bytes())
    request = folder / "request.md"
    request.write_bytes(b"SYNTHETIC TEST ONLY\n")
    review = folder / "review.md"
    review.write_bytes(b"VERDICT: PASS\nSYNTHETIC TEST ONLY\n")
    stamp = c.now()
    expiry = (stamp+timedelta(minutes=30)).isoformat()
    clock = save(folder / "clock.json", {
        "schema":"skillformer_server_clock_offset_measurement_v1","contract_id":c.CONTRACT,
        "round_trip_seconds":1.0,"server_clock_offset_seconds":0,"local_before_utc":stamp.isoformat()})
    vpn = save(folder / "vpn.json", {"argv":["rasdial"],"exit_code":0,"method_sha256":c.VPN_METHOD_SHA,
        "require_escalated":True,"stdout":"Connected to\nNEWSLAB442\n","observed_at_utc":stamp.isoformat()})
    approval_value = {
        "schema":c.APPROVAL_SCHEMA,"contract_id":c.CONTRACT,"attempt_number":2,"action":driver.ACTION,
        "entry":driver.ENTRY,"plan_sha256":plan_pin["sha256"],"request_document_sha256":c.sha(request),
        "review_status":"PASS","review_response":driver.pin(review,c.sha(review)),
        "user_approval_verbatim":"\n".join((f"SYNTHETIC {chr(96)}{driver.ENTRY}{chr(96)} ATTEMPT2",
            plan_pin["sha256"],driver.FIRST_PLAN["sha256"],driver.FIRST_ACCEPTANCE["sha256"],
            driver.TARGET_MARKER,c.PROC_SCOPE,c.UNKNOWN_SCOPE,c.LOG_SCOPE)),
        "occupancy_window_id":c.HOLD,"occupancy_hold_user_guaranteed":True,
        "occupancy_released_user_confirmed":False,"vpn_connected_user_confirmed":True,"vpn_evidence":vpn,
        "local_awake_user_confirmed":True,"K_mainline_mutex_released_user_confirmed":True,
        "expires_at":expiry,"server_expires_at":expiry,"clock_measurement":clock,
        c.QUIET:60,c.RUNNING:False,c.GPU_QUIET:False,**dict.fromkeys(c.COEXISTENCE),
    }
    approval = save(folder / "approval.json",approval_value)
    argv = ["--policy",str(policy),"--plan",plan_pin["path"],"--plan-sha256",plan_pin["sha256"]]
    approval_args = ["--approval",approval["path"],"--approval-sha256",approval["sha256"]]
    request_args = ["--request",str(request),"--request-sha256",c.sha(request)]

    def gate(mode,*extra,suffix=""):
        return driver.main([mode,*argv,"--before-sha256",c.sha(policy),
                            "--audit",str(folder / (mode+suffix+".json")),*extra])

    if scenario == "clear":
        wrong = save(folder / "wrong.json",dict(approval_value,attempt_number=1))
        assert gate("prepare",*request_args,"--approval",wrong["path"],
                    "--approval-sha256",wrong["sha256"],suffix="-wrong") == 2
        assert policy.read_bytes() == live
    assert gate("prepare",*request_args,*approval_args) == 0
    assert gate("open",*approval_args) == 0
    assert driver.main(["run",*argv]) == 2  # Copies require injected Popen.
    calls = []
    approval_cutoff = driver.approval_cutoff(approval_value,plan,plan_pin,driver.pin(request,c.sha(request)),at_open=False)
    config = v14.config_for(plan,plan_pin["sha256"],approval_cutoff,target,marker,launch_sha=driver.LAUNCH_SHA)
    wire = b"" if scenario == "timeout" else returned_wire(config,first_wire,scenario,folder)

    def injected(ssh_argv,**kwargs):
        assert ssh_argv[-1] == v14.command(old_plan) and kwargs["shell"] is False
        calls.append(ssh_argv)

        def inspect(script):
            call = ast.parse(script).body[-1].exc.args[0]
            cfg = json.loads(ast.literal_eval(call.args[0].args[0]))
            baseline = v14.config_for(old_plan,driver.FIRST_PLAN["sha256"],c.instant(cfg["cutoff"]),
                                      target,marker,launch_sha=driver.LAUNCH_SHA)
            assert cfg == dict(baseline,plan_sha256=plan_pin["sha256"]) == config
            assert script == v14.payload_for(old_plan,cfg)

        timeout = scenario == "timeout"
        return fixtures.legacy.FakePopen(wire,b"synthetic SSH timeout\n" if timeout else b"",
                                        255 if timeout else 0,inspect)

    passed = scenario in {"unresolved","clear"}
    assert driver.main(["run",*argv],popen=injected) == (0 if passed else 2)
    assert driver.main(["run",*argv],popen=injected) == 2 and len(calls) == 1
    opened = folder / "open.json"
    assert gate("close","--open-audit",str(opened),"--open-audit-sha256",c.sha(opened),
                "--execution-started","yes") == 0
    assert gate("record-result") == 0
    row = c.read_policy(policy)[0][driver.ENTRY]
    assert row["status"] == ("READBACK_PASS" if passed else "READBACK_FAILED")
    assert row["prior_attempt"]["entry"] == original[driver.ENTRY]
    assert driver.locked(row) and row["attempts_started"] == 2 and row["hold_released_by_gate"] is False
    assert c.read_policy(policy)[0][target["entry"]] == original[target["entry"]]
    record = driver.record_path(plan_pin,policy)
    summary = c.json_pin(driver.pin(record / "SUMMARY.json",row["result_summary_sha256"]))
    assert summary["attempt_number"] == 2
    released = scenario == "clear"
    if released:
        assert row["readback_result"]["outcome"] == "FAILED"
        assert row["readback_result"]["zeroed_gradient_log_status"] == "FAILURE_RAW_BYTES"
        assert row["readback_result"]["zeroed_gradient_log_sha256"] == c.digest(RAW_LOG)
        assert "eligible_for_u" not in row["readback_result"]
        assert (record / "RETURNED" / LOG_PATH).read_bytes() == RAW_LOG
        assert gate("reconcile") == 0
    else:
        assert gate("reconcile") == 2
        assert not (record / "RETURNED" / LOG_PATH).exists()
        if scenario == "unresolved":
            assert row["readback_result"]["outcome"] == "UNRESOLVED"
        if scenario == "dirty":
            assert "terminal process absence unproven" in summary["error"]
        if scenario == "timeout":
            assert summary["ssh_exit"] == 255
    after = c.read_policy(policy)[0]
    assert after[target["entry"]]["remote_occupancy"] == ("RELEASED" if released else "LAUNCHED")
    assert {k:v for k,v in after.items() if k not in {driver.ENTRY,target["entry"]}} == {
        k:v for k,v in original.items() if k not in {driver.ENTRY,target["entry"]}}
    assert gate("prepare",*request_args,*approval_args,suffix="-again") == 2
    assert gate("open",*approval_args,suffix="-again") == 2
    return dict(status=row["status"],ssh_popen_injected=len(calls),occupancy=after[target["entry"]]["remote_occupancy"],
                failure_raw_bytes= released,hold_released=False)


if __name__ == "__main__":
    live = c.LIVE_POLICY.read_bytes()
    prereg = (c.LIVE_POLICY.parent / "preregistration.json").read_bytes()
    first_plan = c.load_plan(driver.FIRST_PLAN)
    first_root = c.record_path(first_plan,driver.FIRST_PLAN,c.LIVE_POLICY.resolve())
    originals = {p:c.sha(p) for p in (first_root/"SUMMARY.json",first_root/"stdout.bin",
                                     Path(driver.FIRST_ACCEPTANCE["path"]))}
    root = HERE / "test-evidence" / f"R{time.time_ns():x}"
    root.mkdir()
    result = {mode:exercise(root / name,live,mode) for name,mode in (
        ("c","clear"),("u","unresolved"),("d","dirty"),("w","missing_watchdog"),("t","timeout"))}
    assert c.LIVE_POLICY.read_bytes() == live
    assert (c.LIVE_POLICY.parent / "preregistration.json").read_bytes() == prereg
    assert all(c.sha(p) == sha for p,sha in originals.items())
    summary = dict(status="PASS_LOCAL_ONLY",results=result,real_ssh_invocations=0,
                   policy_and_preregistration_unchanged=True,attempt1_evidence_unchanged=True)
    print(json.dumps(save(root / "SUMMARY.json",summary)))

