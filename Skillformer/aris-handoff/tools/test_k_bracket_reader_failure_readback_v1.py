"""Local policy-copy and exact-Popen-boundary tests for K stderr readback V1."""
from __future__ import annotations

import base64
import hashlib
import importlib.util
import json
import shutil
import tempfile
from pathlib import Path


PROJECT = Path(r"D:\Codex\Skillformer")
HANDOFF = PROJECT / "aris-handoff"
TOOLS = HANDOFF / "tools"
PACKAGE = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" /
           "POST_20261106_K_BRACKET_REAL_EXEC_PREP_V1" /
           "K_BRACKET_READER_FAILURE_READBACK_V1")
POLICY = HANDOFF / "config" / "execution_policy.json"
GATE_PATH = TOOLS / "update_k_bracket_reader_failure_readback_gate_v1.py"
RUNNER_PATH = TOOLS / "k_bracket_reader_failure_readback_runner_v1.py"
INIT = PACKAGE / "K_BRACKET_READER_FAILURE_READBACK_POLICY_INIT_DRAFT_V1.json"
REQUEST = PACKAGE / "K_BRACKET_READER_FAILURE_READBACK_EXECUTION_REQUEST_V1.md"
SCRIPT = PACKAGE / "k_bracket_reader_failure_readback_v1.sh"
VERBATIM = PACKAGE / "USER_CONTINUOUS_AUTHORIZATION_VERBATIM_V1.txt"
WK_ROOT = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" / "CLOCK_GENERIC_V1" /
           "scaleout_clock_remeasure_wk1103b")
WK_DECISION = WK_ROOT / "COEXISTENCE_DECISION_V1.json"
TEST_ROOT = PACKAGE / "test-evidence"


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def approval(running):
    value = {
        "schema": "skillformer_k_bracket_reader_failure_readback_user_approval_v1",
        "attempt_number": 1,
        "user_approval_verbatim": VERBATIM.read_text(encoding="utf-8").rstrip("\n"),
        "occupancy_window_id": "read2-final-20261105-hold",
        "occupancy_hold_user_guaranteed": True,
        "occupancy_released_user_confirmed": False,
        "vpn_connected_user_confirmed": True,
        "local_machine_awake_user_confirmed": True,
        "k_mainline_mutex_released_user_confirmed": True,
        "other_mainline_server_action_running_user_confirmed": running,
        "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": 20,
        "request_document_sha256": sha(REQUEST),
        "runner_sha256": sha(RUNNER_PATH),
        "script_sha256": sha(SCRIPT),
        "review_response_sha256": "1" * 64,
        "review_status": "PASS",
    }
    if running:
        decision = json.loads(WK_DECISION.read_text(encoding="utf-8"))
        value.update({
            "coexistence_decision_path": str(WK_DECISION.resolve()),
            "coexistence_decision_sha256": sha(WK_DECISION),
            "coexistence_other_mainline_job_name": decision["other_mainline_job_name"],
            "coexistence_user_decision_verbatim": decision[
                "user_coexistence_decision_verbatim"],
            "coexistence_other_mainline_reply_sha256": decision[
                "other_mainline_reply_sha256"],
        })
    else:
        value.update({name: None for name in (
            "coexistence_decision_path", "coexistence_decision_sha256",
            "coexistence_other_mainline_job_name",
            "coexistence_user_decision_verbatim",
            "coexistence_other_mainline_reply_sha256",
        )})
    return value


def payload(extra=False):
    stderr = b"module differs\n"
    rows = [
        b"SERVER_STARTED_AT\t2026-11-05T18:00:00.000000000+00:00\n",
        b"PREFLIGHT\t5.0\t42000000\t0.20\t0.10\n",
        ("FILE\treader.stderr\t%d\t%s\n" %
         (len(stderr), hashlib.sha256(stderr).hexdigest())).encode(),
        base64.b64encode(stderr) + b"\n",
        b"END\treader.stderr\n",
        b"REPORT_META\treport.json\t0\tCONTENT_NOT_READ\n",
        b"SERVER_FINISHED_AT\t2026-11-05T18:00:01.000000000+00:00\n",
        b"READBACK_COMPLETE\t1\n",
    ]
    if extra:
        rows.append(b"EXTRA\tnot_allowed\n")
    return b"".join(rows)


def write_approval(root, running):
    path = root / "approval.json"
    path.write_text(json.dumps(approval(running), ensure_ascii=False), encoding="utf-8")
    return path


def expect_refused(call, label):
    try:
        call()
    except (ValueError, OSError, KeyError, TypeError):
        return
    raise AssertionError(label + " was accepted")


