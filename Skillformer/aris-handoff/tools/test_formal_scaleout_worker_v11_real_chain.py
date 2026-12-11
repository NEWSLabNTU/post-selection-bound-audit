"""Run worker v11's one fixed command through the real supervisor v9 and real wrappers.

Linux only.  Everything is under a temp directory: the extractor and receipt tool are
stubs, and no server, DB, map, array or label is touched.  This proves the fixed
command actually starts and finishes; it does not prove the real extraction.
"""
from __future__ import annotations

import json
import os
import shutil
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

from unittest import mock

import formal_scaleout_remote_worker_v11 as target
from test_formal_scaleout_remote_worker_v11 import PARENT, Fixture, pin, sha


SUPERVISOR = Path(__file__).resolve().parent / "proc_io_supervisor_v9.py"
GOOD_STUB = """
import os, sys
output = sys.argv[sys.argv.index("--output") + 1]
os.makedirs(os.path.join(output, "D0"))
for name in ("--policy", "--freeze", "--parents", "--request", "--contract"):
    assert os.path.isfile(sys.argv[sys.argv.index(name) + 1])
print("stub extractor finished")
"""
FAILING_STUB = "import sys\nsys.exit(7)\n"
# Leaves a child behind in the same process group, so the whole group must be stopped.
SLEEPING_STUB = """
import subprocess, sys, time
subprocess.Popen([sys.executable, "-c", "import time; time.sleep(600)"])
time.sleep(600)
"""


def live_processes_mentioning(text):
    found = []
    for name in os.listdir("/proc"):
        if not name.isdigit() or int(name) == os.getpid():
            continue
        try:
            raw = Path("/proc", name, "cmdline").read_bytes()
            state = Path("/proc", name, "stat").read_text().rsplit(")", 1)[1].split()[0]
        except OSError:
            continue
        if text.encode() in raw and state != "Z":
            found.append(int(name))
    return found


def live_session_members(session):
    found = []
    for name in os.listdir("/proc"):
        if not name.isdigit():
            continue
        try:
            fields = Path("/proc", name, "stat").read_text().rsplit(")", 1)[1].split()
        except OSError:
            continue
        if int(fields[3]) == session and fields[0] != "Z":
            found.append(int(name))
    return found


class RealChainFixture(Fixture):
    def __init__(self, root, stub):
        super().__init__(root)
        work = self.work.resolve()
        python = work / "env" / "sf_server_cu128" / "bin" / "python"
        python.parent.mkdir(parents=True)
        python.write_text('#!/bin/sh\nexec "%s" "$@"\n' % os.path.realpath(sys.executable),
                          encoding="utf-8")
        python.chmod(0o755)
        (work / "tmp" / "home").mkdir(parents=True)
        (work / "tmp" / "t").mkdir()
        shutil.copy2(str(SUPERVISOR), str(self.supervisor))
        self.extract_tool.write_text(stub, encoding="utf-8")
        self.request["supervisor_tool"] = pin(self.supervisor)
        self.request["extraction_tool"] = pin(self.extract_tool)
        self.request["extraction_argv"] = target.expected_extraction_argv(
            self.request, self.limits, work, self.attempt.resolve(), self.role_dir.resolve(),
            self.request["evidence"])
        self.now = datetime.now(timezone.utc)
        self.rewrite(true_start_deadline_utc=(self.now + timedelta(hours=2)).isoformat(),
                     true_next_mainline_action_utc=(self.now + timedelta(hours=3)).isoformat())

    def run_real(self):
        cutoff = self.now + timedelta(hours=2) - timedelta(seconds=300)
        with mock.patch.object(target, "WORK_ROOT", str(self.work.resolve())):
            return target.run(
            str(self.request_path.resolve()), self.request_sha, self.limits,
            expected_start_cutoff=cutoff.isoformat(), expected_stat_sha=sha(self.stat),
            expected_map_sha=sha(self.map), expected_clock_binding=self.binding(),
            expected_parent=PARENT, expected_attempt="attempt-1", handshake_fn=lambda: None,
            sleep_fn=lambda _seconds: None,
            pressure_fn=lambda: {"load1": 1.0, "mem_available_kib": 16 * 1024 * 1024,
                                 "io_some_avg60": 0.5, "io_full_avg60": 0.25},
            disk_free_fn=lambda _path: 1 << 50)


@unittest.skipUnless(sys.platform.startswith("linux"), "real wrappers need Linux")
class RealChainTests(unittest.TestCase):
    def test_fixed_command_runs_through_the_real_supervisor(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = RealChainFixture(root, GOOD_STUB)
            result = fixture.run_real()
            self.assertEqual(result["status"], "ENGINEERING_ACCEPTED")
            evidence = fixture.request["evidence"]
            receipt = json.loads(Path(evidence["supervisor_receipt"]).read_bytes())
            self.assertEqual(receipt["schema"], "skillformer_proc_io_supervisor_receipt_v5")
            self.assertEqual(receipt["status"], "completed")
            self.assertEqual(receipt["leader_exit_code"], 0)
            self.assertIs(receipt["group_clear"], True)
            self.assertEqual(receipt["errors"], [])
            self.assertEqual(receipt["command"][:3], ["/usr/bin/nice", "-n", "19"])
            self.assertEqual(Path(evidence["stdout"]).read_bytes(), b"stub extractor finished\n")
            self.assertTrue(Path(evidence["gnu_time"]).is_file())
            self.assertTrue(fixture.role_dir.is_dir())

    def test_outer_timeout_stops_the_extraction_group_through_the_supervisor(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = RealChainFixture(root, SLEEPING_STUB)
            evidence = fixture.request["evidence"]
            fixture.attempt.mkdir()
            code, timed_out, error = target.bounded_process(
                fixture.request["extraction_argv"], evidence["stdout"], evidence["stderr"], 3.0)
            self.assertTrue(timed_out)
            self.assertIsNone(error)
            receipt = json.loads(Path(evidence["supervisor_receipt"]).read_bytes())
            self.assertEqual(receipt["status"], "supervisor_error")
            self.assertIn("external termination", receipt["monitor_error"])
            self.assertIs(receipt["group_clear"], True)
            self.assertEqual([row["signal"] for row in receipt["termination_actions"]][:2],
                             ["SIGTERM", "SIGKILL"])
            self.assertEqual(live_session_members(receipt["session"]), [])
            self.assertEqual(live_processes_mentioning(str(fixture.extract_tool)), [])

    def test_failing_extractor_is_refused_and_preserved(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = RealChainFixture(root, FAILING_STUB)
            with self.assertRaisesRegex(target.Refused, "exit code differs"):
                fixture.run_real()
            evidence = fixture.request["evidence"]
            receipt = json.loads(Path(evidence["supervisor_receipt"]).read_bytes())
            self.assertEqual(receipt["status"], "child_failed")
            self.assertIs(receipt["group_clear"], True)
            self.assertFalse((fixture.attempt / "parent_receipt.json").exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
