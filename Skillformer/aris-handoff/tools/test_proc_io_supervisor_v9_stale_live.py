"""Regression tests for v7 cleanup when process-group sampling fails."""
import json
import os
import signal
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

import proc_io_supervisor_v9 as target


DESCENDANT = ("import os,pathlib,signal,time; "
              "signal.signal(signal.SIGTERM,signal.SIG_IGN); "
              "pathlib.Path(%r).write_text(str(os.getpid())); time.sleep(30)")


def running(pid):
    try:
        return target.proc_identity(pid)["state"] != "Z"
    except (FileNotFoundError, ProcessLookupError):
        return False


@unittest.skipUnless(sys.platform.startswith("linux") and hasattr(os, "waitid"),
                     "Linux waitid/wait4 required")
class SupervisorV7StaleLiveTests(unittest.TestCase):
    def run_case(self, root, code, pid_file, peek=None):
        work = os.path.realpath(root)
        record = os.path.join(work, "receipt.json")
        output = os.path.join(work, "output")

        def fail_sample(*_args, **_kwargs):
            deadline = time.monotonic() + 5.0
            while time.monotonic() < deadline and not os.path.exists(pid_file):
                time.sleep(0.01)
            raise target.Refused("synthetic persistent sample failure")

        patches = {"sample_group": fail_sample}
        if peek is not None:
            patches["peek_exit"] = peek
        with mock.patch.multiple(target, **patches):
            result = target.supervise(
                [sys.executable, "-I", "-B", "-c", code], record, output, work,
                1024, 1024, 64 * 1024 * 1024, poll_seconds=0.02,
                term_grace_seconds=0.2, residual_grace_seconds=0.3,
                kill_grace_seconds=0.5)
        report = json.loads(Path(record).read_text(encoding="utf-8"))
        pid = int(Path(pid_file).read_text(encoding="utf-8"))
        deadline = time.monotonic() + 1.0
        while time.monotonic() < deadline and running(pid):
            time.sleep(0.01)
        survived = running(pid)
        try:
            if survived and target.proc_identity(pid)["pgrp"] == report["process_group"]:
                os.kill(pid, signal.SIGKILL)
                os.waitpid(pid, 0)
        except (FileNotFoundError, ProcessLookupError, ChildProcessError):
            pass
        return result, report, survived

    def assert_killed_fail_closed(self, result, report, survived):
        self.assertFalse(survived, report)
        self.assertEqual(result, 4, report)
        self.assertEqual(report["status"], "supervisor_error")
        self.assertFalse(report["final_measurement_complete"])
        self.assertIn("SIGKILL", [row["signal"] for row in report["termination_actions"]])

    def test_leader_term_exit_descendant_ignores_term_and_residual_sample_fails(self):
        with tempfile.TemporaryDirectory() as root:
            pid_file = os.path.join(root, "descendant_pid")
            code = ("import subprocess,sys,time; "
                    "subprocess.Popen([sys.executable,'-I','-B','-c',%r]); time.sleep(30)" %
                    (DESCENDANT % pid_file))
            result, report, survived = self.run_case(root, code, pid_file)
        self.assert_killed_fail_closed(result, report, survived)

    def test_natural_leader_exit_stale_empty_live_never_counts_as_clear(self):
        with tempfile.TemporaryDirectory() as root:
            pid_file = os.path.join(root, "descendant_pid")
            code = ("import os,subprocess,sys,time; "
                    "subprocess.Popen([sys.executable,'-I','-B','-c',%r]); "
                    "[time.sleep(0.01) for _ in range(500) if not os.path.exists(%r)]" %
                    (DESCENDANT % pid_file, pid_file))
            original = target.peek_exit
            calls = {"count": 0}

            def wait_for_leader(pid):
                calls["count"] += 1
                if calls["count"] == 1:
                    deadline = time.monotonic() + 5.0
                    while time.monotonic() < deadline:
                        info = original(pid)
                        if info is not None and os.path.exists(pid_file):
                            return info
                        time.sleep(0.01)
                return original(pid)

            result, report, survived = self.run_case(root, code, pid_file, wait_for_leader)
        self.assert_killed_fail_closed(result, report, survived)
        self.assertFalse(report["group_clear"])
        self.assertTrue(any("not confirmed clear" in row for row in report["errors"]))


if __name__ == "__main__":
    unittest.main(verbosity=2)
