"""Attempt 2: use a tools04-aware initialized-entry boundary fixture."""
from __future__ import annotations

import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from unittest import mock


HERE = Path(__file__).resolve().parent
SOURCE = HERE / "test_real_initialized_entries_to_ssh_boundaries_v1.py"
SPEC = importlib.util.spec_from_file_location("initialized_entries_boundary_v1_for_v2", SOURCE)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("cannot load v1 boundary fixture")
v1 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(v1)

if str(v1.TOOLS) not in sys.path:
    sys.path.insert(0, str(v1.TOOLS))
import scaleout_light_runner_v4 as light_runner
import update_execution_policy_gate_v9 as gate

v1.RESULT = v1.PREP / "REAL_INITIALIZED_ENTRIES_TO_SSH_BOUNDARIES_RESULT_V2.json"
SHORT_ROOT = v1.HANDOFF / "tmp_tools04_initialized_boundary_v2"


class SSHBoundary(BaseException):
    pass


def tools04_boundary_fixed():
    real_before = v1.sha(v1.POLICY)
    entry_name = "scaleout_batch_rcharv4tools04"
    real_entry = json.loads(v1.POLICY.read_bytes())[entry_name]
    if (real_entry["execution_forbidden"] is not True
            or real_entry["active_action"] is not None
            or any(key.endswith("_authorized") and value is True
                   for key, value in real_entry.items())):
        raise RuntimeError("real tools04 entry is not fully locked")
    SHORT_ROOT.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=SHORT_ROOT) as temporary:
        root = Path(temporary).resolve()
        policy = root / "policy.json"
        shutil.copy2(v1.POLICY, policy)
        batches = root / "batches"
        batch = batches / "rcharv4tools04"
        shutil.copytree(v1.BATCHES / "rcharv4tools04", batch)
        approval = root / "approval.json"
        approval.write_bytes((json.dumps({
            "schema": gate.APPROVAL_SCHEMA,
            "batch_id": "rcharv4tools04", "action": "control-upload",
            "attempt_number": 1,
            "user_approval_verbatim": "synthetic local-only initialized-entry boundary test",
            "other_mainline_hold_until_release_verbatim": "synthetic local-only hold",
            "other_mainline_server_action_running_user_confirmed": False,
            "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": 40,
            "t7_coexistence_user_verbatim": None, "t7_coexistence_reply_sha256": None,
            "request_document_sha256": v1.sha(v1.TOOLS_REQUEST),
            "runner_sha256": v1.sha(Path(v1.runner.__file__)),
            "plan_sha256": v1.sha(batch / "plan.json"),
            "review_response_sha256": v1.EXPECTED["review"], "review_status": "PASS",
        }, sort_keys=True, separators=(",", ":")) + "\n").encode())
        old_gate_root = gate._v8.BATCHES_ROOT
        old_runner_root, old_runner_policy = v1.runner._v1.BATCHES_ROOT, v1.runner._v1.POLICY
        try:
            gate._v8.BATCHES_ROOT = batches
            v1.runner._v1.BATCHES_ROOT = batches
            v1.runner._v1.POLICY = policy
            open_audit = root / "open.json"
            if gate.run(["--mode", "open", "--entry", entry_name,
                         "--policy", str(policy), "--audit", str(open_audit),
                         "--expected-before-sha256", v1.sha(policy),
                         "--approval-json", str(approval)]) != 0:
                raise RuntimeError("tools04 policy-copy open failed")
            captured = {}

            def boundary(*args, **kwargs):
                captured["args"], captured["kwargs"] = args, kwargs
                raise SSHBoundary()

            try:
                with mock.patch.object(light_runner.subprocess, "Popen", side_effect=boundary):
                    v1.runner.main(["rcharv4tools04", "control-upload"])
            except SSHBoundary:
                pass
            else:
                raise RuntimeError("tools04 SSH boundary not reached")
            if gate.run(["--mode", "close", "--entry", entry_name,
                         "--policy", str(policy), "--audit", str(root / "close.json"),
                         "--open-audit", str(open_audit), "--execution-started", "yes"]) != 0:
                raise RuntimeError("tools04 policy-copy close failed")
            argv = captured["args"][0]
            if not str(argv[0]).lower().endswith("ssh.exe") or captured["kwargs"].get("shell") is not False:
                raise RuntimeError("tools04 boundary is not shell-free ssh.exe")
            closed = json.loads(policy.read_bytes())[entry_name]
            if closed["execution_forbidden"] is not True or closed["active_action"] is not None:
                raise RuntimeError("tools04 policy copy did not relock")
        finally:
            gate._v8.BATCHES_ROOT = old_gate_root
            v1.runner._v1.BATCHES_ROOT = old_runner_root
            v1.runner._v1.POLICY = old_runner_policy
    if SHORT_ROOT.is_dir() and not any(SHORT_ROOT.iterdir()):
        SHORT_ROOT.rmdir()
    if v1.sha(v1.POLICY) != real_before:
        raise RuntimeError("real policy changed")
    return {"entry": entry_name, "control_upload_ssh_popen_reached": True,
            "policy_copy_relocked": True, "server_connection_performed": False}


v1.tools04_boundary = tools04_boundary_fixed


if __name__ == "__main__":
    raise SystemExit(v1.main())
