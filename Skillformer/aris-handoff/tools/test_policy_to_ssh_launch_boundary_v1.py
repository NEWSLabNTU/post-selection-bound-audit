"""Real gate/runner tests that stop exactly at the SSH Popen boundary.

Both cases use a byte-for-byte copy of the real policy.  The real gates run
init and open, and the real runners perform all local validation.  Only the
single ``subprocess.Popen`` call that would start SSH is replaced by a sentinel.
No server connection is made and the real policy is never modified.
"""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock


TOOLS = Path(__file__).resolve().parent
HANDOFF = TOOLS.parent
if str(TOOLS) not in os.sys.path:
    os.sys.path.insert(0, str(TOOLS))

import formal_extraction_ledger_v2 as ledger_v2
import formal_scaleout_driver_v12 as driver_v12
import readonly_gpu_status_runner_v2 as gpu_runner
import scaleout_batch_runner_v2 as batch_runner
import scaleout_light_runner_v4 as light_runner
import update_execution_policy_gate_v8 as batch_gate
import update_readonly_gpu_status_gate_v2 as gpu_gate


REAL_POLICY = HANDOFF / "config" / "execution_policy.json"
BATCH_SOURCE = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
                "local_engineering_batch3" / "SCALEOUT_BATCHES_20261031" /
                "rcharv4tools")
BATCH_REQUEST = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
                 "local_engineering_batch3" /
                 "POST_20261101_FULL_SCALE_TOOLS_RCHAR_V4_REPAIR_V2" /
                 "FULL_SCALE_RCHAR_V4_TOOLS_UPLOAD_EXECUTION_REQUEST_V2.md")


class SSHLaunchReached(BaseException):
    pass


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write_json(path, value):
    raw = (json.dumps(value, sort_keys=True, separators=(",", ":")) + "\n").encode()
    Path(path).write_bytes(raw)
    return sha(path)


