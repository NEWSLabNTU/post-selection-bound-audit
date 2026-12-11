"""Local-only M1/M2 tests for first-D0 metadata gate/runner v3.

The M1 test never replaces either module's RECORD constant.  It uses the real
gate and runner against a policy copy, replaces only the final SSH Popen, then
exercises close(execution-started=yes) and record-result(PASS).  M2 runs the
real generated bash bytes in local WSL after replacing only remote/proc paths.
"""
from __future__ import annotations

import base64
import hashlib
import importlib.util
import json
import os
import shutil
import subprocess
import unittest
from pathlib import Path
from unittest import mock


HERE = Path(__file__).resolve().parent
HANDOFF = HERE.parents[3]
TOOLS = HANDOFF / "tools"
REAL_POLICY = HANDOFF / "config" / "execution_policy.json"
INIT = HERE / "FIRST_D0_METADATA_RECEIPT_POLICY_INIT_V3.json"
WSL = Path(r"C:\Windows\System32\wsl.exe")


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot import " + str(path))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


runner = load("metadata_v3_test_runner",
              TOOLS / "first_d0_metadata_receipt_runner_v3.py")
gate = load("metadata_v3_test_gate",
            TOOLS / "update_first_d0_metadata_receipt_gate_v2.py")


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":"),
                       ensure_ascii=True) + "\n").encode("ascii")


def wsl_path(path):
    path = Path(path).resolve()
    drive = path.drive[0].lower()
    tail = path.as_posix().split(":", 1)[1]
    return "/mnt/%s%s" % (drive, tail)


class FakeProcess:
    def __init__(self, stdout):
        self._stdout = stdout
        self.returncode = None

    def communicate(self, input=None, timeout=None):
        if input is None or timeout != runner._v2._v1.LOCAL_TIMEOUT_SECONDS:
            raise AssertionError("runner communicate boundary differs")
        self.returncode = 0
        return self._stdout, b""

    def kill(self):
        raise AssertionError("successful synthetic transport must not be killed")


