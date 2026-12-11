"""Local-only tests for the waiting metadata gate and bounded clock names."""
from __future__ import annotations

import importlib.util
import hashlib
import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


HERE = Path(__file__).resolve().parent
TOOLS = HERE.parents[3] / "tools"
WSL = Path(r"C:\Windows\System32\wsl.exe")


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


metadata = load("fix_v2_metadata", TOOLS / "first_d0_metadata_receipt_runner_v2.py")
clock_gate = load("fix_v2_clock_gate", TOOLS / "update_scaleout_clock_gate_v4.py")
clock_runner = load("fix_v2_clock_runner", TOOLS / "scaleout_clock_runner_v5.py")
clock_prepare = load("fix_v2_clock_prepare", TOOLS / "prepare_reusable_clock_instance_v2.py")


class MetadataWaitTests(unittest.TestCase):
    @staticmethod
    def shortened_wait_script(sample_function, success_body, failure_body):
        wait = metadata.control_gate.PRESSURE_WAIT
        wait = wait.replace("1800", "2").replace(
            "gate_sleep_seconds=30", "gate_sleep_seconds=1")
        return (wait + "\n" + sample_function + "\n" +
                "if read_pressure; then\n" + success_body +
                "\nelse\n" + failure_body + "\nfi\n").encode("ascii")

    def run_wsl_bash(self, script):
        self.assertTrue(WSL.is_file())
        return subprocess.run(
            [str(WSL), "bash", "-s"], input=script,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            timeout=20, check=False)

    def test_generated_metadata_script_waits_before_first_write(self):
        raw = metadata.build_remote_script()
        self.assertIn(b"PREFLIGHT_TIMEOUT", raw)
        self.assertIn(b"PREFLIGHT_PASS", raw)
        mkdir = b'/usr/bin/mkdir -m 700 -- "$WORK"'
        self.assertIn(mkdir, raw)
        self.assertLess(raw.index(b"PREFLIGHT_PASS"), raw.index(mkdir))
        self.assertIn(b"/usr/bin/timeout -k 5 2520", metadata._v1.REMOTE_RUNNER.encode("ascii"))
        self.assertEqual(metadata._v1.LOCAL_TIMEOUT_SECONDS, 2580)

    def test_metadata_init_binds_current_runner_and_request(self):
        init = json.loads((HERE / "FIRST_D0_METADATA_RECEIPT_POLICY_INIT_V2.json").read_bytes())
        self.assertEqual(
            init["approved_runner_sha256"],
            hashlib.sha256(Path(metadata.__file__).read_bytes()).hexdigest())
        self.assertEqual(
            init["approved_request_document_sha256"],
            hashlib.sha256(metadata.REQUEST.read_bytes()).hexdigest())

    def test_pressure_first_fails_then_passes_and_reaches_body(self):
        sample = r'''sample_index=$((0))
read_pressure_sample() {
  sample_index=$((sample_index + 1))
  if [ "$sample_index" -eq 1 ]; then load1=99; else load1=1; fi
  mem_kib=9000000; io_some=0; io_full=0
}'''
        result = self.run_wsl_bash(self.shortened_wait_script(
            sample, "printf 'AFTER_GATE_WRITE\\n'", "exit 91"))
        self.assertEqual(result.returncode, 0, result.stderr.decode("utf-8", "replace"))
        stdout = result.stdout.decode("ascii")
        self.assertIn("hard_pass=false", stdout)
        self.assertIn("hard_pass=true", stdout)
        self.assertIn("PREFLIGHT_PASS", stdout)
        self.assertIn("AFTER_GATE_WRITE", stdout)

    def test_pressure_never_passes_and_body_is_not_reached(self):
        sample = r'''read_pressure_sample() {
  load1=99; mem_kib=9000000; io_some=0; io_full=0
}'''
        result = self.run_wsl_bash(self.shortened_wait_script(
            sample, "printf 'AFTER_GATE_WRITE\\n'; exit 92",
            "printf 'EXPECTED_TIMEOUT_REFUSAL\\n'"))
        self.assertEqual(result.returncode, 0, result.stderr.decode("utf-8", "replace"))
        stdout = result.stdout.decode("ascii")
        self.assertIn("EXPECTED_TIMEOUT_REFUSAL", stdout)
        self.assertNotIn("AFTER_GATE_WRITE", stdout)
        self.assertIn("PREFLIGHT_TIMEOUT", result.stderr.decode("ascii"))


class ClockNameTests(unittest.TestCase):
    GOOD = "scaleout_clock_remeasure_a12345678"  # nine-character suffix
    BAD = "scaleout_clock_remeasure_a123456789"  # ten-character suffix

    def test_gate_and_runner_accept_nine_reject_ten(self):
        gate_root = clock_gate.RECORDS_BASE / self.GOOD
        runner_root = clock_runner.RECORDS_BASE / self.GOOD
        clock_gate.configure(self.GOOD, gate_root)
        clock_runner.configure(self.GOOD, runner_root)
        with self.assertRaises(clock_gate._v3.Refused):
            clock_gate.configure(self.BAD, clock_gate.RECORDS_BASE / self.BAD)
        with self.assertRaises(clock_runner._v4.Refused):
            clock_runner.configure(self.BAD, clock_runner.RECORDS_BASE / self.BAD)
        with self.assertRaises(clock_gate._v3.Refused):
            clock_gate.configure(self.GOOD, clock_gate.RECORDS_BASE / "wrong")

    def test_preparer_binds_new_gate_runner_and_rejects_ten(self):
        base = Path(tempfile.mkdtemp(prefix="clock_name_test_", dir=HERE))
        old_base = clock_prepare._v1.RECORDS_BASE
        clock_prepare._v1.RECORDS_BASE = base
        try:
            result = clock_prepare.prepare(self.GOOD)
            init = json.loads(Path(result["init_json"]).read_bytes())
            self.assertEqual(init["entry_name"], self.GOOD)
            self.assertEqual(init["approved_gate_sha256"], clock_prepare.GATE_SHA256)
            self.assertEqual(init["approved_runner_sha256"], clock_prepare.RUNNER_SHA256)
            with self.assertRaises(clock_prepare.Refused):
                clock_prepare.prepare(self.BAD)
            self.assertFalse(os.path.lexists(base / self.BAD))
        finally:
            clock_prepare._v1.RECORDS_BASE = old_base
            shutil.rmtree(base)


if __name__ == "__main__":
    unittest.main(verbosity=2)
