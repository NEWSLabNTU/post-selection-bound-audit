"""Policy-copy tests for v0b04 failure-evidence generic coexistence v2."""
from __future__ import annotations

import base64
import hashlib
import importlib.util
import json
import shutil
import tempfile
from pathlib import Path


PROJECT = Path(r"D:\Codex\Skillformer")
TOOLS = PROJECT / "aris-handoff" / "tools"
PACKAGE = (PROJECT / "aris-handoff" / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" /
           "POST_20261103_V0B04_FAILURE_EVIDENCE_READBACK_V1")
POLICY = PROJECT / "aris-handoff" / "config" / "execution_policy.json"
GATE_PATH = TOOLS / "update_v0b04_failure_evidence_readback_gate_v2.py"
RUNNER_PATH = TOOLS / "v0b04_failure_evidence_readback_runner_v2.py"
INIT = PACKAGE / "V0B04_FAILURE_EVIDENCE_READBACK_POLICY_INIT_DRAFT_V2.json"
REQUEST = PACKAGE / "V0B04_FAILURE_EVIDENCE_READBACK_EXECUTION_REQUEST_V2.md"
SCRIPT = PACKAGE / "v0b04_failure_evidence_readback_v1.sh"
WK_ROOT = (PROJECT / "aris-handoff" / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" / "CLOCK_GENERIC_V1" /
           "scaleout_clock_remeasure_wk1103b")
WK_DECISION = WK_ROOT / "COEXISTENCE_DECISION_V1.json"
WK_REPLY = WK_ROOT / "OTHER_MAINLINE_REPLY_V1.md"


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def payload(runner):
    values = {
        "stderr.bin": b"supervisor diagnostic\n",
        "stdout.bin": b"worker output\n",
        "supervisor_receipt.json": b'{"status":"supervisor_error"}\n',
        "gnu_time.txt": b"Elapsed: 1.23\nMaximum resident set size: 42\n",
        "supervisor_exit_code.txt": b"4\n",
    }
    rows = [b"PREFLIGHT\t1.0\t9000000000\t0.0\t0.0\n"]
    for name, _cap in runner.EXPECTED:
        raw = values[name]
        rows.extend((
            ("FILE\t%s\t%d\t%s\n" % (name, len(raw), hashlib.sha256(raw).hexdigest())).encode(),
            base64.b64encode(raw) + b"\n",
            ("END\t%s\n" % name).encode(),
        ))
    rows.append(b"READBACK_COMPLETE\t5\n")
    return b"".join(rows)


def approval(running):
    value = {
        "schema": "skillformer_v0b04_failure_evidence_readback_user_approval_v2_generic_coexistence",
        "attempt_number": 1,
        "user_approval_verbatim": "synthetic approval only",
        "occupancy_window_id": "synthetic-v0b04-readback-hold",
        "occupancy_hold_user_guaranteed": True,
        "occupancy_released_user_confirmed": False,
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
            "coexistence_decision_path": str(WK_DECISION),
            "coexistence_decision_sha256": sha(WK_DECISION),
            "coexistence_other_mainline_job_name": decision["other_mainline_job_name"],
            "coexistence_user_decision_verbatim": decision["user_coexistence_decision_verbatim"],
            "coexistence_other_mainline_reply_sha256": decision["other_mainline_reply_sha256"],
        })
    else:
        value.update({name: None for name in (
            "coexistence_decision_path", "coexistence_decision_sha256",
            "coexistence_other_mainline_job_name", "coexistence_user_decision_verbatim",
            "coexistence_other_mainline_reply_sha256")})
    return value


