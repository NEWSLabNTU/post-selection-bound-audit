"""Real gate/runner boundary and result validation for the bracket chain."""
import base64
import copy
import json
import os
import shutil
import subprocess
import sys
import uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
sys.path.insert(0, str(HERE))

import k_select_common_v3 as c
import k_select_runner_v3 as runner


def write(path, value):
    path.write_bytes(c.canon(value))
    return {"path": str(path.resolve()), "sha256": c.sha(path)}


def cli(script, args, expected, prefix, timeout=240):
    result = subprocess.run(
        [sys.executable, "-I", "-B", str(script), *map(str, args)],
        env=dict(os.environ, CUDA_VISIBLE_DEVICES=""),
        capture_output=True,
        timeout=timeout,
    )
    prefix.with_suffix(".out").write_bytes(result.stdout)
    prefix.with_suffix(".err").write_bytes(result.stderr)
    assert result.returncode == expected, (result.returncode, result.stderr)
    return result


def main():
    (HERE / "test-evidence").mkdir(exist_ok=True)
    bootstrap = cli(
        HERE / "test_k_bracket_worker_v1.py", [], 0,
        HERE / "test-evidence" / "chain_bootstrap", timeout=300)
    worker_evidence = Path(bootstrap.stdout.decode().strip()).resolve()
    evidence = HERE / "test-evidence" / ("CHAIN_V3_" + uuid.uuid4().hex[:8])
    evidence.mkdir()
    uploaded = worker_evidence / "uploaded"
    spec_path = uploaded / "spec_v3.json"
    spec = json.loads(spec_path.read_bytes())
    worker_report = (worker_evidence / "worker.out").read_bytes()
    worker_value = json.loads(worker_report)

    # The remote upload closure is exactly the worker spec's fixed module set.
    uploads = {}
    for name in spec["module_sha256"]:
        path = uploaded / name
        assert path.is_file() and c.sha(path) == spec["module_sha256"][name]
        uploads[name] = {"path": str(path.resolve()), "sha256": c.sha(path)}
    uploads["spec.json"] = {
        "path": str(spec_path.resolve()), "sha256": c.sha(spec_path)}
    dependency_lock = write(
        evidence / "dependency_lock.json",
        {name: item["sha256"] for name, item in uploads.items()
         if name != "spec.json"})
    request = evidence / "request.md"
    request.write_bytes(b"SYNTHETIC bounded K bracket request only\n")
    entry = "k_bracket_test_" + uuid.uuid4().hex[:8]
    remote_root = c.WORK + "/k_bracket_20261105_local_boundary"
    plan = {
        "schema": "skillformer_k_bracket_plan_v1",
        "status": "READY_FOR_SEPARATE_USER_APPROVAL",
        "entry": entry,
        "action": "read",
        "upload_entry": "k_bracket_test_upload",
        "remote_root": remote_root,
        "chain_sha256": {name: c.sha(HERE / name) for name in c.FILES},
        "reader_seconds": 120,
        "report_cap_bytes": c.REPORT_CAP,
        "wire_cap_bytes": c.WIRE_CAP,
        "reader_spec": uploads["spec.json"],
        "dependency_lock": dependency_lock,
        "uploads": uploads,
    }
    plan_pin = write(evidence / "plan.json", plan)

    policy_path = evidence / "policy.json"
    shutil.copyfile(ROOT / "aris-handoff" / "config" / "execution_policy.json",
                    policy_path)
    policy = json.loads(policy_path.read_bytes())
    for name, value in policy.items():
        if isinstance(value, dict) and name.startswith((
                "scaleout_batch_", "k_read1_", "k_read2_", "k_select_",
                "k_bracket_")):
            value["execution_forbidden"] = True
            for key in list(value):
                if key.endswith("_authorized"):
                    value[key] = False
    policy["k_bracket_test_upload"] = {
        "status": "PASS", "remote_root": remote_root,
        "spec_sha256": uploads["spec.json"]["sha256"],
        "execution_forbidden": True,
    }
    policy_path.write_bytes(c.canon(policy))

    def gate(mode, extra, label, expected=0):
        return cli(
            HERE / "k_select_gate_v3.py",
            [mode, "--policy", policy_path, "--before-sha256", c.sha(policy_path),
             "--plan", plan_pin["path"], "--plan-sha256", plan_pin["sha256"],
             "--audit", evidence / (label + ".audit.json"), *extra],
            expected, evidence / label)

    gate("init", ["--request", request, "--request-sha256", c.sha(request)],
         "init")
    now = datetime.now(timezone.utc)
    clock = write(evidence / "clock.json", {
        "schema": "skillformer_server_clock_offset_measurement_v1",
        "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
        "round_trip_seconds": 0.1,
        "server_clock_offset_seconds": -243,
        "local_before_utc": now.isoformat(),
    })
    approval = {
        "schema": "skillformer_k_bracket_approval_v1",
        "attempt_number": 1,
        "plan_sha256": plan_pin["sha256"],
        "request_document_sha256": c.sha(request),
        "review_status": "PASS",
        "review_response_sha256": "b" * 64,
        "user_approval_verbatim": "SYNTHETIC ONLY",
        "occupancy_window_id": "synthetic-hold",
        "occupancy_hold_user_guaranteed": True,
        "occupancy_released_user_confirmed": False,
        "vpn_connected_user_confirmed": True,
        "local_awake_user_confirmed": True,
        "K_mainline_mutex_released_user_confirmed": True,
        "other_mainline_server_action_running_user_confirmed": False,
        "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": 120,
        "clock_measurement": clock,
        "expires_at": (now + timedelta(hours=3)).isoformat(),
        "server_expires_at": (now + timedelta(hours=3, seconds=-243)).isoformat(),
        **{name: None for name in (
            "coexistence_decision_path", "coexistence_decision_sha256",
            "coexistence_other_mainline_job_name",
            "coexistence_user_decision_verbatim",
            "coexistence_other_mainline_reply_sha256")},
    }
    approval_pin = write(evidence / "approval.json", approval)
    bad = copy.deepcopy(approval)
    bad["K_mainline_mutex_released_user_confirmed"] = False
    bad_pin = write(evidence / "bad_mutex_approval.json", bad)
    gate("open", ["--approval", bad_pin["path"],
                  "--approval-sha256", bad_pin["sha256"]],
         "bad_mutex", expected=2)
    gate("open", ["--approval", approval_pin["path"],
                  "--approval-sha256", approval_pin["sha256"]], "open")

    class Reached(BaseException):
        pass

    calls = []

    def popen(argv, **kwargs):
        assert Path(argv[0]).name == "ssh.exe" and kwargs["shell"] is False
        assert "CUDA_VISIBLE_DEVICES=" in argv[-1] and remote_root in argv[-1]
        calls.append(argv)
        raise Reached()

    try:
        with patch.object(runner.subprocess, "Popen", side_effect=popen):
            runner.main(["--policy", str(policy_path), "--plan", plan_pin["path"],
                         "--plan-sha256", plan_pin["sha256"]])
    except Reached:
        pass
    assert len(calls) == 1
    gate("close", ["--open-audit", evidence / "open.audit.json",
                   "--open-audit-sha256", c.sha(evidence / "open.audit.json"),
                   "--execution-started", "yes"], "close")

    started = datetime.now(timezone.utc)
    sample1 = {
        "at_utc": started.isoformat(), "load1": 0.0,
        "mem_available_kib": 64 << 20, "io_some_avg60": 0.0,
        "io_full_avg60": 0.0, "hard_pass": True,
        "conservative_pass": True,
    }
    sample2 = dict(sample1,
                   at_utc=(started + timedelta(seconds=31)).isoformat())
    envelope = {
        "schema": "skillformer_k_bracket_remote_result_v1",
        "action": "read",
        "server_started_at": started.isoformat(),
        "server_finished_at": (started + timedelta(seconds=32)).isoformat(),
        "gate_samples": [sample1, sample2],
        "status": "READ_COMPLETE",
        "reader_exit": 0,
        "report_size": len(worker_report),
        "report_sha256": c.digest(worker_report),
        "report_b64": base64.b64encode(worker_report).decode("ascii"),
        "verified_uploads": {name: item["sha256"]
                             for name, item in uploads.items()},
        "reader_seconds": 1.0,
    }
    raw = c.canon(envelope)
    status, returned = runner.validate_result(raw, plan)
    assert status == "K_BRACKET_SENSITIVITY_GO_REQUIRES_USER"
    assert returned == worker_report

    stop_spec_path = uploaded / "stop_spec_v3.json"
    stop_report = (worker_evidence / "worker_stop.out").read_bytes()
    stop_plan = copy.deepcopy(plan)
    stop_plan["reader_spec"] = {
        "path": str(stop_spec_path.resolve()), "sha256": c.sha(stop_spec_path)}
    stop_plan["uploads"]["spec.json"] = stop_plan["reader_spec"]
    stop_envelope = dict(
        envelope,
        status="READ_COMPLETE",
        reader_exit=0,
        report_size=len(stop_report),
        report_sha256=c.digest(stop_report),
        report_b64=base64.b64encode(stop_report).decode("ascii"),
        verified_uploads={name: item["sha256"]
                          for name, item in stop_plan["uploads"].items()},
    )
    stop_status, returned_stop = runner.validate_result(
        c.canon(stop_envelope), stop_plan)
    assert stop_status == "K_BRACKET_SENSITIVITY_STOP_REQUIRES_USER"
    assert returned_stop == stop_report

    invalid_larger_spec_path = uploaded / "invalid_larger_spec_v3.json"
    invalid_larger_report = (
        worker_evidence / "worker_invalid_larger.out").read_bytes()
    invalid_larger_plan = copy.deepcopy(plan)
    invalid_larger_plan["reader_spec"] = {
        "path": str(invalid_larger_spec_path.resolve()),
        "sha256": c.sha(invalid_larger_spec_path),
    }
    invalid_larger_plan["uploads"]["spec.json"] = \
        invalid_larger_plan["reader_spec"]
    invalid_larger_envelope = dict(
        envelope,
        status="READ_COMPLETE",
        reader_exit=0,
        report_size=len(invalid_larger_report),
        report_sha256=c.digest(invalid_larger_report),
        report_b64=base64.b64encode(invalid_larger_report).decode("ascii"),
        verified_uploads={
            name: item["sha256"]
            for name, item in invalid_larger_plan["uploads"].items()
        },
    )
    invalid_larger_status, returned_invalid_larger = runner.validate_result(
        c.canon(invalid_larger_envelope), invalid_larger_plan)
    assert invalid_larger_status == \
        "K_BRACKET_SENSITIVITY_STOP_REQUIRES_USER"
    assert returned_invalid_larger == invalid_larger_report
    record = c.record_path(plan)
    (record / "stdout.bin").write_bytes(raw)
    (record / "stderr.bin").write_bytes(b"")
    (record / "report.json").write_bytes(worker_report)
    (record / "SUMMARY.json").write_bytes(c.canon({
        "schema": "skillformer_k_bracket_runner_summary_v1",
        "entry": entry,
        "plan_sha256": plan_pin["sha256"],
        "runner_sha256": c.sha(HERE / "k_select_runner_v3.py"),
        "status": status,
        "error": None,
        "local_started_at": started.isoformat(),
        "local_finished_at": (started + timedelta(seconds=33)).isoformat(),
        "server_started_at": envelope["server_started_at"],
        "server_finished_at": envelope["server_finished_at"],
        "server_time_unavailable_reason": None,
        "stdout_sha256": c.digest(raw),
        "retry_performed": False,
        "automatic_cleanup_performed": False,
    }))
    gate("record-result", [], "record_result")
    final = json.loads(policy_path.read_bytes())[entry]
    assert final["status"] == status and final["execution_forbidden"] is True
    assert not any(final[key] for key in c.AUTH)

    tampered = json.loads(worker_report)
    tampered["selection"]["result"]["bounded_bracket_sensitivity"][
        "actual_K_frozen"] = True
    tampered_raw = c.canon(tampered)
    bad_envelope = dict(
        envelope,
        report_size=len(tampered_raw),
        report_sha256=c.digest(tampered_raw),
        report_b64=base64.b64encode(tampered_raw).decode("ascii"),
    )
    try:
        runner.validate_result(c.canon(bad_envelope), plan)
    except c.Refused as exc:
        assert "selection/completion/sensitivity" in str(exc)
    else:
        raise AssertionError("frozen sensitivity tamper was accepted")

    result = {
        "schema": "skillformer_k_bracket_gate_runner_test_v1",
        "status": "PASS_LOCAL_SYNTHETIC_ONLY",
        "worker_report_validated": True,
        "blocked_minimum_worker_stop_validated": True,
        "valid_minimum_invalid_larger_worker_stop_validated": True,
        "real_gate_open_close_record_result": True,
        "real_runner_reached_ssh_popen": True,
        "only_mock": "SSH Popen",
        "mutex_negative_refused": True,
        "frozen_tamper_refused": True,
        "actual_K_frozen": False,
        "server_connected": False,
        "real_policy_modified": False,
        "evidence_directory": str(evidence),
    }
    (evidence / "TEST_RESULT.json").write_bytes(c.canon(result))
    print(evidence)


if __name__ == "__main__":
    main()
