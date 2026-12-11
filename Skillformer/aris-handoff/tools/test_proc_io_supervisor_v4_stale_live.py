"""Discriminating tests for the review 075 P1: a stale empty `live` set.

Each scenario runs against v3 and v4. v3 must leave the TERM-ignoring descendant
running, which proves the scenario reaches the blocked path; v4 must kill it.
"""
import hashlib
import json
import os
import signal
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

import proc_io_supervisor_v3 as v3
import proc_io_supervisor_v4 as v4


TOOLS = Path(__file__).resolve().parent
EXPECTED_SHA256 = {
    "proc_io_supervisor_v3.py": "6abd57e3f5d5a5514b7a78f94eba2a812f37f545d9a349daab32ce29ffb80343",
    "proc_io_supervisor_v4.py": "cb9c70905eebe0176c966a24aa8082629b906b53b275eeac4029a45c32bc279f",
}
DESCENDANT = ("import os,pathlib,signal,time; "
              "signal.signal(signal.SIGTERM,signal.SIG_IGN); "
              "pathlib.Path(%r).write_text(str(os.getpid())); time.sleep(30)")


def wait_for_file(path, seconds=5.0):
    deadline = time.monotonic() + seconds
    while time.monotonic() < deadline:
        if os.path.exists(path):
            return True
        time.sleep(0.01)
    return False


def is_running(target, pid):
    try:
        return target.proc_identity(pid)["state"] != "Z"
    except (FileNotFoundError, ProcessLookupError):
        return False


@unittest.skipUnless(sys.platform.startswith("linux") and hasattr(os, "waitid"), "Linux waitid/wait4 required")
class StaleEmptyLiveTests(unittest.TestCase):
    def run_scenario(self, target, root, leader_code, pid_file, **patches):
        work = os.path.realpath(root)
        record = os.path.join(work, "receipt.json")
        output = os.path.join(work, "output")
        with mock.patch.multiple(target, **patches):
            result = target.supervise([sys.executable, "-I", "-B", "-c", leader_code], record, output,
                                      work, 1024, 1024, poll_seconds=0.02, term_grace_seconds=0.2,
                                      residual_grace_seconds=0.3, kill_grace_seconds=0.5)
        report = json.loads(Path(record).read_text(encoding="utf-8"))
        pid = int(Path(pid_file).read_text(encoding="utf-8"))
        deadline = time.monotonic() + 1.0
        while time.monotonic() < deadline and is_running(target, pid):
            time.sleep(0.01)
        survived = is_running(target, pid)
        self.cleanup_descendant(target, pid, report["process_group"])
        return result, report, survived

    def cleanup_descendant(self, target, pid, pgid):
        try:
            if target.proc_identity(pid)["pgrp"] == pgid:
                os.kill(pid, signal.SIGKILL)
                os.waitpid(pid, 0)
        except (FileNotFoundError, ProcessLookupError, ChildProcessError):
            pass

    def natural_exit_case(self, target, root):
        """The leader exits before any sample, so `live` is still {}; every sample then fails."""
        pid_file = os.path.join(root, "descendant_pid")
        code = ("import os,subprocess,sys,time; "
                "subprocess.Popen([sys.executable,'-I','-B','-c',%r]); "
                "[time.sleep(0.01) for _ in range(500) if not os.path.exists(%r)]" %
                (DESCENDANT % pid_file, pid_file))
        original_peek = target.peek_exit
        calls = {"count": 0}

        def wait_for_leader_exit_once(pid):
            calls["count"] += 1
            if calls["count"] == 1:
                deadline = time.monotonic() + 5.0
                while time.monotonic() < deadline:
                    info = original_peek(pid)
                    if info is not None and os.path.exists(pid_file):
                        return info
                    time.sleep(0.01)
            return original_peek(pid)

        def always_fail(*_args, **_kwargs):
            raise target.Refused("synthetic persistent sample failure")

        return self.run_scenario(target, root, code, pid_file,
                                 peek_exit=wait_for_leader_exit_once, sample_group=always_fail)

    def monitor_failure_case(self, target, root):
        """Every sample fails from the first one on; the leader exits on TERM, its descendant does not."""
        pid_file = os.path.join(root, "descendant_pid")
        code = ("import subprocess,sys,time; "
                "subprocess.Popen([sys.executable,'-I','-B','-c',%r]); time.sleep(30)" %
                (DESCENDANT % pid_file))

        def fail_once_descendant_is_ready(*_args, **_kwargs):
            wait_for_file(pid_file)
            raise target.Refused("synthetic persistent sample failure")

        return self.run_scenario(target, root, code, pid_file, sample_group=fail_once_descendant_is_ready)

    def signals(self, report):
        return [row["signal"] for row in report["termination_actions"]]

    def test_reviewed_files_are_the_frozen_versions(self):
        for name, expected in EXPECTED_SHA256.items():
            self.assertEqual(hashlib.sha256((TOOLS / name).read_bytes()).hexdigest(), expected, name)

    def test_v3_natural_exit_leaves_descendant_running(self):
        with tempfile.TemporaryDirectory() as root:
            result, report, survived = self.natural_exit_case(v3, root)
        self.assertTrue(survived, report)
        self.assertEqual(result, 4, report)
        self.assertEqual(self.signals(report), [])

    def test_v4_natural_exit_kills_descendant(self):
        with tempfile.TemporaryDirectory() as root:
            result, report, survived = self.natural_exit_case(v4, root)
        self.assertFalse(survived, report)
        self.assertEqual(result, 4, report)
        self.assertEqual(report["status"], "supervisor_error")
        self.assertFalse(report["group_clear"])
        self.assertFalse(report["final_measurement_complete"])
        self.assertIn("SIGTERM", self.signals(report))
        self.assertGreaterEqual(self.signals(report).count("SIGKILL"), 2, report)
        self.assertTrue(any("post-KILL group measurement failed" in row for row in report["errors"]))
        self.assertTrue(any("not confirmed clear" in row for row in report["errors"]))

    def test_v3_monitor_failure_leaves_descendant_running(self):
        with tempfile.TemporaryDirectory() as root:
            result, report, survived = self.monitor_failure_case(v3, root)
        self.assertTrue(survived, report)
        self.assertEqual(result, 4, report)
        self.assertNotIn("SIGKILL", self.signals(report))

    def test_v4_monitor_failure_kills_descendant(self):
        with tempfile.TemporaryDirectory() as root:
            result, report, survived = self.monitor_failure_case(v4, root)
        self.assertFalse(survived, report)
        self.assertEqual(result, 4, report)
        self.assertEqual(report["status"], "supervisor_error")
        self.assertFalse(report["group_clear"])
        self.assertFalse(report["final_measurement_complete"])
        self.assertIn("SIGKILL", self.signals(report))


if __name__ == "__main__":
    unittest.main()
