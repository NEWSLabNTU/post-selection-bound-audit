# -*- coding: utf-8 -*-
"""Local-logic tests for warm_stop_v3 (probe verification, record claim); run on the server (suite warmstop3)."""
from __future__ import annotations

import hashlib
import json
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import warm_stop_v3 as ws  # noqa: E402

NOW = datetime(2026, 11, 9, 12, 0, tzinfo=timezone.utc)
STDOUT = b"    PID    PPID\n4096789       1 4096789 SNs  1:00 timeout timeout 259200 /bin/sh /x/d0warm_w0658/warm.sh\n"


def probe(root, label="p1", *, age=60, outcome="COMPLETED", verdict="CLEAR", stdout=STDOUT, tamper=False):
    folder = Path(root) / label
    folder.mkdir()
    (folder / "stdout.txt").write_bytes(stdout)
    digest = hashlib.sha256(stdout).hexdigest()
    (folder / "PROBE.json").write_text(json.dumps({
        "label": label, "outcome": outcome, "exit_code": 0, "read_only": True,
        "finished_at_utc": (NOW - timedelta(seconds=age)).isoformat(), "stdout_sha256": digest}))
    (folder / "INSPECTION.json").write_text(json.dumps({"verdict": verdict, "stdout_sha256": "0" * 64 if tamper else digest}))
    return folder


class ProbeChecks(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_fresh_valid(self):
        out = ws.verify_probe(probe(self.root), must_show_pid=4096789, at=NOW)
        self.assertEqual(out["age_seconds"], 60)

    def test_refusals(self):
        cases = {"stale": dict(age=16 * 60), "future": dict(age=-30), "not_completed": dict(outcome="TIMEOUT"),
                 "not_clear": dict(verdict="BLOCKED"), "inspection_other_bytes": dict(tamper=True)}
        for i, (name, kwargs) in enumerate(cases.items()):
            with self.subTest(name), self.assertRaises(ws.StopError):
                ws.verify_probe(probe(self.root, "p%d" % i, **kwargs), at=NOW)

    def test_pid_must_be_shown(self):
        folder = probe(self.root, stdout=b"PID\n123 1 1 S 1:00 sh sh\n")
        with self.assertRaises(ws.StopError):
            ws.verify_probe(folder, must_show_pid=4096789, at=NOW)
        ws.verify_probe(folder, at=NOW)  # selftest mode needs no PID

    def test_label_must_match_folder(self):
        folder = probe(self.root, "p9")
        receipt = json.loads((folder / "PROBE.json").read_text())
        receipt["label"] = "other"
        (folder / "PROBE.json").write_text(json.dumps(receipt))
        with self.assertRaises(ws.StopError):
            ws.verify_probe(folder, at=NOW)

    def test_claim_is_exclusive(self):
        folder = self.root / "rec"
        ws.claim(folder, {"a": 1})
        self.assertTrue((folder / "ATTEMPT.json").is_file())
        with self.assertRaises(ws.StopError):
            ws.claim(folder, {"a": 2})

    def test_render_refuses_unsafe(self):
        with self.assertRaises(ws.StopError):
            ws.render(ws.RESCAN, PID="1; rm", DIR="/x")
        with self.assertRaises(ws.StopError):
            ws.render(ws.RESCAN, PID="1")  # @DIR@ unfilled


if __name__ == "__main__":
    unittest.main(verbosity=2)
