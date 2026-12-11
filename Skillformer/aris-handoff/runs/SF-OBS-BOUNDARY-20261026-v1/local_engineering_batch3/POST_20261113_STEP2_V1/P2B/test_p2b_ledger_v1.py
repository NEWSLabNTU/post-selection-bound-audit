# -*- coding: utf-8 -*-
"""attempt_ledger_v2 (package 2b; PACKAGE2B_DESIGN_ADDENDUM_V3.md sections 2, 4.4) on batch-E rows (server, CPU).
Suite `p2bledger`.
1  every row of every Q segment registered once (explicit empty histories, both paths) under one owner record;
2  ownership: a calibration plan schema is refused; a plan folder without the v2 owner record, or with another
   owner record, is refused for reads and writes;
3  first-lock freeze: after QLOCK/lock.json exists, every Q1 event is refused while Q1c rows still take events;
4  v1 events are unchanged: launch, stage 1, stage 2 on a Q1c row; a second register_plan refused.
"""
from __future__ import annotations

import hashlib
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
P1 = HERE.parent.parent / "POST_20261110_FORMAL_CHAIN_V1"
sys.path[:0] = [str(HERE), str(P1), str(HERE.parent)]
import s2_paths_v1  # noqa: E402,F401

import attempt_ledger_v2 as L  # noqa: E402
import e_roster_v2 as er  # noqa: E402
import test_p2b_units_v1 as u  # noqa: E402
import test_rules_v2 as t2  # noqa: E402

RESULTS = {}


def sha(text):
    return hashlib.sha256(text.encode()).hexdigest()


class LedgerV2(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.fx = u.Fx()

    def register_all(self):
        count = 0
        for segment in er.SEGMENTS["Q"]:
            led = L.Ledger(self.root, er.PLAN_SCHEMA_E, self.fx.sha, segment, er.ATTENTION["Q"],
                           "d" * 64 if segment in er.SEGMENT_LOCK else None)
            for row in self.fx.plan["segments"][segment]["rows"]:
                led.register_plan(row)
                count += 1
        return count

    def test_1_register_all(self):
        count = self.register_all()
        self.assertEqual(count, sum(len(self.fx.plan["segments"][s]["rows"]) for s in er.SEGMENTS["Q"]))
        self.assertTrue((self.root / self.fx.sha[:8] / L.OWNER_NAME).is_file())
        RESULTS["1_registered"] = count

    def test_2_ownership(self):
        with self.assertRaises(L.LedgerError):
            L.Ledger(self.root, er.PLAN_SCHEMA_UCAL, self.fx.sha, er.CALIBRATION_SEGMENT, "qk_rms", None)
        self.register_all()
        owner = self.root / self.fx.sha[:8] / L.OWNER_NAME
        raw = owner.read_bytes()
        led = L.Ledger(self.root, er.PLAN_SCHEMA_E, self.fx.sha, "Q1c", er.ATTENTION["Q"], None)
        row = self.fx.plan["segments"]["Q1c"]["rows"][0]
        owner.write_bytes(raw.replace(b"attempt_ledger_v2", b"attempt_ledger_v1"))
        with self.assertRaises(L.LedgerError):
            led.state(row)
        owner.unlink()
        with self.assertRaises(L.LedgerError):
            led.state(row)
        owner.write_bytes(raw)
        led.state(row)
        RESULTS["2_ownership"] = "ucal refused; foreign or missing owner refused"

    def test_3_freeze_and_4_events(self):
        self.register_all()
        q1 = L.Ledger(self.root, er.PLAN_SCHEMA_E, self.fx.sha, "Q1", er.ATTENTION["Q"], None)
        q1c = L.Ledger(self.root, er.PLAN_SCHEMA_E, self.fx.sha, "Q1c", er.ATTENTION["Q"], None)
        row1 = self.fx.plan["segments"]["Q1"]["rows"][0]
        rowc = self.fx.plan["segments"]["Q1c"]["rows"][0]
        with self.assertRaises(L.LedgerError):
            q1c.register_plan(rowc)
        lock = self.root / self.fx.sha[:8] / "QLOCK"
        lock.mkdir()
        (lock / "lock.json").write_bytes(b"{}")
        with self.assertRaises(L.LedgerError):
            q1.register_launch(row1, "s2_k1_" + row1["run_id"], sha("r1"), "a4_s2e_x_b1", sha("l1"))
        a = "s2_k1_" + rowc["run_id"]
        q1c.register_launch(rowc, a, sha("rc"), "a4_s2e_x_b2", sha("lc"))
        q1c.stage1(rowc, a, {"status": "COMPLETE", "readback_entry": "rb", "summary_sha256": "a" * 64}, "rb", sha("s1"))
        q1c.stage2(rowc, a, "COMPLETE_ACCEPTED", "ev", "b" * 64, sha("s2"), gate_inputs=t2.gate_flat(rowc["updates"]))
        history, pending, n = q1c.state(rowc)
        self.assertEqual((len(history["attempts"]), pending, n), (1, None, 3))
        RESULTS["3_4_freeze_events"] = "Q1 frozen after the lock; Q1c events proceed"


if __name__ == "__main__":
    import json
    result = unittest.main(exit=False, verbosity=2).result
    print("RESULTS " + json.dumps(RESULTS, sort_keys=True, default=str))
    sys.exit(0 if result.wasSuccessful() else 1)