class MetadataV3Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        root = os.environ.get("SKILLFORMER_METADATA_V3_TEST_EVIDENCE")
        if not root:
            raise RuntimeError("SKILLFORMER_METADATA_V3_TEST_EVIDENCE is required")
        cls.evidence = Path(root).resolve()
        cls.evidence.mkdir(parents=True, exist_ok=False)
        if runner.RECORD != gate.RECORD:
            raise AssertionError("real runner/gate RECORD constants differ")
        if os.path.lexists(runner.RECORD):
            raise AssertionError("real fixed metadata record already exists")

    def receipt_stdout(self):
        receipt = canonical({
            "schema": "skillformer_parent_engineering_receipt_v2",
            "status": "ENGINEERING_ACCEPTED",
            "role": "D0",
            "parent_log": "2021.05.14.00.01.18_veh-30",
            "numeric_arrays_read_by_receipt": False,
            "scientific_conclusion": False,
        })
        receipt_sha = hashlib.sha256(receipt).hexdigest()
        lines = [
            b"PREFLIGHT load1=1 mem_kib=9000000 io_some_avg60=0 io_full_avg60=0",
            b"CONTROL formal_parent_receipt_v2.py "
            + runner._v2._v1.RECEIPT_TOOL_SHA256.encode("ascii") + b" 400 1",
            b"CONTROL receipt_spec.json "
            + runner._v2._v1.RECEIPT_SPEC_SHA256.encode("ascii") + b" 400 1",
            b"CONTROL acceptance_decision.json "
            + runner._v2._v1.ACCEPTANCE_DECISION_SHA256.encode("ascii") + b" 400 1",
            b"TOOL_RETURN_CODE=0",
            b"RECEIPT_SHA256=" + receipt_sha.encode("ascii"),
            b"RECEIPT_BYTES=" + str(len(receipt)).encode("ascii"),
            runner._v2._v1.RECEIPT_BEGIN.rstrip(b"\n"),
            base64.b64encode(receipt),
            runner._v2._v1.RECEIPT_END.rstrip(b"\n"),
            b"STREAM_COMPLETE",
        ]
        return b"\n".join(lines) + b"\n"

    def test_real_gate_runner_close_and_record_result_without_record_patch(self):
        policy = self.evidence / "policy_copy.json"
        shutil.copyfile(REAL_POLICY, policy)
        init_audit = self.evidence / "init_audit.json"
        self.assertEqual(gate.run([
            "--mode", "init", "--policy", str(policy),
            "--audit", str(init_audit),
            "--expected-before-sha256", sha(policy),
            "--init-json", str(INIT),
        ]), 0)
        approval = self.evidence / "approval.json"
        approval.write_bytes(canonical({
            "schema": gate.APPROVAL_SCHEMA,
            "attempt_number": 1,
            "user_approval_verbatim": "synthetic local-only M1 test",
            "occupancy_window_id": "metadata-v3-local-test",
            "occupancy_hold_user_guaranteed": True,
            "occupancy_released_user_confirmed": False,
            "other_mainline_server_action_running_user_confirmed": False,
            "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": 20,
            "vpn_connected_user_confirmed": True,
            "local_awake_user_confirmed": True,
            "request_document_sha256": sha(runner.REQUEST),
            "runner_sha256": sha(Path(runner.__file__)),
            "receipt_tool_sha256": runner._v2._v1.RECEIPT_TOOL_SHA256,
            "receipt_spec_sha256": runner._v2._v1.RECEIPT_SPEC_SHA256,
            "acceptance_decision_sha256":
                runner._v2._v1.ACCEPTANCE_DECISION_SHA256,
            "review_response_sha256": "a" * 64,
            "review_status": "PASS",
        }))
        open_audit = self.evidence / "open_audit.json"
        self.assertEqual(gate.run([
            "--mode", "open", "--policy", str(policy),
            "--audit", str(open_audit),
            "--expected-before-sha256", sha(policy),
            "--approval-json", str(approval),
        ]), 0)
        old_policy = runner._v2._v1.POLICY
        runner._v2._v1.POLICY = policy
        try:
            fake = FakeProcess(self.receipt_stdout())
            with mock.patch.object(runner._v2._v1.subprocess, "Popen",
                                   return_value=fake), \
                    mock.patch.object(runner._v2._v1.sys, "argv", [
                        str(Path(runner.__file__)), "metadata-receipt"]):
                self.assertEqual(runner.main(), 0)
        finally:
            runner._v2._v1.POLICY = old_policy
        self.assertTrue(runner.RECORD.is_dir())
        close_audit = self.evidence / "close_audit.json"
        self.assertEqual(gate.run([
            "--mode", "close", "--policy", str(policy),
            "--audit", str(close_audit),
            "--open-audit", str(open_audit),
            "--execution-started", "yes",
        ]), 0)
        acceptance = self.evidence / "acceptance.md"
        review = self.evidence / "review.md"
        acceptance.write_text("synthetic engineering acceptance\n", encoding="utf-8")
        review.write_text("synthetic cross-family PASS\n", encoding="utf-8")
        summary = runner.RECORD / "SUMMARY.json"
        result_audit = self.evidence / "record_result_audit.json"
        self.assertEqual(gate.run([
            "--mode", "record-result", "--policy", str(policy),
            "--audit", str(result_audit),
            "--expected-before-sha256", sha(policy),
            "--result", "PASS",
            "--summary-status", "METADATA_RECEIPT_PASS_PENDING_ACCEPTANCE",
            "--summary-sha256", sha(summary),
            "--acceptance-report", str(acceptance),
            "--review-response", str(review),
            "--review-response-sha256", sha(review),
        ]), 0)
        entry = json.loads(policy.read_bytes())[gate.ENTRY]
        self.assertEqual(entry["result_status"], "PASS")
        self.assertEqual(entry["attempts_started"], 1)
        self.assertTrue(entry["execution_forbidden"])
        self.assertIsNone(entry["active_action"])
        self.assertFalse(any(entry[key] for key in gate.AUTH))

    def run_missing_proc_case(self, name, pressure_text, missing_load):
        case = self.evidence / name
        case.mkdir()
        load = case / "loadavg"
        mem = case / "meminfo"
        pressure = case / "pressure_io"
        if not missing_load:
            load.write_text("1.00 0.00 0.00 1/1 1\n", encoding="ascii")
        mem.write_text("MemAvailable:    9000000 kB\n", encoding="ascii")
        pressure.write_text(pressure_text, encoding="ascii")
        work = case / "work"
        raw = runner.build_remote_script()
        self.assertIn(b"\nread_pressure\n", raw)
        self.assertNotIn(b"read_pressure ||", raw)
        replacements = {
            runner._v2._v1.REMOTE_WORK.encode("ascii"):
                wsl_path(work).encode("ascii"),
            b"/proc/loadavg": wsl_path(load).encode("ascii"),
            b"/proc/meminfo": wsl_path(mem).encode("ascii"),
            b"/proc/pressure/io": wsl_path(pressure).encode("ascii"),
        }
        for old, new in replacements.items():
            self.assertIn(old, raw)
            raw = raw.replace(old, new)
        result = subprocess.run(
            [str(WSL), "bash", "-s"], input=raw,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            timeout=30, check=False)
        (case / "stdout.bin").write_bytes(result.stdout)
        (case / "stderr.bin").write_bytes(result.stderr)
        (case / "exit_code.txt").write_text(str(result.returncode) + "\n",
                                             encoding="ascii")
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(work.exists())
        self.assertNotIn(b"STREAM_COMPLETE", result.stdout)

    def test_real_generated_script_missing_field_fails_before_write(self):
        self.run_missing_proc_case(
            "missing_field", "some avg10=0.00 avg60=0.00 avg300=0.00 total=0\n",
            missing_load=False)

    def test_real_generated_script_missing_proc_file_fails_before_write(self):
        self.run_missing_proc_case(
            "missing_proc", "some avg10=0 avg60=0 avg300=0 total=0\n"
            "full avg10=0 avg60=0 avg300=0 total=0\n",
            missing_load=True)


if __name__ == "__main__":
    unittest.main(verbosity=2)
