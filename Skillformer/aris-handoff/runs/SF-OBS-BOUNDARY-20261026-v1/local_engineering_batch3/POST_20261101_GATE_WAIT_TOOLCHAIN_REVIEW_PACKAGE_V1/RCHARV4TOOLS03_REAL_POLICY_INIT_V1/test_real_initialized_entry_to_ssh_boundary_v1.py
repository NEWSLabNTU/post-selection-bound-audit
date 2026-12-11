"""Use the initialized real policy entry in a copy and stop at SSH Popen.

No SSH process is created.  The real gate v9 and runner v3 are used; only the
single subprocess.Popen call that would launch SSH is replaced.
"""
from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import tempfile
from pathlib import Path
from unittest import mock


HERE = Path(__file__).resolve().parent
HANDOFF = HERE.parents[4]
TOOLS = HANDOFF / "tools"

import sys
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import scaleout_batch_runner_v3 as runner
import scaleout_light_runner_v4 as light_runner
import update_execution_policy_gate_v9 as gate


POLICY = HANDOFF / "config" / "execution_policy.json"
SOURCE_BATCH = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
                "local_engineering_batch3" / "SCALEOUT_BATCHES_20261031" /
                "rcharv4tools03")
REQUEST = HERE.parent / "FULL_SCALE_GATE_WAIT_TOOLS_UPLOAD_EXECUTION_REQUEST_V1.md"
REVIEW = HERE.parent / "CLAUDE_CROSS_MODEL_REVIEW_RESPONSE_20261101.md"
ENTRY = "scaleout_batch_rcharv4tools03"
REVIEW_SHA256 = "5348a6fa571a4e8f77b71aabe1be999f77594193083ea748f92f1f16b8232fe9"
SHORT_TEMP_ROOT = HANDOFF / "tmp_rcharv4tools03_boundary"


class SSHLaunchReached(BaseException):
    pass


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(path: Path, value: dict) -> None:
    path.write_bytes((json.dumps(value, sort_keys=True, separators=(",", ":")) + "\n").encode())


def main() -> int:
    real_before = sha(POLICY)
    assert sha(REVIEW) == REVIEW_SHA256
    real_entry = json.loads(POLICY.read_bytes())[ENTRY]
    assert real_entry["execution_forbidden"] is True
    assert real_entry["active_action"] is None
    assert not [key for key, value in real_entry.items()
                if key.endswith("_authorized") and value is True]

    SHORT_TEMP_ROOT.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=SHORT_TEMP_ROOT) as temporary:
        root = Path(temporary).resolve()
        policy_copy = root / "policy.json"
        shutil.copy2(POLICY, policy_copy)
        batches = root / "batches"
        batch = batches / "rcharv4tools03"
        shutil.copytree(SOURCE_BATCH, batch)
        approval = root / "approval.json"
        write_json(approval, {
            "schema": gate.APPROVAL_SCHEMA,
            "batch_id": "rcharv4tools03",
            "action": "control-upload",
            "attempt_number": 1,
            "user_approval_verbatim": "synthetic local-only initialized-entry boundary test",
            "other_mainline_hold_until_release_verbatim":
                "synthetic local-only hold; not a real execution authorization",
            "other_mainline_server_action_running_user_confirmed": False,
            "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": 40,
            "t7_coexistence_user_verbatim": None,
            "t7_coexistence_reply_sha256": None,
            "request_document_sha256": sha(REQUEST),
            "runner_sha256": sha(Path(runner.__file__)),
            "plan_sha256": sha(batch / "plan.json"),
            "review_response_sha256": REVIEW_SHA256,
            "review_status": "PASS",
        })

        old_gate_root = gate._v8.BATCHES_ROOT
        old_runner_root = runner._v1.BATCHES_ROOT
        old_runner_policy = runner._v1.POLICY
        try:
            gate._v8.BATCHES_ROOT = batches
            runner._v1.BATCHES_ROOT = batches
            runner._v1.POLICY = policy_copy
            open_audit = root / "open_audit.json"
            assert gate.run([
                "--mode", "open", "--entry", ENTRY,
                "--policy", str(policy_copy), "--audit", str(open_audit),
                "--expected-before-sha256", sha(policy_copy),
                "--approval-json", str(approval),
            ]) == 0

            captured = {}

            def boundary(*args, **kwargs):
                captured["args"] = args
                captured["kwargs"] = kwargs
                raise SSHLaunchReached()

            runner_rc = None
            try:
                with mock.patch.object(subprocess, "Popen", side_effect=boundary):
                    runner_rc = runner.main(["rcharv4tools03", "control-upload"])
            except SSHLaunchReached:
                pass
            else:
                records = sorted(str(path.relative_to(batch)) for path in batch.rglob("*"))
                summary_path = batch / "CONTROL_UPLOAD_ATTEMPT1" / "SUMMARY.json"
                summary = summary_path.read_text(encoding="utf-8") if summary_path.is_file() else None
                raise AssertionError(
                    "runner did not reach the SSH Popen boundary; rc=%r records=%r summary=%r" %
                    (runner_rc, records, summary))

            argv = captured["args"][0]
            assert str(argv[0]).lower().endswith("ssh.exe"), repr(argv)
            assert captured["kwargs"].get("shell") is False
            assert "1920" in argv[-1]
            assert runner.CONTROL_SSH_LIMIT_SECONDS == 1980

            close_audit = root / "close_audit.json"
            assert gate.run([
                "--mode", "close", "--entry", ENTRY,
                "--policy", str(policy_copy), "--audit", str(close_audit),
                "--open-audit", str(open_audit), "--execution-started", "yes",
            ]) == 0
            closed = json.loads(policy_copy.read_bytes())[ENTRY]
            assert closed["execution_forbidden"] is True
            assert closed["active_action"] is None
            assert not [key for key, value in closed.items()
                        if key.endswith("_authorized") and value is True]
        finally:
            gate._v8.BATCHES_ROOT = old_gate_root
            runner._v1.BATCHES_ROOT = old_runner_root
            runner._v1.POLICY = old_runner_policy

    if SHORT_TEMP_ROOT.is_dir() and not any(SHORT_TEMP_ROOT.iterdir()):
        SHORT_TEMP_ROOT.rmdir()
    assert sha(POLICY) == real_before
    print(json.dumps({
        "status": "PASS_REACHED_SSH_POPEN_NO_PROCESS_CREATED",
        "entry": ENTRY,
        "real_policy_sha256": real_before,
        "gate": "update_execution_policy_gate_v9.py",
        "runner": "scaleout_batch_runner_v3.py",
        "popen_replaced_only": True,
        "server_connection_performed": False,
        "policy_copy_relocked": True,
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
