# -*- coding: utf-8 -*-
"""Local-logic tests for warm_stop_v4 (probe record, single use, labels); run on the server (suite warmstop4)."""
from __future__ import annotations

import hashlib
import json
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import warm_stop_v4 as ws  # noqa: E402

NOW = datetime(2026, 11, 9, 12, 0, tzinfo=timezone.utc)
DIR = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/selftests/d0warm_w0658"
LINE = "4096789       1 4096789 SNs  1:00 timeout timeout 259200 /bin/sh %s/warm.sh\n" % DIR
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


class Checks(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_valid_with_exact_path(self):
        ws.verify_probe(probe(self.root), warmer=(4096789, DIR), at=NOW)

    def test_refusals(self):
        cases = {"stale": dict(age=16 * 60), "other_command": dict(argv_last="ps -ef"),
                 "inspection_other_label": dict(insp_label="x"), "not_clear": dict(verdict="BLOCKED")}
        for i, (name, kwargs) in enumerate(cases.items()):
            with self.subTest(name), self.assertRaises(ws.StopError):
                ws.verify_probe(probe(self.root, "p%d" % i, **kwargs), warmer=(4096789, DIR), at=NOW)

    def test_exact_path_required(self):
        other = LINE.replace("d0warm_w0658", "d0warm_w9999").encode()
        folder = probe(self.root, stdout=b"PID\n" + other)
        with self.assertRaises(ws.StopError):
            ws.verify_probe(folder, warmer=(4096789, DIR), at=NOW)

    def test_probe_single_use_across_targets(self):
        claims = self.root / "claims"
        ws.claim_probe("p1", {"mode": "stop", "target": "w0658"}, claims=claims)
        with self.assertRaises(ws.StopError):
            ws.claim_probe("p1", {"mode": "stop", "target": "w0728"}, claims=claims)
        with self.assertRaises(ws.StopError):
            ws.claim_probe("p1", {"mode": "check", "target": "w0658"}, claims=claims)

    def test_labels_follow_transport(self):
        def fake(results):
            it = iter(results)
            return lambda script, record, step: next(it)
        rec = {"steps": []}
        self.assertEqual(ws.stop_or_check("stop", DIR, 1, 2, rec, run=fake([(0, "", "STOPPED"), (0, "", "EMPTY")])),
                         (True, "STOPPED_AND_RESCAN_EMPTY"))
        ok, label = ws.stop_or_check("stop", DIR, 1, 2, rec, run=fake([(0, "", "STOPPED"), (255, "", "EMPTY")]))
        self.assertFalse(ok)
        self.assertTrue(label.startswith("RESCAN_FAILED"))
        ok, label = ws.stop_or_check("stop", DIR, 1, 2, rec, run=fake([(None, "", "STOPPED")]))
        self.assertFalse(ok)
        self.assertTrue(label.startswith("STOP_FAILED"))
        ok, label = ws.stop_or_check("check", DIR, 1, 2, rec, run=fake([(1, "", "IDENTITY_VERIFIED")]))
        self.assertFalse(ok)

    def test_render(self):
        with self.assertRaises(ws.StopError):
            ws.render(ws.RESCAN, PID="1; rm", DIR="/x")
        self.assertIn("SKEW=-1", ws.script_for("stop", DIR, 1, 2, skew=-1))


if __name__ == "__main__":
    unittest.main(verbosity=2)
