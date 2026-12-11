"""Formal local-only real-gate/real-runner/real-driver clock tests.

The production gate and runner v2 are used against a byte-for-byte copy of the
real policy.  Only ``subprocess.Popen`` at the SSH boundary is replaced.  The
successful runner record is then passed unchanged to the pinned real driver's
``validate_clock_measurement``.  No network call is possible in this test.
"""
from __future__ import annotations

import hashlib
import json
import shutil
import sys
import tempfile
import time
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest import mock


PROJECT = Path(r"D:\Codex\Skillformer")
TOOLS = PROJECT / "aris-handoff" / "tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))
import formal_scaleout_driver_v11 as driver
import scaleout_clock_runner_v2 as runner
import update_scaleout_clock_gate_v1 as gate


REAL_POLICY = PROJECT / "aris-handoff" / "config" / "execution_policy.json"
INIT = runner.PACKAGE / "CLOCK_POLICY_INIT_V2.json"
LIGHT_V4 = TOOLS / "scaleout_light_runner_v4.py"
LIGHT_V4_SHA256 = "fdc29f937093df71fa4b8ce319b527c39f7213ad1c9877f80701a9c178e5eeaf"
TEST_TEMP_ROOT = runner.PACKAGE / "CLOCK_LOCAL_TEST_TEMP_V2"


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def write_json(path, value):
    raw = (json.dumps(value, sort_keys=True, ensure_ascii=True,
                      separators=(",", ":")) + "\n").encode("utf-8")
    Path(path).write_bytes(raw)
    return digest(raw)


class BoundaryReached(Exception):
    pass


class FakeProcess:
    def __init__(self, server_time_bytes):
        self.server_time_bytes = server_time_bytes
        self.returncode = 0

    def communicate(self, timeout=None):
        return self.server_time_bytes, b""

    def kill(self):
        self.returncode = -9


