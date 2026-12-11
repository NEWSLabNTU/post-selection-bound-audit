# -*- coding: utf-8 -*-
"""Local-logic tests for warm_stop_v7; run on the server (suite warmstop7). No SSH. The only signals are signal 0
to this test process and SIGKILL to sleep processes this test itself started."""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
import tempfile
import time
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import warm_stop_v7 as ws  # noqa: E402

NOW = datetime(2026, 11, 9, 12, 0, tzinfo=timezone.utc)
PID, START, DIR, ROOT = ws.WARMERS["w0658"]
V0PID, V0START, V0DIR, V0ROOT = ws.WARMERS["w0728"]
LINE = "%d       1 %d SNs  1:00 timeout timeout 259200 /bin/sh %s/warm.sh\n" % (PID, PID, DIR)
STDOUT = ("    PID    PPID\n" + LINE).encode()


def probe(root, label="p1", *, age=60, stdout=STDOUT, argv_last=None, insp_label=None, verdict="CLEAR"):
    folder = Path(root) / label
    folder.mkdir()
    (folder / "stdout.txt").write_bytes(stdout)
    digest = hashlib.sha256(stdout).hexdigest()
    (folder / "PROBE.json").write_text(json.dumps({
        "label": label, "outcome": "COMPLETED", "exit_code": 0, "read_only": True,
        "argv": ["ssh", "host", argv_last or ws.PROBE_REMOTE],
        "finished_at_utc": (NOW - timedelta(seconds=age)).isoformat(), "stdout_sha256": digest}))
    (folder / "INSPECTION.json").write_text(json.dumps({
        "probe_label": insp_label or label, "verdict": verdict, "stdout_sha256": digest}))
    return folder


def remote(params=None):
    namespace = {"P": dict(ws.params_for("check", PID, START, DIR, ROOT), **(params or {}))}
    exec(compile(ws.REMOTE_FUNCS, "remote", "exec"), namespace)
    return namespace


