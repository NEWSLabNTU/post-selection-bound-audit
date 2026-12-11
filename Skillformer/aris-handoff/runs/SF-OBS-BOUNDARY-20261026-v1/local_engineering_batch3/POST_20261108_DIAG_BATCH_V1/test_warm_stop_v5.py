# -*- coding: utf-8 -*-
"""Local-logic tests for warm_stop_v5; run on the server (suite warmstop5). No SSH, no signals."""
from __future__ import annotations

import hashlib
import json
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import warm_stop_v5 as ws  # noqa: E402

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


class Probe(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_valid(self):
        ws.verify_probe(probe(self.root), warmer=(PID, DIR), at=NOW)

    def test_refusals(self):
        cases = {"stale": dict(age=16 * 60), "other_command": dict(argv_last="ps -ef"),
                 "inspection_other_label": dict(insp_label="x"), "not_clear": dict(verdict="BLOCKED")}
        for i, (name, kwargs) in enumerate(cases.items()):
            with self.subTest(name), self.assertRaises(ws.StopError):
                ws.verify_probe(probe(self.root, "p%d" % i, **kwargs), warmer=(PID, DIR), at=NOW)
        with self.assertRaises(ws.StopError):
            ws.verify_probe(probe(self.root, "q", stdout=b"PID\n1 1 1 S 1:00 sh sh\n"), warmer=(PID, DIR), at=NOW)


class SingleUse(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.legacy = self.root / "legacy"
        self.legacy.mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def test_probe_used_by_executor_is_refused(self):
        folder = probe(self.root)
        (folder / "USED_BY.json").write_text('{"entry":"a4_diagb_readback_1109"}\n')  # as the executor writes it
        with self.assertRaises(ws.StopError):
            ws.claim_probe(folder, "warm_stop_v5:stop:w0658", self.root / "out", legacy=self.legacy)

    def test_claim_writes_the_executor_marker_and_is_single_use(self):
        folder = probe(self.root)
        ws.claim_probe(folder, "warm_stop_v5:stop:w0658", self.root / "out", legacy=self.legacy)
        marker = json.loads((folder / "USED_BY.json").read_text())
        self.assertEqual(marker["entry"], "warm_stop_v5:stop:w0658")
        # execute_delegated_action_v13 refuses a probe whose USED_BY.json exists; a second v5 use is refused too
        for target in ("w0658", "w0728"):
            with self.subTest(target), self.assertRaises(ws.StopError):
                ws.claim_probe(folder, "warm_stop_v5:stop:" + target, self.root / "out", legacy=self.legacy)

    def test_v4_claim_is_refused(self):
        folder = probe(self.root)
        (self.legacy / folder.name).mkdir()
        with self.assertRaises(ws.StopError):
            ws.claim_probe(folder, "warm_stop_v5:check:w0658", self.root / "out", legacy=self.legacy)


class Labels(unittest.TestCase):
    def test_labels_follow_transport(self):
        def fake(results):
            it = iter(results)
            return lambda source, record, step: next(it)
        rec = {"steps": []}
        w = ws.WARMERS["w0658"]
        self.assertEqual(ws.stop_or_check("stop", w, rec, run=fake([(0, "", "STOPPED"), (0, "", "EMPTY")])),
                         (True, "STOPPED_AND_RESCAN_EMPTY"))
        self.assertFalse(ws.stop_or_check("stop", w, rec, run=fake([(0, "", "STOPPED"), (255, "", "EMPTY")]))[0])
        self.assertFalse(ws.stop_or_check("stop", w, rec, run=fake([(None, "", "STOPPED")]))[0])
        self.assertFalse(ws.stop_or_check("stop", w, rec, run=fake([(0, "", "STOP_ABORTED_UNVERIFIABLE")]))[0])
        self.assertFalse(ws.stop_or_check("check", w, rec, run=fake([(1, "", "IDENTITY_VERIFIED")]))[0])

    def test_program_refuses_unsafe_values(self):
        with self.assertRaises(ws.StopError):
            ws.program(ws.RESCAN_BODY, {"pid": 1, "dir": "/x; rm -rf"})


class RemoteHelpers(unittest.TestCase):
    def test_allowed_commands_of_the_real_warmers(self):
        r = remote()
        ok = [["timeout", "259200", "/bin/sh", DIR + "/warm.sh"], ["/bin/sh", DIR + "/warm.sh"], ["xargs", "-0", "cat"],
              ["cat", ROOT + "/2021.09.13.21.07.09_veh-45/matrix.npy", ROOT + "/x/agents.npy"],
              ["find", ROOT, "(", "-name", "agents.npy", "-o", "-name", "matrix.npy", ")", "-print0"],
              ["sleep", "120"]]
        for cmd in ok:
            with self.subTest(cmd=cmd):
                self.assertTrue(r["allowed_cmd"](cmd, DIR, ROOT))
        self.assertTrue(r["allowed_cmd"](["find", V0ROOT, "-type", "f", "-print0"], V0DIR, V0ROOT))
        bad = [["cat", "/etc/passwd"], ["cat", ROOT + "X/a.npy"], ["cat", ROOT + "/../../etc/passwd"],
               ["find", "/", "-print0"], ["find", ROOT, "-delete"], ["sleep", "abc"], ["tail", "-f", "/dev/null"],
               ["/bin/sh", "/other/warm.sh"], ["timeout", "259200", "/bin/sh", V0DIR + "/warm.sh"],
               ["/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python", "-B", "train_entry.py"],
               []]
        for cmd in bad:
            with self.subTest(cmd=cmd):
                self.assertFalse(r["allowed_cmd"](cmd, DIR, ROOT))
        self.assertTrue(r["allowed_cmd"](["tail", "-f", "/dev/null"], DIR, ROOT, ("tail",)))

    def test_parse_stat_with_parentheses_in_comm(self):
        r = remote()
        raw = b"123 (a) (b)) S 1 123 123 0 -1 4194560 0 0 0 0 0 0 0 0 20 0 1 0 30712058 0 0\n"
        st = r["parse_stat"](raw, 123)
        self.assertEqual((st["ppid"], st["pgrp"], st["session"], st["start"]), (1, 123, 123, 30712058))

    def test_pidfd_fallback_works_here(self):
        import os
        r = remote()
        fd = r["pidfd_open"](os.getpid())
        try:
            r["pidfd_send_signal"](fd, 0)  # signal 0 to ourselves: delivery check only
            self.assertFalse(r["exited"](fd))
        finally:
            os.close(fd)

    def test_unreadable_hook(self):
        r = remote({"test_unreadable": [999999]})
        self.assertEqual(r["read_stat"](999999), "UNREADABLE")
        self.assertEqual(r["read_stat"](2 ** 22 + 12345), "EXITED")  # no such process


if __name__ == "__main__":
    unittest.main(verbosity=2)