@unittest.skipUnless(sys.platform == "win32", "fixed transport is Windows-only")
class ClockBoundaryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.real_policy_sha = digest(REAL_POLICY.read_bytes())
        TEST_TEMP_ROOT.mkdir(exist_ok=False)

    @classmethod
    def tearDownClass(cls):
        if TEST_TEMP_ROOT.is_dir() and not any(TEST_TEMP_ROOT.iterdir()):
            TEST_TEMP_ROOT.rmdir()

    def tearDown(self):
        self.assertEqual(digest(REAL_POLICY.read_bytes()), self.real_policy_sha)
        self.assertEqual(digest(LIGHT_V4.read_bytes()), LIGHT_V4_SHA256)

    def approval(self, **changes):
        value = {
            "schema": gate.APPROVAL_SCHEMA,
            "attempt_number": 1,
            "user_approval_verbatim": "synthetic local-only approval",
            "occupancy_window_id": "synthetic-clock-hold",
            "occupancy_hold_user_guaranteed": True,
            "occupancy_released_user_confirmed": False,
            "other_mainline_server_action_running_user_confirmed": False,
            "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": 20,
            "vpn_connected_user_confirmed": True,
            "local_awake_user_confirmed": True,
            "request_document_sha256": digest(runner.REQUEST.read_bytes()),
            "runner_sha256": digest(Path(runner.__file__).read_bytes()),
            "clock_tool_sha256": runner.CLOCK_TOOL_SHA256,
            "driver_formula_source_sha256": runner.DRIVER_FORMULA_SOURCE_SHA256,
            "review_response_sha256": "a" * 64,
            "review_status": "PASS",
        }
        value.update(changes)
        return value

    def initialized(self, temp):
        root = Path(temp)
        policy = root / "policy.json"
        shutil.copyfile(REAL_POLICY, policy)
        record_root = root / "records"
        record_root.mkdir()
        gate.RECORD_ROOT = record_root
        gate.RECORD = record_root / "CLOCK_MEASURE_ATTEMPT1"
        runner.POLICY = policy
        runner.RECORD_ROOT = record_root
        runner.RECORD = gate.RECORD
        audit = root / "init_audit.json"
        before = digest(policy.read_bytes())
        self.assertEqual(gate.run([
            "--mode", "init", "--policy", str(policy), "--audit", str(audit),
            "--expected-before-sha256", before, "--init-json", str(INIT),
        ]), 0)
        return root, policy, record_root

    def open_gate(self, root, policy, approval=None):
        approval_path = root / "approval.json"
        write_json(approval_path, approval or self.approval())
        audit = root / "open_audit.json"
        self.assertEqual(gate.run([
            "--mode", "open", "--policy", str(policy), "--audit", str(audit),
            "--expected-before-sha256", digest(policy.read_bytes()),
            "--approval-json", str(approval_path),
        ]), 0)
        return audit

    def close_gate(self, root, policy, open_audit, started):
        audit = root / "close_audit.json"
        self.assertEqual(gate.run([
            "--mode", "close", "--policy", str(policy), "--audit", str(audit),
            "--open-audit", str(open_audit),
            "--execution-started", "yes" if started else "no",
        ]), 0)
        entry = json.loads(policy.read_text(encoding="utf-8"))[gate.ENTRY]
        self.assertTrue(entry["execution_forbidden"])
        self.assertEqual({key for key, value in entry.items()
                          if key.endswith("_authorized") and value}, set())

    def assert_open_rejected(self, changes, message="active-hold facts differ"):
        with tempfile.TemporaryDirectory(dir=str(TEST_TEMP_ROOT)) as temp:
            root, policy, _ = self.initialized(temp)
            approval_path = root / "approval.json"
            write_json(approval_path, self.approval(**changes))
            with self.assertRaisesRegex(gate.Refused, message):
                gate.run([
                    "--mode", "open", "--policy", str(policy),
                    "--audit", str(root / "open_audit.json"),
                    "--expected-before-sha256", digest(policy.read_bytes()),
                    "--approval-json", str(approval_path),
                ])
            self.assertFalse(gate.RECORD.exists())

    def test_real_gate_and_runner_reach_exact_ssh_popen_boundary(self):
        with tempfile.TemporaryDirectory(dir=str(TEST_TEMP_ROOT)) as temp:
            root, policy, _ = self.initialized(temp)
            open_audit = self.open_gate(root, policy)
            calls = []

            def boundary(argv, **kwargs):
                calls.append((argv, kwargs))
                raise BoundaryReached()

            with mock.patch.object(runner.subprocess, "Popen", side_effect=boundary), \
                    self.assertRaises(BoundaryReached):
                runner.run()
            self.assertEqual(len(calls), 1)
            argv, kwargs = calls[0]
            self.assertEqual(argv[0], r"C:\Windows\System32\OpenSSH\ssh.exe")
            self.assertFalse(kwargs["shell"])
            self.assertEqual(argv[-1], "/usr/bin/date -u +%s.%N")
            self.close_gate(root, policy, open_audit, True)

    def test_runner_record_with_minus_240_offset_passes_real_driver(self):
        with tempfile.TemporaryDirectory(dir=str(TEST_TEMP_ROOT)) as temp:
            root, policy, record_root = self.initialized(temp)
            open_audit = self.open_gate(root, policy)
            epoch_ns = time.time_ns() - 240 * 10 ** 9
            seconds, nanos = divmod(epoch_ns, 10 ** 9)
            output = ("%d.%09d\n" % (seconds, nanos)).encode("ascii")
            with mock.patch.object(runner.subprocess, "Popen",
                                   return_value=FakeProcess(output)):
                summary = runner.run()
            self.assertEqual(summary["status"], "CLOCK_MEASURE_PASS_PENDING_ACCEPTANCE")
            self.assertTrue(summary["driver_formula"]["passes"])
            self.assertNotIn("driver_formula", summary["result"])
            measurement = (record_root / "CLOCK_MEASURE_ATTEMPT1" /
                           "clock_measurement.json")
            raw = measurement.read_bytes()
            value = json.loads(raw)
            self.assertEqual(set(value), set(driver.CLOCK_MEASUREMENT_KEYS))
            self.assertNotIn("driver_formula", value)
            self.assertGreaterEqual(value["server_clock_offset_seconds"], -242)
            self.assertLessEqual(value["server_clock_offset_seconds"], -239)
            pin = {"path": str(measurement), "sha256": digest(raw)}
            accepted = driver.validate_clock_measurement(
                pin, value["server_clock_offset_seconds"], datetime.now(timezone.utc))
            self.assertEqual(accepted, value)
            self.close_gate(root, policy, open_audit, True)

    def test_formula_failure_is_fail_closed_after_one_synthetic_launch(self):
        with tempfile.TemporaryDirectory(dir=str(TEST_TEMP_ROOT)) as temp:
            root, policy, record_root = self.initialized(temp)
            open_audit = self.open_gate(root, policy)
            epoch_ns = time.time_ns() - 400 * 10 ** 9
            seconds, nanos = divmod(epoch_ns, 10 ** 9)
            output = ("%d.%09d\n" % (seconds, nanos)).encode("ascii")
            calls = []

            def fake_popen(*args, **kwargs):
                calls.append((args, kwargs))
                return FakeProcess(output)

            with mock.patch.object(runner.subprocess, "Popen", side_effect=fake_popen):
                summary = runner.run()
            self.assertEqual(len(calls), 1)
            self.assertEqual(summary["status"], "CLOCK_MEASURE_FAILED_NO_RETRY")
            self.assertFalse(summary["driver_formula"]["passes"])
            self.assertFalse((record_root / "CLOCK_MEASURE_ATTEMPT1" /
                              "clock_measurement.json").exists())
            self.close_gate(root, policy, open_audit, True)

    def test_wrong_request_sha_is_rejected_before_runner_can_open(self):
        self.assert_open_rejected(
            {"request_document_sha256": "b" * 64}, "approval bytes differ")

    def test_quiet_window_below_20_minutes_is_rejected(self):
        self.assert_open_rejected({
            "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": 19})

    def test_released_occupancy_is_rejected(self):
        self.assert_open_rejected({"occupancy_released_user_confirmed": True})

    def test_unguaranteed_occupancy_is_rejected(self):
        self.assert_open_rejected({"occupancy_hold_user_guaranteed": False})

    def test_empty_occupancy_window_id_is_rejected(self):
        self.assert_open_rejected({"occupancy_window_id": ""})

    def test_fourth_true_switch_is_rejected_before_popen(self):
        with tempfile.TemporaryDirectory(dir=str(TEST_TEMP_ROOT)) as temp:
            root, policy, _ = self.initialized(temp)
            self.open_gate(root, policy)
            value = json.loads(policy.read_text(encoding="utf-8"))
            value[gate.ENTRY]["rogue_authorized"] = True
            policy.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                              encoding="utf-8")
            calls = []
            with mock.patch.object(runner.subprocess, "Popen",
                                   side_effect=lambda *a, **k: calls.append((a, k))):
                with self.assertRaisesRegex(runner.Refused, "not exactly open"):
                    runner.run()
            self.assertEqual(calls, [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
