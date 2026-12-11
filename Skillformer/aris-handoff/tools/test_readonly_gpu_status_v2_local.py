"""Local-only structural tests for the generic read-only GPU-status v2 tools."""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import readonly_gpu_status_runner_v2 as runner
import update_readonly_gpu_status_gate_v2 as gate


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def write_json(path, value):
    raw = (json.dumps(value, sort_keys=True, separators=(",", ":")) + "\n").encode()
    Path(path).write_bytes(raw)
    return digest(raw)


@unittest.skipUnless(sys.platform == "win32", "fixed OpenSSH runner is Windows-only")
class GenericGPUStatusTests(unittest.TestCase):
    def test_request_path_and_policy_binding_are_not_calib08(self):
        self.assertNotIn("calib08", str(runner.REQUEST).lower())
        self.assertNotIn("calib08", runner.ENTRY.lower())
        self.assertEqual(runner.ENTRY, gate.ENTRY)
        self.assertTrue(runner.REQUEST.is_file())

    def test_script_has_only_aggregate_gpu_query(self):
        raw = runner.SCRIPT.read_text(encoding="utf-8")
        self.assertEqual(digest(runner.SCRIPT.read_bytes()), runner.SCRIPT_SHA256)
        self.assertIn("--query-gpu=", raw)
        for forbidden in ("query-compute-apps", "nvidia-smi pmon", "/proc/<pid>",
                          " lsof", " ps "):
            self.assertNotIn(forbidden, raw)

    def test_released_or_unguaranteed_window_is_rejected(self):
        base = {
            "schema": gate.APPROVAL_SCHEMA, "attempt_number": 1,
            "user_approval_verbatim": "synthetic local test",
            "occupancy_window_id": "synthetic-window",
            "occupancy_hold_user_guaranteed": True,
            "occupancy_released_user_confirmed": False,
            "other_mainline_server_action_running_user_confirmed": False,
            "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": 20,
            "request_document_sha256": digest(runner.REQUEST.read_bytes()),
            "runner_sha256": digest(Path(runner.__file__).read_bytes()),
            "script_sha256": runner.SCRIPT_SHA256,
            "review_response_sha256": "a" * 64, "review_status": "PASS",
        }
        with tempfile.TemporaryDirectory() as temp:
            for field, changed in (("occupancy_released_user_confirmed", True),
                                   ("occupancy_hold_user_guaranteed", False)):
                value = dict(base)
                value[field] = changed
                path = Path(temp) / (field + ".json")
                write_json(path, value)
                with self.subTest(field=field), self.assertRaisesRegex(
                        gate.Refused, "active-hold"):
                    gate.read_approval(path)

    def test_entry_points_start_under_isolation_without_network(self):
        for path in (Path(gate.__file__), Path(runner.__file__)):
            result = subprocess.run(
                [sys.executable, "-I", "-B", str(path)],
                stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                timeout=15, check=False)
            self.assertEqual(result.returncode, 2)
            self.assertNotIn(b"ModuleNotFoundError", result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main(verbosity=2)
