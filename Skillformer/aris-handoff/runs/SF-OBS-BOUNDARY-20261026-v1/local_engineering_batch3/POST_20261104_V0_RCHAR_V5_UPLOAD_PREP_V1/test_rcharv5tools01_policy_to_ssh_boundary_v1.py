"""Local policy-copy test for the rchar-v5 tool upload chain.

The real gate v10 and runner v5 are used.  Only the final subprocess.Popen
that would create SSH is replaced.  No server connection or real-policy write
is performed.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import shutil
import subprocess
import tempfile
from pathlib import Path
from unittest import mock


HERE = Path(__file__).resolve().parent
HANDOFF = HERE.parents[3]
TOOLS = HANDOFF / "tools"
REAL_POLICY = HANDOFF / "config" / "execution_policy.json"
BATCH_SOURCE = (HERE.parent / "SCALEOUT_BATCHES_20261031" /
                "rcharv5tools01")
INIT_SOURCE = HERE / "RCHARV5TOOLS01_POLICY_INIT_DRAFT_V1.json"
REQUEST = HERE / "RCHARV5TOOLS01_UPLOAD_EXECUTION_REQUEST_V1.md"
REVIEW = (HERE.parent / "POST_20261103_V0_RCHAR_1P1_TOOLS_V1" /
          "CLAUDE_CROSS_MODEL_REVIEW_RESPONSE_V1.md")
DECISION = HERE / "WK_COEXISTENCE_DECISION_V2.json"
REPLY = HERE / "OTHER_MAINLINE_REPLY_V1.md"
ENTRY = "scaleout_batch_rcharv5tools01"
BATCH_ID = "rcharv5tools01"
REVIEW_SHA = "77a43eba6c210874faa6e53aac744c07ad2c30f42c8ae1ba2eb2a9ffcf384f12"


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


gate = load("rcharv5_upload_gate_v10_test", TOOLS / "update_execution_policy_gate_v10.py")
runner = load("rcharv5_upload_runner_v5_test", TOOLS / "scaleout_batch_runner_v5.py")


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(path: Path, value: dict) -> None:
    path.write_bytes((json.dumps(value, sort_keys=True,
                                 separators=(",", ":"),
                                 ensure_ascii=True) + "\n").encode("ascii"))


class SSHBoundaryReached(BaseException):
    pass


def main() -> int:
    assert sha(REVIEW) == REVIEW_SHA
    real_policy_before = sha(REAL_POLICY)
    decision = json.loads(DECISION.read_bytes())
    with tempfile.TemporaryDirectory(prefix="sf_rcharv5_upload_", dir=HERE) as temp:
        root = Path(temp).resolve()
        policy = root / "policy.json"
        shutil.copy2(REAL_POLICY, policy)
        batches = root / "batches"
        batch = batches / BATCH_ID
        shutil.copytree(BATCH_SOURCE, batch)
        init = root / "init.json"
        shutil.copy2(INIT_SOURCE, init)
        approval = root / "approval.json"
        write_json(approval, {
            "schema": gate.APPROVAL_SCHEMA,
            "batch_id": BATCH_ID,
            "action": "control-upload",
            "attempt_number": 1,
            "user_approval_verbatim":
                "synthetic local-only policy-copy boundary test",
            "other_mainline_hold_until_release_verbatim":
                "synthetic local-only hold; no execution authorization",
            "other_mainline_server_action_running_user_confirmed": True,
            "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": 20,
            "request_document_sha256": sha(REQUEST),
            "runner_sha256": sha(Path(runner.__file__)),
            "plan_sha256": sha(batch / "plan.json"),
            "review_response_sha256": REVIEW_SHA,
            "review_status": "PASS",
            "coexistence_decision_path": str(DECISION.resolve()),
            "coexistence_decision_sha256": sha(DECISION),
            "coexistence_other_mainline_job_name": "WK",
            "coexistence_user_decision_verbatim":
                decision["user_coexistence_decision_verbatim"],
            "coexistence_other_mainline_reply_sha256": sha(REPLY),
        })

        gate_base = gate._base
        runner_base = runner._v4._v3._v1
        old_gate_root = gate_base.BATCHES_ROOT
        old_runner_root, old_runner_policy = runner_base.BATCHES_ROOT, runner_base.POLICY
        try:
            gate_base.BATCHES_ROOT = batches
            runner_base.BATCHES_ROOT = batches
            runner_base.POLICY = policy
            init_audit = root / "init_audit.json"
            assert gate.run([
                "--mode", "init", "--entry", ENTRY,
                "--policy", str(policy), "--audit", str(init_audit),
                "--expected-before-sha256", sha(policy),
                "--init-json", str(init),
            ]) == 0
            open_audit = root / "open_audit.json"
            assert gate.run([
                "--mode", "open", "--entry", ENTRY,
                "--policy", str(policy), "--audit", str(open_audit),
                "--expected-before-sha256", sha(policy),
                "--approval-json", str(approval),
            ]) == 0

            captured = {}

            def boundary(*args, **kwargs):
                captured["args"] = args
                captured["kwargs"] = kwargs
                raise SSHBoundaryReached()

            with mock.patch.object(subprocess, "Popen", side_effect=boundary):
                try:
                    runner.main([BATCH_ID, "control-upload"])
                except SSHBoundaryReached:
                    pass
                else:
                    raise AssertionError("real runner did not reach SSH Popen")
            argv = captured["args"][0]
            assert str(argv[0]).lower().endswith("ssh.exe"), repr(argv)
            assert captured["kwargs"].get("shell") is False
            assert len((batch / "control_upload.sh").read_bytes()) <= (1 << 20)

            close_audit = root / "close_audit.json"
            assert gate.run([
                "--mode", "close", "--entry", ENTRY,
                "--policy", str(policy), "--audit", str(close_audit),
                "--open-audit", str(open_audit), "--execution-started", "yes",
            ]) == 0
            closed = json.loads(policy.read_bytes())[ENTRY]
            assert closed["execution_forbidden"] is True
            assert closed["active_action"] is None
            assert not [key for key, value in closed.items()
                        if key.endswith("_authorized") and value is True]
        finally:
            gate_base.BATCHES_ROOT = old_gate_root
            runner_base.BATCHES_ROOT = old_runner_root
            runner_base.POLICY = old_runner_policy

    assert sha(REAL_POLICY) == real_policy_before
    print(json.dumps({
        "status": "PASS_REACHED_SSH_POPEN_NO_PROCESS_CREATED",
        "gate": Path(gate.__file__).name,
        "runner": Path(runner.__file__).name,
        "entry": ENTRY,
        "server_connected": False,
        "real_policy_modified": False,
        "policy_copy_relocked": True,
        "script_bytes": len((BATCH_SOURCE / "control_upload.sh").read_bytes()),
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
