"""Local-only tests for the pre-write control-upload wait loop."""
from __future__ import annotations

import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

import sys

TOOLS = Path(__file__).resolve().parent
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import formal_control_upload_gate_v2 as gate
import scaleout_batch_runner_v3 as runner


SCALEOUT = (TOOLS.parents[0] / "runs" /
            "SF-OBS-BOUNDARY-20261026-v1" / "local_engineering_batch3" /
            "SCALEOUT_BATCHES_20261031")
UPLOAD = SCALEOUT / "rcharv4tools03" / "control_upload.sh"
PLAN = SCALEOUT / "rcharv4tools03" / "plan.json"


class ControlGateStaticTests(unittest.TestCase):
    def test_thresholds_timeouts_and_generated_plan_are_fixed(self):
        self.assertTrue(gate.validate_constants())
        self.assertEqual(runner.CONTROL_REMOTE_SCRIPT_TIMEOUT_SECONDS, 1920)
        self.assertEqual(runner.CONTROL_SSH_LIMIT_SECONDS, 1980)
        plan = json.loads(PLAN.read_bytes())
        self.assertEqual(plan["remote_directory"],
                         "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v4_v2")
        self.assertEqual(plan["hard_gate_wait"], {
            "load1_max": 24.0, "mem_available_kib_min": 8388608,
            "io_some_avg60_max": 10.0, "io_full_avg60_max": 5.0,
            "sample_interval_seconds": 30, "max_gate_wait_seconds": 1800,
            "first_server_write_after_pass": True,
        })

    def test_generated_script_waits_before_any_server_write(self):
        text = UPLOAD.read_text(encoding="ascii")
        call = text.index("\nread_pressure\n")
        first_write = text.index("\numask 077\nmkdir -m 700")
        self.assertLess(call, first_write)
        self.assertIn("l <= 24.0 && m >= 8388608 && s <= 10.0 && f <= 5.0", text)
        self.assertIn("gate_elapsed_seconds\" -ge 1800", text)
        self.assertLessEqual(UPLOAD.stat().st_size, 256 * 1024)


@unittest.skipUnless(os.name == "posix", "bash execution requires WSL/Linux")
class ControlGateShellTests(unittest.TestCase):
    def run_case(self, sample_function):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            marker = root / "first_write_marker"
            script = root / "case.sh"
            script.write_text(
                "#!/bin/bash\nset -eu\n" + gate.PRESSURE_WAIT + "\n" +
                sample_function + "\n" +
                "sleep() { SECONDS=$((SECONDS + $1)); }\n" +
                "read_pressure\n" +
                "printf written > %s\n" % str(marker), encoding="ascii")
            result = subprocess.run(
                ["/bin/bash", str(script)], stdout=subprocess.PIPE,
                stderr=subprocess.PIPE, timeout=15, check=False)
            return result, marker.exists()

    def test_hard_failure_then_recovery_reaches_first_write(self):
        result, marker = self.run_case(r'''sample_number=0
read_pressure_sample() {
  sample_number=$((sample_number + 1))
  if [ "$sample_number" -eq 1 ]; then load1=24.01; else load1=24.0; fi
  mem_kib=8388608; io_some=10.0; io_full=5.0
}''')
        self.assertEqual(result.returncode, 0, result.stderr.decode())
        self.assertTrue(marker)
        self.assertIn(b"hard_pass=false", result.stdout)
        self.assertIn(b"PREFLIGHT_PASS samples=2 elapsed_seconds=30", result.stdout)

    def test_always_over_limit_stops_at_1800_without_first_write(self):
        result, marker = self.run_case(r'''read_pressure_sample() {
  load1=24.01; mem_kib=8388608; io_some=10.0; io_full=5.0
}''')
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(marker)
        self.assertIn(b"PREFLIGHT_TIMEOUT samples=60 elapsed_seconds=1800", result.stderr)
        self.assertEqual(result.stdout.count(b"hard_pass=false"), 60)

    def test_generated_upload_script_is_valid_bash(self):
        result = subprocess.run(["/bin/bash", "-n", str(UPLOAD)],
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                timeout=15, check=False)
        self.assertEqual(result.returncode, 0, result.stderr.decode())


if __name__ == "__main__":
    unittest.main(verbosity=2)
