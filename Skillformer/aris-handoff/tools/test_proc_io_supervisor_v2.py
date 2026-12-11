import json
import os
import signal
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

import proc_io_supervisor_v2 as target


@unittest.skipUnless(sys.platform.startswith("linux") and os.path.isdir("/proc"), "Linux /proc required")
class SupervisorTests(unittest.TestCase):
    def run_case(self, root, code, input_size_bytes, grace=0.2):
        work = os.path.realpath(root)
        output = os.path.join(work, "output")
        record = os.path.join(work, "receipt.json")
        result = target.supervise([sys.executable, "-I", "-B", "-c", code], record, output, work,
                                  input_size_bytes, poll_seconds=0.02, grace_seconds=grace)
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
            self.assertEqual(report["group_members_remaining_after_cleanup"], 0)

    def test_output_limit_terminates_group(self):
        with tempfile.TemporaryDirectory() as root:
            code = ("import pathlib,time; p=pathlib.Path(%r); p.mkdir(); "
                    "(p/'x').write_bytes(b'x'*(2*1024*1024)); time.sleep(2)" % os.path.join(root, "output"))
            with mock.patch.object(target, "OUTPUT_BYTES_LIMIT", 1024 * 1024):
                result, report, _ = self.run_case(root, code, 125_000_000)
            self.assertEqual(result, 3, report)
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
            self.assertEqual(result, 3, report)
            self.assertEqual(report["trigger"]["kind"], "rchar")
            self.assertGreaterEqual(report["max_observed"]["processes_observed"], 2)

    def test_waited_child_is_not_double_counted(self):
        first = target.aggregate_rows([
            {"rchar": 100, "wchar": 10, "read_bytes": 200, "write_bytes": 20},
            {"rchar": 900, "wchar": 90, "read_bytes": 1800, "write_bytes": 180},
        ])
        after_wait = target.aggregate_rows([
            {"rchar": 1000, "wchar": 100, "read_bytes": 2000, "write_bytes": 200},
        ])
        self.assertEqual(first, after_wait)
        self.assertEqual(max(first["rchar"], after_wait["rchar"]), 1000)

    def test_real_waited_child_transfer_is_not_added_twice(self):
        with tempfile.TemporaryDirectory() as root:
            source = os.path.join(root, "source.bin")
            with open(source, "wb") as handle:
                handle.write(b"z" * (4 * 1024 * 1024))
            output = os.path.join(root, "output")
            child = "import time; open(%r,'rb').read(); time.sleep(.2)" % source
            code = ("import pathlib,subprocess,sys,time; p=pathlib.Path(%r); p.mkdir(); "
                    "subprocess.run([sys.executable,'-I','-B','-c',%r],check=True); "
                    "rows=dict(x.split(':',1) for x in pathlib.Path('/proc/self/io').read_text().splitlines()); "
                    "(p/'parent_rchar.txt').write_text(rows['rchar'].strip()); time.sleep(.2)" % (output, child))
            result, report, _ = self.run_case(root, code, 125_000_000)
            parent_after_wait = int(Path(output, "parent_rchar.txt").read_text(encoding="utf-8"))
            self.assertEqual(result, 0, report)
            self.assertGreaterEqual(report["max_observed"]["processes_observed"], 2)
            self.assertLess(report["max_observed"]["rchar"], parent_after_wait + 1024 * 1024)

    def test_pid_identity_change_between_stat_and_io_is_not_attributed(self):
        calls = {os.getpid(): 0}

        def identity(pid):
            if pid != os.getpid():
                return (0, 0, 0, "S")
            calls[pid] += 1
            return (777777, 777777, calls[pid], "R")

        zeros = {key: 0 for key in target.IO_KEYS}
        with mock.patch.object(target, "proc_identity", side_effect=identity), \
                mock.patch.object(target, "proc_io", return_value=zeros):
            totals, live = target.sample_group(777777, set(), {})
        self.assertFalse(live)
        self.assertEqual(totals["rchar"], 0)

    def test_leader_exit_with_term_ignoring_descendant_is_killed(self):
        with tempfile.TemporaryDirectory() as root:
            output = os.path.join(root, "output")
            grandchild = ("import signal,time; signal.signal(signal.SIGTERM,signal.SIG_IGN); "
                          "time.sleep(10)")
            code = ("import pathlib,subprocess,sys,time; pathlib.Path(%r).mkdir(); "
                    "subprocess.Popen([sys.executable,'-I','-B','-c',%r]); time.sleep(.25)" %
                    (output, grandchild))
            result, report, _ = self.run_case(root, code, 125_000_000, grace=0.2)
            self.assertEqual(result, 4, report)
            self.assertEqual(report["status"], "supervisor_error")
            self.assertIn("leader exited", report["monitor_error"])
            self.assertIn("SIGKILL", [row["signal"] for row in report["termination_actions"]])
            self.assertEqual(report["group_members_remaining_after_cleanup"], 0, report)

    def test_term_grace_continues_measuring(self):
        with tempfile.TemporaryDirectory() as root:
            output = os.path.join(root, "output")
            code = ("import pathlib,signal,time; signal.signal(signal.SIGTERM,signal.SIG_IGN); "
                    "p=pathlib.Path(%r); p.mkdir(); f=open(p/'x','wb',buffering=0); "
                    "[(f.write(b'x'*65536),time.sleep(.02)) for _ in range(100)]" % output)
            with mock.patch.object(target, "OUTPUT_BYTES_LIMIT", 128 * 1024):
                result, report, _ = self.run_case(root, code, 125_000_000, grace=0.25)
            self.assertEqual(result, 3, report)
            self.assertEqual(report["trigger"]["kind"], "output_bytes")
            self.assertGreater(report["max_observed"]["output_bytes"], report["trigger"]["observed"])
            self.assertIn("SIGKILL", [row["signal"] for row in report["termination_actions"]])

    def test_known_member_permission_error_is_fail_closed(self):
        process = __import__("subprocess").Popen(
            [sys.executable, "-I", "-B", "-c", "import time; time.sleep(2)"], start_new_session=True)
        try:
            original = target.proc_io

            def denied(pid):
                if pid == process.pid:
                    raise PermissionError("synthetic denial")
                return original(pid)

            with mock.patch.object(target, "proc_io", side_effect=denied):
                with self.assertRaisesRegex(target.Refused, "cannot meter known group"):
                    target.sample_group(process.pid, set(), {process.pid: "known"})
        finally:
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            process.wait()

    def test_output_enumeration_error_is_fail_closed(self):
        with tempfile.TemporaryDirectory() as root:
            output = os.path.join(root, "output")
            os.mkdir(output)

            def broken_walk(*args, **kwargs):
                kwargs["onerror"](PermissionError("synthetic denial"))
                return iter(())

            with mock.patch.object(target.os, "walk", side_effect=broken_walk):
                with self.assertRaisesRegex(target.Refused, "cannot enumerate output root"):
                    target.output_bytes(output)

    def test_limit_derivation_and_physical_read_trigger(self):
        self.assertEqual(target.derived_limits(100),
                         {"read_bytes": 300, "rchar": 800, "output_bytes": 64 * 1024 * 1024})
        trigger = target.exceeded_limit({"read_bytes": 301, "rchar": 0}, 0,
                                        target.derived_limits(100))
        self.assertEqual(trigger, {"kind": "read_bytes", "limit": 300, "observed": 301})


if __name__ == "__main__":
    unittest.main()
