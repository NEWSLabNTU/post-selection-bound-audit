import json
import os
import sys
import tempfile
import unittest
from unittest import mock

import proc_io_supervisor_v1 as target


@unittest.skipUnless(sys.platform.startswith("linux") and os.path.isdir("/proc"), "Linux /proc required")
class SupervisorTests(unittest.TestCase):
    def run_case(self, root, code, input_size_bytes):
        work = os.path.realpath(root)
        output = os.path.join(work, "output")
        record = os.path.join(work, "receipt.json")
        result = target.supervise([sys.executable, "-I", "-B", "-c", code], record, output, work,
                                  input_size_bytes, poll_seconds=0.02, grace_seconds=0.2)
        with open(record, "r", encoding="utf-8") as handle:
            report = json.load(handle)
        return result, report, output

    def test_success_receipt(self):
        with tempfile.TemporaryDirectory() as root:
            code = ("import pathlib,time; p=pathlib.Path(%r); p.mkdir(); "
                    "(p/'x').write_bytes(b'x'*4096); time.sleep(.15)" % os.path.join(root, "output"))
            result, report, _ = self.run_case(root, code, 125_000_000)
            self.assertEqual(result, 0)
            self.assertEqual(report["status"], "completed")
            self.assertEqual(report["child_exit_code"], 0)
            self.assertGreaterEqual(report["max_observed"]["output_bytes"], 4096)

    def test_output_limit_terminates_group(self):
        with tempfile.TemporaryDirectory() as root:
            code = ("import pathlib,time; p=pathlib.Path(%r); p.mkdir(); "
                    "(p/'x').write_bytes(b'x'*(2*1024*1024)); time.sleep(2)" % os.path.join(root, "output"))
            with mock.patch.object(target, "OUTPUT_BYTES_LIMIT", 1024 * 1024):
                result, report, _ = self.run_case(root, code, 125_000_000)
            self.assertEqual(result, 3)
            self.assertEqual(report["trigger"]["kind"], "output_bytes")
            self.assertTrue(report["termination_actions"])
            self.assertFalse(report["partial_output_deleted"])

    def test_rchar_limit_counts_descendant(self):
        with tempfile.TemporaryDirectory() as root:
            source = os.path.join(root, "source.bin")
            with open(source, "wb") as handle:
                handle.write(b"z" * (1024 * 1024))
            output = os.path.join(root, "output")
            grandchild = "import time; open(%r,'rb').read(); time.sleep(2)" % source
            code = ("import pathlib,subprocess,sys,time; pathlib.Path(%r).mkdir(); "
                    "subprocess.Popen([sys.executable,'-I','-B','-c',%r]); time.sleep(2)" % (output, grandchild))
            with mock.patch.object(target, "RCHAR_MULTIPLIER", 1):
                result, report, _ = self.run_case(root, code, 200_000)
            self.assertEqual(result, 3)
            self.assertEqual(report["trigger"]["kind"], "rchar")
            self.assertGreaterEqual(report["max_observed"]["processes_observed"], 2)

    def test_limit_derivation_and_physical_read_trigger(self):
        self.assertEqual(target.derived_limits(100),
                         {"read_bytes": 300, "rchar": 800, "output_bytes": 64 * 1024 * 1024})
        trigger = target.exceeded_limit({"read_bytes": 301, "rchar": 0}, 0,
                                        target.derived_limits(100))
        self.assertEqual(trigger, {"kind": "read_bytes", "limit": 300, "observed": 301})


if __name__ == "__main__":
    unittest.main()