def run_flow(gate, runner, running, malformed=False):
    with tempfile.TemporaryDirectory(prefix="k_reader_readback_", dir=str(TEST_ROOT)) as tmp:
        root = Path(tmp)
        policy = root / "policy.json"
        shutil.copyfile(POLICY, policy)
        record = root / "READBACK_ATTEMPT1"
        gate.PACKAGE = root
        gate.RECORD = record
        base_root = gate.base.RECORD_ROOT
        runner.POLICY = policy
        runner.RECORD = record

        init_audit = root / "init_audit.json"
        assert gate.run([
            "--mode", "init", "--policy", str(policy), "--audit", str(init_audit),
            "--expected-before-sha256", sha(policy), "--init-json", str(INIT),
        ]) == 0
        approval_path = write_approval(root, running)
        open_audit = root / "open_audit.json"
        assert gate.run([
            "--mode", "open", "--policy", str(policy), "--audit", str(open_audit),
            "--expected-before-sha256", sha(policy),
            "--approval-json", str(approval_path),
        ]) == 0

        class FakeProcess:
            def __init__(self, argv, stdin, stdout, stderr, shell):
                assert shell is False
                assert stdin.read() == SCRIPT.read_bytes()
                assert argv[-1].endswith("/bin/bash --noprofile --norc -s")
                stdout.write(payload(extra=malformed))

            def wait(self, timeout):
                assert timeout in (150, 10)
                return 0

            def kill(self):
                raise AssertionError("success/fail-closed payload path must not kill")

        original = runner.subprocess.Popen
        runner.subprocess.Popen = FakeProcess
        try:
            summary = runner.run()
        finally:
            runner.subprocess.Popen = original
        wanted = "FAILED_NO_RETRY" if malformed else "FAILURE_EVIDENCE_READ_PASS"
        assert summary["status"] == wanted

        close_audit = root / "close_audit.json"
        assert gate.run([
            "--mode", "close", "--policy", str(policy), "--audit", str(close_audit),
            "--open-audit", str(open_audit), "--execution-started", "yes",
        ]) == 0
        result_audit = root / "result_audit.json"
        assert gate.run([
            "--mode", "record-result", "--policy", str(policy),
            "--audit", str(result_audit), "--expected-before-sha256", sha(policy),
        ]) == 0
        entry = json.loads(policy.read_text(encoding="utf-8"))[gate.ENTRY]
        assert entry["execution_forbidden"] is True
        assert not any(entry[key] for key in gate.AUTH)
        assert entry["status"] == wanted
        gate.base.RECORD_ROOT = base_root


def negative_tests(gate):
    with tempfile.TemporaryDirectory(prefix="k_reader_negative_", dir=str(TEST_ROOT)) as tmp:
        root = Path(tmp)
        bad = approval(False)
        bad["coexistence_decision_path"] = str(WK_DECISION)
        path = root / "false_nonnull.json"
        path.write_text(json.dumps(bad), encoding="utf-8")
        expect_refused(lambda: gate.read_approval(path), "running=false nonnull coexistence")

        wrong_init = json.loads(INIT.read_text(encoding="utf-8"))
        wrong_init["source_summary_sha256"] = "0" * 64
        wrong_init_path = root / "wrong_init.json"
        wrong_init_path.write_text(json.dumps(wrong_init), encoding="utf-8")
        policy = root / "wrong_init_policy.json"
        shutil.copyfile(POLICY, policy)
        expect_refused(lambda: gate.run([
            "--mode", "init", "--policy", str(policy),
            "--audit", str(root / "wrong_init_audit.json"),
            "--expected-before-sha256", sha(policy),
            "--init-json", str(wrong_init_path),
        ]), "wrong source summary pin")

        bad_policy = json.loads(POLICY.read_text(encoding="utf-8"))
        bad_policy[gate.SOURCE_ENTRY]["status"] = "PASS"
        source_policy = root / "wrong_source_status_policy.json"
        source_policy.write_text(json.dumps(bad_policy), encoding="utf-8")
        expect_refused(lambda: gate.run([
            "--mode", "init", "--policy", str(source_policy),
            "--audit", str(root / "wrong_source_audit.json"),
            "--expected-before-sha256", sha(source_policy),
            "--init-json", str(INIT),
        ]), "wrong source policy status")


def main():
    TEST_ROOT.mkdir(exist_ok=True)
    gate = load("k_reader_readback_gate_v1_test", GATE_PATH)
    runner = load("k_reader_readback_runner_v1_test", RUNNER_PATH)
    run_flow(gate, runner, running=False)
    run_flow(gate, runner, running=True)
    run_flow(gate, runner, running=False, malformed=True)
    negative_tests(gate)
    print("PASS: true/false exact gate+runner to Popen; malformed payload and three binding negatives fail closed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