def run_positive(gate, runner, evidence_root, running, sequence):
    with tempfile.TemporaryDirectory(prefix="v0b04_v2_%s_" % sequence,
                                     dir=str(evidence_root)) as temporary:
        root = Path(temporary)
        policy = root / "policy.json"
        shutil.copyfile(POLICY, policy)
        records = root / "records"
        records.mkdir()
        record = records / "READBACK_V2_ATTEMPT1"
        gate.PACKAGE = records
        gate.RECORD = record
        gate._v1.PACKAGE = records
        gate._v1.RECORD = record
        runner.POLICY = policy
        runner.RECORD = record
        runner._v1.POLICY = policy
        runner._v1.RECORD = record

        init_audit = root / "init.json"
        assert gate.run(["--mode", "init", "--policy", str(policy),
                         "--audit", str(init_audit), "--expected-before-sha256", sha(policy),
                         "--init-json", str(INIT)]) == 0
        approval_path = root / "approval.json"
        approval_path.write_text(json.dumps(approval(running)), encoding="utf-8")
        open_audit = root / "open.json"
        assert gate.run(["--mode", "open", "--policy", str(policy),
                         "--audit", str(open_audit), "--expected-before-sha256", sha(policy),
                         "--approval-json", str(approval_path)]) == 0

        raw_payload = payload(runner)

        class FakeProcess:
            def __init__(self, _argv, stdin, stdout, stderr, shell):
                assert shell is False and stdin.read() == SCRIPT.read_bytes()
                stdout.write(raw_payload)

            def wait(self, timeout):
                assert timeout in (150, 10)
                return 0

            def kill(self):
                raise AssertionError("success path must not kill")

        original = runner._v1.subprocess.Popen
        runner._v1.subprocess.Popen = FakeProcess
        try:
            summary = runner.run()
        finally:
            runner._v1.subprocess.Popen = original
        assert summary["status"] == "FAILURE_EVIDENCE_READ_PASS"

        close_audit = root / "close.json"
        assert gate.run(["--mode", "close", "--policy", str(policy),
                         "--audit", str(close_audit), "--open-audit", str(open_audit),
                         "--execution-started", "yes"]) == 0
        entry = json.loads(policy.read_text(encoding="utf-8"))[gate.ENTRY]
        assert entry["execution_forbidden"] is True
        assert not any(entry[key] for key in gate.AUTH)


def expect_rejected(gate, root, value, label):
    path = root / (label + ".json")
    path.write_text(json.dumps(value), encoding="utf-8")
    try:
        gate.read_approval(path)
    except gate.Refused:
        return
    raise AssertionError(label + " was accepted")


def main():
    gate = load("v0b04_readback_gate_v2_test", GATE_PATH)
    runner = load("v0b04_readback_runner_v2_test", RUNNER_PATH)
    assert sha(WK_REPLY) == json.loads(WK_DECISION.read_text(encoding="utf-8"))[
        "other_mainline_reply_sha256"]
    evidence_root = PACKAGE / "test-evidence-v2"
    evidence_root.mkdir(exist_ok=True)
    run_positive(gate, runner, evidence_root, True, "true")
    run_positive(gate, runner, evidence_root, False, "false")

    with tempfile.TemporaryDirectory(prefix="v0b04_v2_negative_",
                                     dir=str(evidence_root)) as temporary:
        root = Path(temporary)
        base = approval(True)
        wrong_job = dict(base)
        wrong_job["coexistence_other_mainline_job_name"] = "NOT_WK"
        expect_rejected(gate, root, wrong_job, "wrong_job")
        wrong_verbatim = dict(base)
        wrong_verbatim["coexistence_user_decision_verbatim"] += " changed"
        expect_rejected(gate, root, wrong_verbatim, "wrong_verbatim")
        wrong_reply = dict(base)
        wrong_reply["coexistence_other_mainline_reply_sha256"] = "2" * 64
        expect_rejected(gate, root, wrong_reply, "wrong_reply_sha")
        false_nonnull = approval(False)
        false_nonnull["coexistence_decision_path"] = str(WK_DECISION)
        expect_rejected(gate, root, false_nonnull, "false_with_nonnull_field")

    print("PASS: true/false real gate+runner to Popen; 4 coexistence negatives refused")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
