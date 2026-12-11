"""Local-only tests for the calib08 aggregate GPU-status request."""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import calib08_gpu_status_runner_v1 as runner
import update_calib08_gpu_status_gate_v1 as gate


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def write_json(path, value):
    raw = (json.dumps(value, sort_keys=True, separators=(",", ":")) + "\n").encode()
    path.write_bytes(raw)
    return digest(raw)


class GateTests(unittest.TestCase):
    def test_init_open_validate_and_close_without_execution(self):
        with tempfile.TemporaryDirectory(dir=HERE) as temp:
            root = Path(temp).resolve()
            policy = root / "policy.json"
            policy.write_text('{"untouched":{"value":1}}\n', encoding="utf-8")
            before = digest(policy.read_bytes())
            init = root / "init.json"
            write_json(init, {
                "schema": gate.INIT_SCHEMA,
                "approved_gate_sha256": gate.sha256_file(gate.__file__),
                "approved_runner_sha256": gate.sha256_file(runner.__file__),
                "approved_script_sha256": runner.SCRIPT_SHA256,
                "approved_request_document_sha256": gate.sha256_file(runner.REQUEST),
            })
            init_audit = root / "init_audit.json"
            self.assertEqual(gate.run(["--mode", "init", "--policy", str(policy),
                                       "--audit", str(init_audit),
                                       "--expected-before-sha256", before,
                                       "--init-json", str(init)]), 0)
            initialized_sha = digest(policy.read_bytes())
            approval = root / "approval.json"
            write_json(approval, {
                "schema": gate.APPROVAL_SCHEMA, "attempt_number": 1,
                "user_approval_verbatim": "synthetic local gate test only",
                "other_mainline_server_action_running_user_confirmed": False,
                "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": 20,
                "request_document_sha256": gate.sha256_file(runner.REQUEST),
                "runner_sha256": gate.sha256_file(runner.__file__),
                "script_sha256": runner.SCRIPT_SHA256,
                "review_response_sha256": "a" * 64, "review_status": "PASS",
            })
            open_audit = root / "open_audit.json"
            self.assertEqual(gate.run(["--mode", "open", "--policy", str(policy),
                                       "--audit", str(open_audit),
                                       "--expected-before-sha256", initialized_sha,
                                       "--approval-json", str(approval)]), 0)
            with mock.patch.object(runner, "POLICY", policy), \
                    mock.patch.object(runner, "RECORD", root / "absent_attempt"):
                entry, policy_sha = runner.validate_policy()
            self.assertEqual(policy_sha, digest(policy.read_bytes()))
            self.assertEqual(entry["active_action"], "gpu-status")
            close_audit = root / "close_audit.json"
            self.assertEqual(gate.run(["--mode", "close", "--policy", str(policy),
                                       "--audit", str(close_audit),
                                       "--open-audit", str(open_audit),
                                       "--execution-started", "no"]), 0)
            final = json.loads(policy.read_bytes())
            self.assertEqual(final["untouched"], {"value": 1})
            self.assertTrue(final[gate.ENTRY]["execution_forbidden"])
            self.assertEqual(gate.true_switches(final[gate.ENTRY]), set())
            self.assertEqual(final[gate.ENTRY]["attempts_started"], 0)

    def test_script_contains_no_process_detail_query(self):
        raw = runner.SCRIPT.read_text(encoding="utf-8")
        self.assertNotIn("query-compute-apps", raw)
        self.assertNotIn("nvidia-smi pmon", raw)
        self.assertNotIn("/proc/<pid>", raw)
        self.assertIn("--query-gpu=", raw)
        self.assertEqual(digest(runner.SCRIPT.read_bytes()), runner.SCRIPT_SHA256)

    def test_new_entry_points_start_under_isolation_without_network(self):
        for path in (Path(gate.__file__), Path(runner.__file__)):
            result = subprocess.run([sys.executable, "-I", "-B", str(path)],
                                    stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                    timeout=15, check=False)
            self.assertEqual(result.returncode, 2)
            self.assertNotIn(b"ModuleNotFoundError", result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main(verbosity=2)