class ProbeAndClaims(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.legacy = self.root / "legacy"
        self.legacy.mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def test_probe_checks(self):
        ws.verify_probe(probe(self.root), warmer=(PID, DIR), at=NOW)
        for i, kwargs in enumerate([dict(age=16 * 60), dict(argv_last="ps -ef"), dict(insp_label="x"),
                                    dict(verdict="BLOCKED"), dict(stdout=b"PID\n1 1 1 S 1:00 sh sh\n")]):
            with self.subTest(kwargs=str(kwargs)[:40]), self.assertRaises(ws.StopError):
                ws.verify_probe(probe(self.root, "q%d" % i, **kwargs), warmer=(PID, DIR), at=NOW)

    def test_single_use_shared_with_executor(self):
        used = probe(self.root, "used")
        (used / "USED_BY.json").write_text('{"entry":"a4_diagb_readback_1109"}\n')  # as executor v13 writes it
        with self.assertRaises(ws.StopError):
            ws.claim_probe(used, "warm_stop_v7:stop:w0658", self.root / "out", legacy=self.legacy)
        fresh = probe(self.root, "fresh")
        ws.claim_probe(fresh, "warm_stop_v7:stop:w0658", self.root / "out", legacy=self.legacy)
        self.assertTrue((fresh / "USED_BY.json").exists())  # executor v13 refuses a probe with this file
        for target in ("w0658", "w0728"):
            with self.subTest(target), self.assertRaises(ws.StopError):
                ws.claim_probe(fresh, "warm_stop_v7:stop:" + target, self.root / "out", legacy=self.legacy)
        old = probe(self.root, "old")
        (self.legacy / "old").mkdir()
        with self.assertRaises(ws.StopError):
            ws.claim_probe(old, "warm_stop_v7:check:w0658", self.root / "out", legacy=self.legacy)


class Labels(unittest.TestCase):
    def test_labels_follow_transport(self):
        def fake(results):
            it = iter(results)
            return lambda source, record, step: next(it)
        rec, w = {"steps": []}, ws.WARMERS["w0658"]
        self.assertEqual(ws.stop_or_check("stop", w, rec, run=fake([(0, "", "STOPPED"), (0, "", "EMPTY")])),
                         (True, "STOPPED_AND_RESCAN_EMPTY"))
        for results in ([(0, "", "STOPPED"), (255, "", "EMPTY")], [(None, "", "STOPPED")],
                        [(0, "", "STOP_ABORTED_UNVERIFIABLE")], [(0, "", "STILL_PRESENT_UNVERIFIED")]):
            with self.subTest(results=results):
                self.assertFalse(ws.stop_or_check("stop", w, rec, run=fake(results))[0])
        with self.assertRaises(ws.StopError):
            ws.program(ws.RESCAN_BODY, {"pid": 1, "dir": "/x; rm -rf"})


class Kinds(unittest.TestCase):
    def test_real_d0_loop_commands(self):
        r = remote()
        kind = lambda cmd, d=DIR, root=ROOT, extra=(): r["kind_of"](cmd, d, root, extra)  # noqa: E731
        self.assertEqual(kind(["timeout", "259200", "/bin/sh", DIR + "/warm.sh"]), "leader")
        self.assertEqual(kind(["/bin/sh", DIR + "/warm.sh"]), "sh")
        self.assertEqual(kind(["date", "+%s"]), "date")
        self.assertEqual(kind(["sleep", "120"]), "sleep")
        self.assertEqual(kind(["xargs", "-0", "cat"]), "xargs")
        self.assertEqual(kind(["cat", ROOT + "/2021.09.13.21.07.09_veh-45/matrix.npy"]), "cat")
        self.assertEqual(kind(["find", ROOT, "(", "-name", "agents.npy", "-o", "-name", "matrix.npy", ")", "-print0"]),
                         "find")
        self.assertEqual(kind(["find", V0ROOT, "-type", "f", "-print0"], V0DIR, V0ROOT), "find")
        for cmd in (["date"], ["date", "-u"], ["cat", "/etc/passwd"], ["cat", ROOT + "/../../etc/passwd"],
                    ["find", ROOT, "-delete"], ["sleep", "abc"], ["tail", "-f", "/dev/null"], ["/bin/sh", "/x/warm.sh"],
                    ["timeout", "259200", "/bin/sh", V0DIR + "/warm.sh"], ["sh", "-c", "trap x TERM"], []):
            with self.subTest(cmd=cmd):
                self.assertIsNone(kind(cmd))
        self.assertEqual(kind(["tail", "-f", "/dev/null"], extra=("tail",)), "extra")

    def test_parent_rules(self):
        r = remote({"uid": 7, "start": 100})

        def row(pid, ppid, kind, cmd=None):
            return pid, {"st": {"pid": pid, "ppid": ppid, "pgrp": 10, "session": 10, "start": 200}, "uid": (7, 7),
                         "cmd": cmd or [kind], "kind": kind}
        info = dict([row(10, 1, "leader"), row(11, 10, "sh"), row(12, 11, "sh"), row(13, 12, "date"),
                     row(14, 11, "xargs"), row(15, 14, "cat"), row(16, 11, "sleep"), row(17, 11, "cat"),
                     row(18, 10, "date"), row(19, 99, "cat"), row(20, 11, None)])
        info[10]["st"]["start"] = 100
        ok = {pid: r["verified"](info, pid, 10) for pid in info}
        self.assertTrue(all(ok[p] for p in (10, 11, 12, 13, 14, 15, 16)))
        self.assertFalse(ok[17])  # cat under the shell, not under xargs
        self.assertFalse(ok[18])  # date directly under timeout
        self.assertFalse(ok[19])  # orphan: parent not in the group
        self.assertFalse(ok[20])  # foreign command
        info[21] = row(21, 11, "sleep")[1]
        info[21]["st"]["start"] = 50  # started before the leader
        self.assertFalse(r["verified"](info, 21, 10))
        info[22] = row(22, 11, "sleep")[1]
        info[22]["st"]["session"] = 999
        self.assertFalse(r["verified"](info, 22, 10))


class Recheck(unittest.TestCase):
    def test_same_instance_and_ppid_exception(self):
        r = remote({"uid": os.getuid()})
        me = os.getpid()
        st = r["read_stat"](me)
        entry = {"st": dict(st), "uid": r["read_uid"](me), "cmd": r["read_cmd"](me)}
        self.assertEqual(r["recheck"](me, entry), "SAME")
        changed = dict(entry, cmd=entry["cmd"] + ["x"])
        self.assertEqual(r["recheck"](me, changed), "CHANGED")
        later = dict(entry, st=dict(st, start=st["start"] + 1))
        self.assertEqual(r["recheck"](me, later), "CHANGED")
        # re-parenting: accepted only when the recorded parent is a bound member that has exited
        gone = subprocess.Popen(["sleep", "0"])
        gone_fd = r["pidfd_open"](gone.pid)
        gone.wait()
        time.sleep(0.2)
        alive = subprocess.Popen(["sleep", "30"])
        alive_fd = r["pidfd_open"](alive.pid)
        try:
            moved = dict(entry, st=dict(st, ppid=gone.pid))
            self.assertEqual(r["recheck"](me, moved), "CHANGED")
            self.assertEqual(r["recheck"](me, moved, bound={gone.pid: {"fd": gone_fd}}), "SAME")
            moved_alive = dict(entry, st=dict(st, ppid=alive.pid))
            self.assertEqual(r["recheck"](me, moved_alive, bound={alive.pid: {"fd": alive_fd}}), "CHANGED")
        finally:
            r["pidfd_send_signal"](alive_fd, 9)
            alive.wait()
            os.close(alive_fd)
            os.close(gone_fd)

    def test_wait_confirmed_and_fault_hooks(self):
        r = remote()
        child = subprocess.Popen(["sleep", "0"])
        fd = r["pidfd_open"](child.pid)
        child.wait()
        try:
            self.assertEqual(r["wait_confirmed"]([(child.pid, fd)], 2), [])
            r["P"]["test_fake_alive"] = [child.pid]
            started = time.monotonic()
            self.assertEqual(r["wait_confirmed"]([(child.pid, fd)], 0.5), [child.pid])
            self.assertGreaterEqual(time.monotonic() - started, 0.5)
            r["P"]["test_kill_error"] = [child.pid]
            self.assertEqual(r["kill"](child.pid, fd), "ERROR:test_kill_error")
        finally:
            os.close(fd)

    def test_pidfd_fallback_and_exit_detection(self):
        r = remote()
        fd = r["pidfd_open"](os.getpid())
        try:
            r["pidfd_send_signal"](fd, 0)
            self.assertFalse(r["exited"](fd))
        finally:
            os.close(fd)

    def test_parse_stat(self):
        r = remote()
        st = r["parse_stat"](b"123 (a) (b)) S 1 123 123 0 -1 4194560 0 0 0 0 0 0 0 0 20 0 1 0 30712058 0 0\n", 123)
        self.assertEqual((st["ppid"], st["pgrp"], st["session"], st["start"]), (1, 123, 123, 30712058))
        self.assertEqual(remote({"test_unreadable": [999999]})["read_stat"](999999), "UNREADABLE")


if __name__ == "__main__":
    unittest.main(verbosity=2)
