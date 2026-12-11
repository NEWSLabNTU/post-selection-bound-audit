import json
import os
import signal
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

import proc_io_supervisor_v3 as target


@unittest.skipUnless(sys.platform.startswith("linux") and hasattr(os, "waitid"), "Linux waitid/wait4 required")
class SupervisorV3Tests(unittest.TestCase):
    def run_case(self, root, code, poll=0.02, residual=0.3):
        work = os.path.realpath(root)
        output = os.path.join(work, "output")
        record = os.path.join(work, "receipt.json")
        result = target.supervise([sys.executable, "-I", "-B", "-c", code], record, output, work,
                                  1024, 1024, poll_seconds=poll, term_grace_seconds=0.2,
                                  residual_grace_seconds=residual, kill_grace_seconds=0.5)
        report = json.loads(Path(record).read_text(encoding="utf-8"))
        return result, report, output

    def test_success_uses_final_waitid_proc_io_wait4_record(self):
        with tempfile.TemporaryDirectory() as root:
            output = os.path.join(root, "output")
            code = ("import pathlib; p=pathlib.Path(%r); p.mkdir(); "
                    "(p/'x').write_bytes(b'x'*4096)" % output)
            result, report, _ = self.run_case(root, code)
            self.assertEqual(result, 0, report)
            self.assertEqual(report["status"], "completed")
            self.assertTrue(report["final_measurement_complete"])
            self.assertEqual(len(report["final_records"]), 1)
            self.assertIn("waitid_WNOWAIT", report["final_records"][0]["final_measurement"])
            self.assertIsInstance(report["final_records"][0]["wait4"]["ru_inblock"], int)
            self.assertIsNone(report["early_stop_trigger"])

    def test_exit_tail_output_limit_is_caught_by_final_not_polling(self):
        with tempfile.TemporaryDirectory() as root:
            output = os.path.join(root, "output")
            code = ("import pathlib; p=pathlib.Path(%r); p.mkdir(); "
                    "(p/'x').write_bytes(b'x'*(2*1024*1024))" % output)
            with mock.patch.object(target, "OUTPUT_BYTES_LIMIT", 1024 * 1024):
                result, report, _ = self.run_case(root, code, poll=0.5)
            self.assertEqual(result, 3, report)
            self.assertEqual(report["final_limit_trigger"]["kind"], "output_bytes")
            self.assertIsNone(report["early_stop_trigger"])
            self.assertTrue(report["final_measurement_complete"])

    def test_exit_tail_rchar_limit_is_caught_by_final_not_polling(self):
        with tempfile.TemporaryDirectory() as root:
            source = os.path.join(root, "source.bin")
            Path(source).write_bytes(b"x" * (2 * 1024 * 1024))
            output = os.path.join(root, "output")
            code = ("import pathlib; pathlib.Path(%r).mkdir(); "
                    "open(%r, 'rb').read()" % (output, source))
            small_limits = {"read_bytes": 1 << 60, "rchar": 1024 * 1024,
                            "output_bytes": 1 << 60}
            with mock.patch.object(target, "derived_limits", return_value=small_limits):
                result, report, _ = self.run_case(root, code, poll=0.5)
            self.assertEqual(result, 3, report)
            self.assertEqual(report["final_limit_trigger"]["kind"], "rchar")
            self.assertIsNone(report["early_stop_trigger"])
            self.assertTrue(report["final_measurement_complete"])

    def test_first_sample_failure_kills_with_bounded_wait_and_writes_receipt(self):
        with tempfile.TemporaryDirectory() as root:
            output = os.path.join(root, "output")
            ready = os.path.join(root, "child_ready")
            code = ("import pathlib,signal,time; pathlib.Path(%r).mkdir(); "
                    "signal.signal(signal.SIGTERM,signal.SIG_IGN); pathlib.Path(%r).touch(); "
                    "time.sleep(30)" % (output, ready))

            def fail_after_child_installs_handler(*_args, **_kwargs):
                deadline = time.monotonic() + 2.0
                while time.monotonic() < deadline:
                    if os.path.exists(ready):
                        raise target.Refused("synthetic first sample failure")
                    time.sleep(0.01)
                raise target.Refused("child readiness timeout before synthetic first sample failure")

            started = time.monotonic()
            with mock.patch.object(target, "sample_group", side_effect=fail_after_child_installs_handler):
                result, report, _ = self.run_case(root, code)
            self.assertLess(time.monotonic() - started, 3.0)
            self.assertEqual(result, 4, report)
            self.assertEqual(report["status"], "supervisor_error")
            self.assertIn("synthetic first sample failure", report["monitor_error"])
            signals = [row["signal"] for row in report["termination_actions"]]
            self.assertIn("SIGTERM", signals)
            self.assertIn("SIGKILL", signals)
            self.assertTrue(report["final_records"])

    def test_unavailable_final_proc_accounting_fails_closed_with_receipt(self):
        with tempfile.TemporaryDirectory() as root:
            output = os.path.join(root, "output")
            code = ("import pathlib; pathlib.Path(%r).mkdir()" % output)
            original = target.read_meter

            def fail_only_for_zombie(entry):
                if target.proc_identity(entry["pid"])["state"] == "Z":
                    raise PermissionError("synthetic zombie io denial")
                return original(entry)

            with mock.patch.object(target, "read_meter", side_effect=fail_only_for_zombie):
                result, report, _ = self.run_case(root, code)
            self.assertEqual(result, 4, report)
            self.assertEqual(report["status"], "supervisor_error")
            self.assertFalse(report["final_measurement_complete"])
            self.assertTrue(any("final measurement failed" in row for row in report["errors"]))

    def test_launch_failure_writes_receipt_without_unbounded_wait(self):
        with tempfile.TemporaryDirectory() as root:
            work = os.path.realpath(root)
            output = os.path.join(work, "output")
            record = os.path.join(work, "receipt.json")
            started = time.monotonic()
            result = target.supervise([os.path.join(work, "missing-command")], record, output,
                                      work, 1024, 1024, poll_seconds=0.02,
                                      term_grace_seconds=0.2, residual_grace_seconds=0.2,
                                      kill_grace_seconds=0.2)
            self.assertLess(time.monotonic() - started, 2.0)
            report = json.loads(Path(record).read_text(encoding="utf-8"))
            self.assertEqual(result, 4, report)
            self.assertEqual(report["status"], "supervisor_error")
            self.assertTrue(any("FileNotFoundError" in row for row in report["errors"]))

    def test_previously_metered_pid_stat_permission_loss_is_fail_closed(self):
        process = __import__("subprocess").Popen(
            [sys.executable, "-I", "-B", "-c", "import time; time.sleep(30)"],
            start_new_session=True)
        handles = {}
        try:
            row = target.proc_identity(process.pid)
            target.open_meter(row, handles)
            original = target.proc_identity

            def deny_known_pid(pid):
                if pid == process.pid:
                    raise PermissionError("synthetic stat denial")
                return original(pid)

            with mock.patch.object(target, "proc_identity", side_effect=deny_known_pid):
                with self.assertRaisesRegex(target.Refused, "previously metered pid"):
                    target.sample_group(process.pid, handles, set())
        finally:
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            process.wait(timeout=2.0)
            for entry in handles.values():
                entry["handle"].close()

    def test_budget_formula_includes_shards_map_and_fixed_environment(self):
        limits = target.derived_limits(100, 200)
        self.assertEqual(limits["read_bytes"], 300 + 2 * 1024 * 1024 * 1024)
        self.assertEqual(limits["rchar"], 4 * 300 + 512 * 1024 * 1024)

    def test_complete_wrapper_runs_real_formal_v5_entry_and_spawn(self):
        tools = Path(__file__).resolve().parent
        python = Path(sys.executable).resolve()
        required = ["/usr/bin/nice", "/usr/bin/timeout", "/usr/bin/env", "/usr/bin/choom",
                    "/usr/bin/prlimit", "/usr/bin/time"]
        if not all(Path(path).is_file() for path in required):
            self.skipTest("complete util-linux/GNU wrapper unavailable")
        with tempfile.TemporaryDirectory() as root:
            work = os.path.realpath(root)
            case = os.path.join(work, "full_case")
            record = os.path.join(work, "full_receipt.json")
            time_report = os.path.join(work, "time.txt")
            home = os.path.join(work, "home")
            temp = os.path.join(work, "tmp")
            os.mkdir(home)
            os.mkdir(temp)
            command = [
                "/usr/bin/nice", "-n", "19", "/usr/bin/timeout", "-k", "5", "120",
                "/usr/bin/env", "-i", "PATH=/usr/bin:/bin", "HOME=" + home,
                "XDG_CACHE_HOME=" + os.path.join(home, ".cache"),
                "XDG_CONFIG_HOME=" + os.path.join(home, ".config"),
                "MPLCONFIGDIR=" + os.path.join(home, ".mpl"), "TMPDIR=" + temp,
                "LANG=C.UTF-8", "LC_ALL=C.UTF-8", "CUDA_VISIBLE_DEVICES=", "OMP_NUM_THREADS=1",
                "MKL_NUM_THREADS=1", "OPENBLAS_NUM_THREADS=1",
                "/usr/bin/choom", "-n", "1000", "--", "/usr/bin/prlimit",
                "--as=8589934592", "--fsize=50331648", "--", "/usr/bin/time", "-v", "-o", time_report,
                str(python), "-E", "-s", "-B", str(tools / "synthetic_formal_data_extract_v5_entry_v1.py"),
                "--root", case,
            ]
            result = target.supervise(command, record, case, work, 1024, 1024,
                                      poll_seconds=0.05, term_grace_seconds=1.0,
                                      residual_grace_seconds=2.0, kill_grace_seconds=1.0)
            report = json.loads(Path(record).read_text(encoding="utf-8"))
            self.assertEqual(result, 0, report)
            self.assertEqual(report["status"], "completed")
            self.assertTrue(report["final_measurement_complete"])
            self.assertGreaterEqual(report["polling_max_observed"]["processes_observed"], 3)
            self.assertLessEqual(report["residual_grace_observed_seconds"], 2.1)
            self.assertTrue(Path(time_report).is_file())
            summary = Path(case, "formal_output", "D0", "summary.json")
            self.assertTrue(summary.is_file())
            self.assertEqual(json.loads(summary.read_bytes())["schema"], "skillformer_formal_extract_summary_v5")
            joined = " ".join(report["command"])
            for token in ("/usr/bin/nice", "/usr/bin/timeout", "/usr/bin/env", "/usr/bin/choom",
                          "/usr/bin/prlimit", "/usr/bin/time", "formal_data_extract_v5"):
                self.assertIn(token, joined)


if __name__ == "__main__":
    unittest.main()