@unittest.skipUnless(os.name == "nt", "fixed OpenSSH runner is Windows-only")
class PolicyToSSHBoundaryTests(unittest.TestCase):
    def test_rcharv4_control_upload_real_gate_and_runner_reach_ssh_boundary(self):
        with tempfile.TemporaryDirectory(dir=TOOLS) as temp:
            root = Path(temp).resolve()
            policy = root / "policy.json"
            shutil.copy2(REAL_POLICY, policy)
            batches = root / "batches"
            batch = batches / "rcharv4tools"
            batch.mkdir(parents=True)
            for name in ("control_upload.sh", "control_upload_manifest.json", "plan.json"):
                shutil.copy2(BATCH_SOURCE / name, batch / name)
            request_sha = sha(BATCH_REQUEST)
            old_gate_root = batch_gate.BATCHES_ROOT
            old_runner_root = batch_runner._v1.BATCHES_ROOT
            old_runner_policy = batch_runner._v1.POLICY
            batch_gate.BATCHES_ROOT = batches
            batch_runner._v1.BATCHES_ROOT = batches
            batch_runner._v1.POLICY = policy
            try:
                init = root / "batch_init.json"
                write_json(init, {
                    "schema": "skillformer_scaleout_batch_init_v1",
                    "batch_id": "rcharv4tools",
                    "approved_gate_sha256": sha(batch_gate.__file__),
                    "approved_runner_sha256": sha(batch_runner.__file__),
                    "approved_plan_sha256": sha(batch / "plan.json"),
                    "approved_driver_sha256": sha(driver_v12.__file__),
                    "approved_ledger_v2_sha256": sha(ledger_v2.__file__),
                    "approved_role": "D0",
                    "approved_upload_manifest_sha256": sha(
                        batch / "control_upload_manifest.json"),
                    "request_document_sha256": request_sha,
                })
                init_audit = root / "batch_init_audit.json"
                self.assertEqual(batch_gate.run([
                    "--mode", "init", "--entry", "scaleout_batch_rcharv4tools",
                    "--policy", str(policy), "--audit", str(init_audit),
                    "--expected-before-sha256", sha(policy), "--init-json", str(init),
                ]), 0)
                approval = root / "batch_approval.json"
                write_json(approval, {
                    "schema": batch_gate.APPROVAL_SCHEMA,
                    "batch_id": "rcharv4tools", "action": "control-upload",
                    "attempt_number": 1,
                    "user_approval_verbatim": "synthetic local boundary test",
                    "other_mainline_hold_until_release_verbatim":
                        "synthetic guaranteed active hold; no release",
                    "other_mainline_server_action_running_user_confirmed": False,
                    "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": 20,
                    "request_document_sha256": request_sha,
                    "runner_sha256": sha(batch_runner.__file__),
                    "plan_sha256": sha(batch / "plan.json"),
                    "review_response_sha256": "a" * 64, "review_status": "PASS",
                })
                open_audit = root / "batch_open_audit.json"
                self.assertEqual(batch_gate.run([
                    "--mode", "open", "--entry", "scaleout_batch_rcharv4tools",
                    "--policy", str(policy), "--audit", str(open_audit),
                    "--expected-before-sha256", sha(policy),
                    "--approval-json", str(approval),
                ]), 0)
                captured = {}

                def stop_at_ssh(*args, **kwargs):
                    captured["args"] = args
                    captured["kwargs"] = kwargs
                    raise SSHLaunchReached()

                with mock.patch.object(light_runner.subprocess, "Popen",
                                       side_effect=stop_at_ssh), \
                        self.assertRaises(SSHLaunchReached):
                    batch_runner.main(["rcharv4tools", "control-upload"])
                self.assertEqual(captured["kwargs"].get("shell"), False)
                self.assertTrue(str(captured["args"][0][0]).lower().endswith("ssh.exe"))
                close_audit = root / "batch_close_audit.json"
                self.assertEqual(batch_gate.run([
                    "--mode", "close", "--entry", "scaleout_batch_rcharv4tools",
                    "--policy", str(policy), "--audit", str(close_audit),
                    "--open-audit", str(open_audit), "--execution-started", "yes",
                ]), 0)
                entry = json.loads(policy.read_bytes())["scaleout_batch_rcharv4tools"]
                self.assertTrue(entry["execution_forbidden"])
                self.assertFalse(any(value for key, value in entry.items()
                                     if key.endswith("_authorized")))
            finally:
                batch_gate.BATCHES_ROOT = old_gate_root
                batch_runner._v1.BATCHES_ROOT = old_runner_root
                batch_runner._v1.POLICY = old_runner_policy

    def test_generic_gpu_real_gate_and_runner_reach_ssh_boundary(self):
        with tempfile.TemporaryDirectory(dir=TOOLS) as temp:
            root = Path(temp).resolve()
            policy = root / "policy.json"
            shutil.copy2(REAL_POLICY, policy)
            package = root / "gpu"
            package.mkdir()
            script = package / gpu_runner.SCRIPT.name
            request = package / gpu_runner.REQUEST.name
            shutil.copy2(gpu_runner.SCRIPT, script)
            shutil.copy2(gpu_runner.REQUEST, request)
            old_gate_root, old_gate_record = gpu_gate.RECORD_ROOT, gpu_gate.RECORD
            old_values = (gpu_runner.POLICY, gpu_runner.PACKAGE, gpu_runner.SCRIPT,
                          gpu_runner.REQUEST, gpu_runner.RECORD_ROOT, gpu_runner.RECORD)
            gpu_gate.RECORD_ROOT = package
            gpu_gate.RECORD = package / "GPU_STATUS_ATTEMPT1"
            gpu_runner.POLICY = policy
            gpu_runner.PACKAGE = package
            gpu_runner.SCRIPT = script
            gpu_runner.REQUEST = request
            gpu_runner.RECORD_ROOT = package
            gpu_runner.RECORD = package / "GPU_STATUS_ATTEMPT1"
            try:
                init = root / "gpu_init.json"
                write_json(init, {
                    "schema": gpu_gate.INIT_SCHEMA,
                    "approved_gate_sha256": sha(gpu_gate.__file__),
                    "approved_runner_sha256": sha(gpu_runner.__file__),
                    "approved_script_sha256": sha(script),
                    "approved_request_document_sha256": sha(request),
                })
                init_audit = root / "gpu_init_audit.json"
                self.assertEqual(gpu_gate.run([
                    "--mode", "init", "--policy", str(policy),
                    "--audit", str(init_audit),
                    "--expected-before-sha256", sha(policy), "--init-json", str(init),
                ]), 0)
                approval = root / "gpu_approval.json"
                write_json(approval, {
                    "schema": gpu_gate.APPROVAL_SCHEMA, "attempt_number": 1,
                    "user_approval_verbatim": "synthetic local boundary test",
                    "occupancy_window_id": "synthetic-active-window",
                    "occupancy_hold_user_guaranteed": True,
                    "occupancy_released_user_confirmed": False,
                    "other_mainline_server_action_running_user_confirmed": False,
                    "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": 20,
                    "request_document_sha256": sha(request),
                    "runner_sha256": sha(gpu_runner.__file__),
                    "script_sha256": sha(script),
                    "review_response_sha256": "b" * 64, "review_status": "PASS",
                })
                open_audit = root / "gpu_open_audit.json"
                self.assertEqual(gpu_gate.run([
                    "--mode", "open", "--policy", str(policy),
                    "--audit", str(open_audit),
                    "--expected-before-sha256", sha(policy),
                    "--approval-json", str(approval),
                ]), 0)
                captured = {}

                def stop_at_ssh(*args, **kwargs):
                    captured["args"] = args
                    captured["kwargs"] = kwargs
                    raise SSHLaunchReached()

                with mock.patch.object(gpu_runner.subprocess, "Popen",
                                       side_effect=stop_at_ssh), \
                        self.assertRaises(SSHLaunchReached):
                    gpu_runner.run()
                self.assertEqual(captured["kwargs"].get("shell"), False)
                self.assertTrue(str(captured["args"][0][0]).lower().endswith("ssh.exe"))
                close_audit = root / "gpu_close_audit.json"
                self.assertEqual(gpu_gate.run([
                    "--mode", "close", "--policy", str(policy),
                    "--audit", str(close_audit), "--open-audit", str(open_audit),
                    "--execution-started", "yes",
                ]), 0)
                entry = json.loads(policy.read_bytes())[gpu_gate.ENTRY]
                self.assertTrue(entry["execution_forbidden"])
                self.assertFalse(any(value for key, value in entry.items()
                                     if key.endswith("_authorized")))
                self.assertEqual(entry["attempt_history"][0]["occupancy_window_id"],
                                 "synthetic-active-window")
            finally:
                gpu_gate.RECORD_ROOT, gpu_gate.RECORD = old_gate_root, old_gate_record
                (gpu_runner.POLICY, gpu_runner.PACKAGE, gpu_runner.SCRIPT,
                 gpu_runner.REQUEST, gpu_runner.RECORD_ROOT, gpu_runner.RECORD) = old_values


if __name__ == "__main__":
    unittest.main(verbosity=2)
