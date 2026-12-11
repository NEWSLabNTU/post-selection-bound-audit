"""Local-only real-gate/real-runner check for rcharv4tools02.

The test copies the real locked policy, opens the copied entry through the real
gate, and invokes the real runner.  Only subprocess.Popen is replaced, exactly
at the point where SSH would otherwise start.  No server connection is made.
"""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock


PACKAGE = Path(__file__).resolve().parent
HANDOFF = PACKAGE.parents[3]
TOOLS = HANDOFF / "tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import scaleout_batch_runner_v2 as batch_runner
import scaleout_light_runner_v4 as light_runner
import update_execution_policy_gate_v8 as batch_gate


REAL_POLICY = HANDOFF / "config" / "execution_policy.json"
BATCH_ID = "rcharv4tools02"
ENTRY = "scaleout_batch_" + BATCH_ID
BATCH_SOURCE = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
                "local_engineering_batch3" / "SCALEOUT_BATCHES_20261031" /
                BATCH_ID)
REQUEST = PACKAGE / "FULL_SCALE_RCHAR_V4_TOOLS_REUPLOAD_EXECUTION_REQUEST_V1.md"
REVIEW_SHA256 = "fcb7ac97e3fa4df2f34ba58e06e36385b2ce707f5b27088792e3d6a7c00cff5a"


class SSHLaunchReached(BaseException):
    """Sentinel deliberately outside Exception so the runner cannot swallow it."""


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write_json(path, value):
    raw = (json.dumps(value, sort_keys=True, separators=(",", ":")) + "\n").encode()
    Path(path).write_bytes(raw)


@unittest.skipUnless(os.name == "nt", "the fixed OpenSSH runner is Windows-only")
class RcharV4Tools02BoundaryTest(unittest.TestCase):
    def test_real_gate_and_runner_reach_only_the_ssh_popen_boundary(self):
        real_policy_before = sha256(REAL_POLICY)
        with tempfile.TemporaryDirectory(dir=PACKAGE) as temporary:
            root = Path(temporary).resolve()
            policy_copy = root / "execution_policy.copy.json"
            shutil.copy2(REAL_POLICY, policy_copy)
            batches = root / "batches"
            batch = batches / BATCH_ID
            batch.mkdir(parents=True)
            for name in ("control_upload.sh", "control_upload_manifest.json", "plan.json"):
                shutil.copy2(BATCH_SOURCE / name, batch / name)

            copied_entry = json.loads(policy_copy.read_bytes()).get(ENTRY)
            self.assertIsInstance(copied_entry, dict)
            self.assertTrue(copied_entry["execution_forbidden"])
            self.assertFalse(any(value for key, value in copied_entry.items()
                                 if key.endswith("_authorized")))

            old_gate_root = batch_gate.BATCHES_ROOT
            old_runner_root = batch_runner._v1.BATCHES_ROOT
            old_runner_policy = batch_runner._v1.POLICY
            batch_gate.BATCHES_ROOT = batches
            batch_runner._v1.BATCHES_ROOT = batches
            batch_runner._v1.POLICY = policy_copy
            try:
                approval = root / "approval.json"
                write_json(approval, {
                    "schema": batch_gate.APPROVAL_SCHEMA,
                    "batch_id": BATCH_ID,
                    "action": "control-upload",
                    "attempt_number": 1,
                    "user_approval_verbatim":
                        "synthetic local-only SSH-boundary test; no execution approval",
                    "other_mainline_hold_until_release_verbatim":
                        "synthetic active hold for local-only policy-copy validation",
                    "other_mainline_server_action_running_user_confirmed": False,
                    "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": 20,
                    "request_document_sha256": sha256(REQUEST),
                    "runner_sha256": sha256(batch_runner.__file__),
                    "plan_sha256": sha256(batch / "plan.json"),
                    "review_response_sha256": REVIEW_SHA256,
                    "review_status": "PASS",
                })
                open_audit = root / "open_audit.json"
                self.assertEqual(batch_gate.run([
                    "--mode", "open", "--entry", ENTRY,
                    "--policy", str(policy_copy), "--audit", str(open_audit),
                    "--expected-before-sha256", sha256(policy_copy),
                    "--approval-json", str(approval),
                ]), 0)

                captured = {}

                def stop_at_ssh(*args, **kwargs):
                    captured["args"] = args
                    captured["kwargs"] = kwargs
                    raise SSHLaunchReached()

                with mock.patch.object(light_runner.subprocess, "Popen",
                                       side_effect=stop_at_ssh) as popen_mock, \
                        self.assertRaises(SSHLaunchReached):
                    batch_runner.main([BATCH_ID, "control-upload"])

                popen_mock.assert_called_once()
                self.assertEqual(captured["kwargs"].get("shell"), False)
                self.assertIs(captured["kwargs"].get("stdin"), subprocess.PIPE)
                self.assertTrue(str(captured["args"][0][0]).lower().endswith("ssh.exe"))

                close_audit = root / "close_audit.json"
                self.assertEqual(batch_gate.run([
                    "--mode", "close", "--entry", ENTRY,
                    "--policy", str(policy_copy), "--audit", str(close_audit),
                    "--open-audit", str(open_audit), "--execution-started", "yes",
                ]), 0)
                final_entry = json.loads(policy_copy.read_bytes())[ENTRY]
                self.assertTrue(final_entry["execution_forbidden"])
                self.assertIsNone(final_entry["active_action"])
                self.assertFalse(any(value for key, value in final_entry.items()
                                     if key.endswith("_authorized")))
                self.assertEqual(final_entry["actions"]["control-upload"]
                                 ["attempts_started"], 1)
            finally:
                batch_gate.BATCHES_ROOT = old_gate_root
                batch_runner._v1.BATCHES_ROOT = old_runner_root
                batch_runner._v1.POLICY = old_runner_policy

        self.assertEqual(sha256(REAL_POLICY), real_policy_before)


if __name__ == "__main__":
    unittest.main(verbosity=2)
