"""Close the K return-path evidence gap without changing production v2 code.

Runs the full v2 synthetic worker/gate/runner-boundary test, then wraps its
authentic worker stdout in the exact remote envelope, validates that envelope
through the real runner, and records the result through the real gate.  It also
proves the production v5 canonicalizer is byte-identical to the local verifier
and that a one-row decision tamper is rejected.
"""
import base64
import json
import os
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
TOOLS = ROOT / "aris-handoff" / "tools"
sys.path[:0] = [str(HERE), str(TOOLS)]

import k_select_common_v2 as c
import k_select_runner_v2 as runner
import formal_data_boundary_v5 as boundary5


def run_cli(script, args, expected, stdout_path, stderr_path):
    result = subprocess.run(
        [sys.executable, "-I", "-B", str(script), *map(str, args)],
        env=dict(os.environ, CUDA_VISIBLE_DEVICES=""),
        capture_output=True,
        timeout=240,
    )
    stdout_path.write_bytes(result.stdout)
    stderr_path.write_bytes(result.stderr)
    assert result.returncode == expected, (result.returncode, result.stderr)
    return result


def main():
    first = run_cli(
        HERE / "test_k_select_execution_v2.py",
        [], 0,
        HERE / "test_k_select_execution_v3.bootstrap.out",
        HERE / "test_k_select_execution_v3.bootstrap.err",
    )
    lines = [line.strip() for line in first.stdout.decode("utf-8").splitlines() if line.strip()]
    evidence = Path(lines[-1]).resolve()
    assert evidence.is_dir()

    plan_path = evidence / "plan.json"
    plan = json.loads(plan_path.read_bytes())
    plan_pin = {"path": str(plan_path), "sha256": c.sha(plan_path)}
    report = (evidence / "worker.out").read_bytes()
    worker_value = json.loads(report)
    decisions = worker_value["A_proxy_decisions"]
    # Text-suffixed exact copy for the review whitelist; the original worker.out
    # remains preserved as generated evidence.
    (evidence / "worker_report_v3.json").write_bytes(report)

    # This was the prior review's blocking ambiguity.  formal_data_boundary_v5
    # imports canonical directly from v3; compare the real production function,
    # not a copied stand-in.
    assert boundary5.canonical(decisions) == c.canon(decisions)
    expected_proxy_sha = worker_value["selection"]["A_filter_provenance"]["proxy_decisions_sha256"]
    assert c.digest(boundary5.canonical(decisions)) == expected_proxy_sha

    started = datetime.now(timezone.utc)
    sample1 = {
        "at_utc": started.isoformat(),
        "load1": 0.0,
        "mem_available_kib": 64 << 20,
        "io_some_avg60": 0.0,
        "io_full_avg60": 0.0,
        "hard_pass": True,
        "conservative_pass": True,
    }
    sample2 = dict(sample1, at_utc=(started + timedelta(seconds=31)).isoformat())
    envelope = {
        "schema": "skillformer_k_select_remote_result_v1",
        "action": "read",
        "server_started_at": started.isoformat(),
        "server_finished_at": (started + timedelta(seconds=32)).isoformat(),
        "gate_samples": [sample1, sample2],
        "status": "READ_COMPLETE",
        "reader_exit": 0,
        "report_size": len(report),
        "report_sha256": c.digest(report),
        "report_b64": base64.b64encode(report).decode("ascii"),
        "verified_uploads": {name: pin["sha256"] for name, pin in plan["uploads"].items()},
        "reader_seconds": 1.0,
    }
    raw = c.canon(envelope)
    result_status, returned_report = runner.validate_result(raw, plan)
    assert result_status == "K_SELECTION_REQUIRES_USER" and returned_report == report
    (evidence / "remote_envelope_v3.json").write_bytes(raw)

    # A single changed decision row must not be accepted under the frozen
    # selection provenance hash.
    tampered_report = json.loads(report)
    tampered_report["A_proxy_decisions"][0]["reason"] = "TAMPERED_RETURN_ROW"
    tampered_bytes = c.canon(tampered_report)
    tampered = dict(envelope,
                    report_size=len(tampered_bytes),
                    report_sha256=c.digest(tampered_bytes),
                    report_b64=base64.b64encode(tampered_bytes).decode("ascii"))
    try:
        runner.validate_result(c.canon(tampered), plan)
    except c.Refused as exc:
        message = str(exc)
        assert message == "returned per-row proxy decisions SHA differs"
        (evidence / "tampered_decision_v3.err").write_bytes((message + "\n").encode("utf-8"))
    else:
        raise AssertionError("tampered decision row was accepted")

    # The v2 boundary test stopped after the SSH Popen boundary and closed the
    # synthetic gate.  Supply the authentic validated envelope as its evidence
    # and exercise the real gate record-result path.
    record = c.record_path(plan)
    assert record.is_dir()
    (record / "stdout.bin").write_bytes(raw)
    (record / "stderr.bin").write_bytes(b"")
    (record / "report.json").write_bytes(report)
    summary = {
        "schema": "skillformer_k_select_runner_summary_v1",
        "entry": plan["entry"],
        "plan_sha256": plan_pin["sha256"],
        "runner_sha256": c.sha(HERE / "k_select_runner_v2.py"),
        "status": "K_SELECTION_REQUIRES_USER",
        "error": None,
        "local_started_at": started.isoformat(),
        "local_finished_at": (started + timedelta(seconds=33)).isoformat(),
        "server_started_at": envelope["server_started_at"],
        "server_finished_at": envelope["server_finished_at"],
        "server_time_unavailable_reason": None,
        "stdout_sha256": c.digest(raw),
        "retry_performed": False,
        "automatic_cleanup_performed": False,
    }
    (record / "SUMMARY.json").write_bytes(c.canon(summary))

    policy = evidence / "policy_copy.json"
    audit = evidence / "record_result_v3.audit.json"
    gate_result = run_cli(
        HERE / "k_select_gate_v2.py",
        ["record-result", "--policy", policy, "--before-sha256", c.sha(policy),
         "--plan", plan_path, "--plan-sha256", plan_pin["sha256"], "--audit", audit],
        0,
        evidence / "record_result_v3.out",
        evidence / "record_result_v3.err",
    )
    assert gate_result.stderr == b""
    policy_value = json.loads(policy.read_bytes())
    assert policy_value[plan["entry"]]["status"] == "K_SELECTION_REQUIRES_USER"
    assert json.loads(audit.read_bytes())["mode"] == "record-result"

    result = {
        "schema": "skillformer_k_return_path_regression_v3",
        "status": "PASS_LOCAL_SYNTHETIC_ONLY",
        "production_canonical_equals_local_canon": True,
        "real_worker_report_sha256": c.digest(report),
        "real_remote_envelope_runner_validation": "PASS",
        "tampered_single_decision_row": "REFUSED",
        "real_gate_record_result": "PASS",
        "actual_K_frozen": False,
        "server_connected": False,
        "real_policy_modified": False,
        "source_evidence_directory": str(evidence),
        "record_directory": str(record),
    }
    (evidence / "TEST_RESULT_V3.json").write_bytes(c.canon(result))
    print(evidence)


if __name__ == "__main__":
    main()
