"""Synthetic tests for the fixed v0b04 failure-evidence readback chain."""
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
GATE_PATH = TOOLS / "update_v0b04_failure_evidence_readback_gate_v1.py"
RUNNER_PATH = TOOLS / "v0b04_failure_evidence_readback_runner_v1.py"
INIT = PACKAGE / "V0B04_FAILURE_EVIDENCE_READBACK_POLICY_INIT_DRAFT_V1.json"
REQUEST = PACKAGE / "V0B04_FAILURE_EVIDENCE_READBACK_EXECUTION_REQUEST_V1.md"
SCRIPT = PACKAGE / "v0b04_failure_evidence_readback_v1.sh"


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def payload(runner):
    chunks = [b"PREFLIGHT\t1.0\t9000000000\t0.0\t0.0\n"]
    content = {
        "stderr.bin": b"supervisor diagnostic\n",
        "stdout.bin": b"worker output\n",
        "supervisor_receipt.json": b'{"status":"supervisor_error"}\n',
        "gnu_time.txt": b"Elapsed: 1.23\nMaximum resident set size: 42\n",
        "supervisor_exit_code.txt": b"4\n",
    }
    for name, _cap in runner.EXPECTED:
        raw = content[name]
        chunks.extend((
            ("FILE\t%s\t%d\t%s\n" % (name, len(raw), hashlib.sha256(raw).hexdigest())).encode(),
            base64.b64encode(raw) + b"\n",
            ("END\t%s\n" % name).encode(),
        ))
    chunks.append(b"READBACK_COMPLETE\t5\n")
    return b"".join(chunks), content


def approval(runner):
    return {
        "schema": "skillformer_v0b04_failure_evidence_readback_user_approval_v1",
        "attempt_number": 1,
        "user_approval_verbatim": "synthetic approval only",
        "occupancy_window_id": "synthetic-v0b04-readback-hold",
        "occupancy_hold_user_guaranteed": True,
        "occupancy_released_user_confirmed": False,
        "other_mainline_server_action_running_user_confirmed": False,
        "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": 20,
        "request_document_sha256": sha(REQUEST),
        "runner_sha256": sha(RUNNER_PATH),
        "script_sha256": sha(SCRIPT),
        "review_response_sha256": "1" * 64,
        "review_status": "PASS",
    }


def main():
    gate = load("v0b04_readback_gate_test", GATE_PATH)
    runner = load("v0b04_readback_runner_test", RUNNER_PATH)
    raw_payload, expected_content = payload(runner)

    preflight, parsed = runner.parse_payload(raw_payload)
    assert preflight == ["1.0", "9000000000", "0.0", "0.0"]
    assert {name: raw for name, raw, _digest in parsed} == expected_content
    damaged = raw_payload.replace(b"FILE\tstderr.bin", b"FILE\textra.bin", 1)
    try:
        runner.parse_payload(damaged)
    except runner.Refused:
        pass
    else:
        raise AssertionError("unexpected filename was accepted")

    evidence_root = PACKAGE / "test-evidence"
    evidence_root.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="v0b04_readback_test_",
                                     dir=str(evidence_root)) as temporary:
        root = Path(temporary)
        policy = root / "policy.json"
        shutil.copyfile(POLICY, policy)
        record_root = root / "records"
        record_root.mkdir()
        record = record_root / "READBACK_ATTEMPT1"
        gate.PACKAGE = record_root
        gate.RECORD = record
        runner.POLICY = policy
        runner.RECORD = record

        init_audit = root / "init_audit.json"
        before = sha(policy)
        assert gate.run(["--mode", "init", "--policy", str(policy),
                         "--audit", str(init_audit),
                         "--expected-before-sha256", before,
                         "--init-json", str(INIT)]) == 0

        approval_path = root / "approval.json"
        approval_value = approval(runner)
        approval_path.write_text(json.dumps(approval_value), encoding="utf-8")
        open_audit = root / "open_audit.json"
        assert gate.run(["--mode", "open", "--policy", str(policy),
                         "--audit", str(open_audit),
                         "--expected-before-sha256", sha(policy),
                         "--approval-json", str(approval_path)]) == 0

        class FakeProcess:
            def __init__(self, _argv, stdin, stdout, stderr, shell):
                assert shell is False and stdin.read() == SCRIPT.read_bytes()
                stdout.write(raw_payload)
                stderr.write(b"")

            def wait(self, timeout):
                assert timeout in (150, 10)
                return 0

            def kill(self):
                raise AssertionError("kill must not be called on the success path")

        original_popen = runner.subprocess.Popen
        runner.subprocess.Popen = FakeProcess
        try:
            summary = runner.run()
        finally:
            runner.subprocess.Popen = original_popen
        assert summary["status"] == "FAILURE_EVIDENCE_READ_PASS"
        for name, expected in expected_content.items():
            assert (record / "readback" / name).read_bytes() == expected

        close_audit = root / "close_audit.json"
        assert gate.run(["--mode", "close", "--policy", str(policy),
                         "--audit", str(close_audit),
                         "--open-audit", str(open_audit),
                         "--execution-started", "yes"]) == 0
        entry = json.loads(policy.read_text(encoding="utf-8"))[gate.ENTRY]
        assert entry["execution_forbidden"] is True
        assert not any(entry[key] for key in gate.AUTH)

        bad = dict(approval_value)
        bad["other_mainline_server_action_running_user_confirmed"] = True
        bad_path = root / "bad_approval.json"
        bad_path.write_text(json.dumps(bad), encoding="utf-8")
        try:
            gate.read_approval(bad_path)
        except gate.Refused:
            pass
        else:
            raise AssertionError("running other-mainline action was accepted")

    print("PASS: parser positive/negative, real gate init-open-close, real runner to SSH boundary")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
