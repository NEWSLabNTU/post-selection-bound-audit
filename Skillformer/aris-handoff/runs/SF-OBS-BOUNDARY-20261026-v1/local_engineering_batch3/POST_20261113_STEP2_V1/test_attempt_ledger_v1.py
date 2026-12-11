# -*- coding: utf-8 -*-
"""attempt_ledger_v1 (package 2a, design V2 section 3.7) on calibration rows (server, CPU). Suite `ledger1`.

Design acceptance tests (PACKAGE2_DESIGN_ADDENDUM_V2 section 6; carry-forward items 2, 3, 6, 7):
1  paused never-started row -> NEVER_STARTED attempt -> launchable again, k+1 appended, old attempt kept, and the
   history passes stage v19 check_continuation;
2  blocking: pending launch (before any C7), UNKNOWN, stage-1 transport, stage-2 pending, EVIDENCE_INCOMPLETE rereads 0
   -> not launchable and register_launch refused; a launch timed out after its SSH call cannot be withdrawn, a launch
   refused before its SSH call is withdrawn and the row is launchable again;
3  EVIDENCE_INCOMPLETE then a successful reread: same attempt id and request SHA, rereads 1, no duplicate;
4  exhausted reread: incomplete twice -> CLOSED; a third stage 2 and a requeue are refused;
5  reread transport failure: history unchanged, transition recorded, the reread still available;
6  OOM: one tier-A retry with the prior attempt kept, a second refused by the registered limit; tier B needs a
   REGISTERED_OOM ruling, NOT_OOM stays closed;
7  integrity: an edited h<n>, a broken chain, an interrupted write, an extra file, a second register_plan, an event out
   of the table, an event for another attempt id -> refused.
Also: first/second stage-1 transport then stage 1 gives one attempt; pending state is never read as empty (item 2).
"""
from __future__ import annotations

import copy
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
P1 = HERE.parent / "POST_20261110_FORMAL_CHAIN_V1"
sys.path[:0] = [str(HERE), str(P1)]
import s2_paths_v1  # noqa: E402,F401  (closure folders; pinned bytes checked)

import a4_remote_stage_v19 as stage  # noqa: E402
import attempt_ledger_v1 as L  # noqa: E402
import e_attempt_schema_v1 as sch  # noqa: E402
import e_roster_v1 as er  # noqa: E402
import test_rules_v2 as t2  # noqa: E402
from formal_data_boundary_v3 import canonical  # noqa: E402

PLAN_SHA = "c" * 64
RESULTS = {}


def sha(text):
    return hashlib.sha256(text.encode()).hexdigest()


class Base(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.led = L.Ledger(self.root, er.PLAN_SCHEMA_UCAL, PLAN_SHA, er.CALIBRATION_SEGMENT,
                            er.CALIBRATION_ATTENTION, None)
        self.row = t2.cal_rows()[0]
        self.rid = self.row["run_id"]
        self.led.register_plan(self.row)
        self.k = 0

    def aid(self, k=None):
        return "s2_k%d_%s" % (self.k if k is None else k, self.rid)

    def launch(self, rulings=None):
        self.k += 1
        a = self.aid()
        self.led.register_launch(self.row, a, sha("req" + a), "launch_%d" % self.k, sha("lrec" + a), rulings)
        return a

    def s1(self, a, status, rulings=None, n="rb"):
        entry = "%s_%s" % (n, a)
        return self.led.stage1(self.row, a, {"status": status, "readback_entry": entry, "summary_sha256": "a" * 64},
                               entry, sha("s1" + entry), rulings)

    def s2(self, a, status, rulings=None, n="ev", kind=None):
        entry = "%s_%s" % (n, a)
        failure = gate = None
        if status == "FAILED_ACCEPTED":
            failure = t2.failure_for(a, kind or "oom")
        elif status == "COMPLETE_ACCEPTED":
            gate = t2.gate_flat(self.row["updates"])
        return self.led.stage2(self.row, a, status, entry, "b" * 64, sha("s2" + entry), failure=failure,
                               gate_inputs=gate, rulings=rulings)

    def state(self, rulings=None):
        return self.led.state(self.row, rulings)


class Lifecycle(Base):
    def test_1_paused_then_continuation(self):
        a1 = self.launch()
        self.assertFalse(self.led.launchable(self.row))
        self.s1(a1, "NOT_STARTED_PAUSED")
        history, pending, _ = self.state()
        self.assertIsNone(pending)
        self.assertEqual(sch.dispositions_of(history, self.led.identity(self.row), retry_limit=1), ["NEVER_STARTED"])
        self.assertTrue(self.led.launchable(self.row))
        record = {"schema": stage.CONTINUATION_SCHEMA, "plan_sha256": PLAN_SHA, "segment": er.CALIBRATION_SEGMENT,
                  "histories": {self.rid: history}, "rulings": {}}
        path = self.root / "cont.json"
        path.write_bytes(canonical(record))
        pin = {"path": str(path), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
        rows = {self.rid: (er.PLAN_SCHEMA_UCAL, PLAN_SHA, er.CALIBRATION_SEGMENT, self.row, er.CALIBRATION_ATTENTION,
                           self.aid(2))}
        got = stage.check_continuation({"continuation": pin}, {"plan_sha256": PLAN_SHA,
                                                                "segment": er.CALIBRATION_SEGMENT}, rows)
        self.assertEqual(got, pin["sha256"])
        a2 = self.launch()
        self.s1(a2, "COMPLETE")
        self.s2(a2, "COMPLETE_ACCEPTED")
        history, _, n = self.state()
        self.assertEqual([a["attempt_id"] for a in history["attempts"]], [a1, a2])
        self.assertFalse(self.led.launchable(self.row))
        RESULTS["1_paused_continuation"] = {"versions": n + 1, "attempts": 2}

    def test_2_blocking_states(self):
        out = {}
        # pending launch before any stage-1 or C7 evidence
        a = self.launch()
        history, pending, _ = self.state()
        self.assertEqual(history["attempts"], [])  # history bytes unchanged ...
        self.assertIsNotNone(pending)  # ... but the row is pending, never empty and launchable
        self.assertFalse(self.led.launchable(self.row))
        with self.assertRaises(L.LedgerError):
            self.led.register_launch(self.row, self.aid(9), sha("x"), "launch_x", sha("y"))
        with self.assertRaises(L.LedgerError):  # SSH call made (timed out): never withdrawn
            self.led.launch_withdrawn(self.row, a, "wd_1", sha("wd"), 1)
        out["pending"] = "blocked"
        # stage-1 transport, then UNKNOWN
        self.led.stage1_transport(self.row, a, "rbt_1", sha("t1"))
        self.assertFalse(self.led.launchable(self.row))
        out["stage1_transport"] = "blocked"
        self.s1(a, "UNKNOWN")
        self.assertFalse(self.led.launchable(self.row))
        with self.assertRaises(L.LedgerError):
            self.s2(a, "COMPLETE_ACCEPTED")
        out["unknown"] = "blocked; no stage 2"
        RESULTS["2_blocking"] = out

    def test_2b_stage2_pending_and_incomplete_block(self):
        a = self.launch()
        self.s1(a, "COMPLETE")
        self.assertFalse(self.led.launchable(self.row))
        self.s2(a, "EVIDENCE_INCOMPLETE")
        self.assertFalse(self.led.launchable(self.row))
        with self.assertRaises(L.LedgerError):
            self.led.register_launch(self.row, self.aid(5), sha("q"), "launch_q", sha("r"))

    def test_2c_withdraw_before_ssh(self):
        a = self.launch()
        self.led.launch_withdrawn(self.row, a, "wd_%s" % a, sha("wd"), 0)
        history, pending, _ = self.state()
        self.assertIsNone(pending)
        self.assertEqual(history["attempts"], [])
        self.assertTrue(self.led.launchable(self.row))
        RESULTS["2c_withdraw"] = "launchable again"

    def test_3_reread_success(self):
        a = self.launch()
        self.s1(a, "COMPLETE")
        self.s2(a, "EVIDENCE_INCOMPLETE")
        self.s2(a, "COMPLETE_ACCEPTED", n="ev2")
        history, _, _ = self.state()
        self.assertEqual(len(history["attempts"]), 1)
        last = history["attempts"][0]
        self.assertEqual((last["attempt_id"], last["stage2"]["evidence_rereads_used"], last["stage2"]["evidence_entry"]),
                         (a, 1, "ev2_" + a))
        RESULTS["3_reread"] = "one attempt, rereads 1"

    def test_4_reread_exhausted(self):
        a = self.launch()
        self.s1(a, "FAILED")
        self.s2(a, "EVIDENCE_INCOMPLETE")
        self.s2(a, "EVIDENCE_INCOMPLETE", n="ev2")
        history, _, _ = self.state()
        self.assertEqual(sch.dispositions_of(history, self.led.identity(self.row), retry_limit=1), ["CLOSED"])
        with self.assertRaises(L.LedgerError):
            self.s2(a, "FAILED_ACCEPTED", n="ev3")
        with self.assertRaises(L.LedgerError):
            self.led.stage2_transport(self.row, a, "ev3_" + a, sha("z"))
        self.assertFalse(self.led.launchable(self.row))
        RESULTS["4_exhausted"] = "CLOSED"

    def test_5_reread_transport(self):
        a = self.launch()
        self.s1(a, "COMPLETE")
        self.led.stage2_transport(self.row, a, "evt_" + a, sha("e1"))  # first read transport: rereads not consumed
        history, _, _ = self.state()
        self.assertTrue(history["attempts"][0]["transport_failed"])
        self.s2(a, "EVIDENCE_INCOMPLETE")
        before, _, n0 = self.state()
        self.led.stage2_transport(self.row, a, "evt2_" + a, sha("e2"))
        after, _, n1 = self.state()
        self.assertEqual((canonical(before), n1), (canonical(after), n0 + 1))
        self.assertEqual(json.loads((self.root / PLAN_SHA[:8] / self.rid / ("t%d.json" % n1)).read_bytes())["event"],
                         "stage2_transport")
        self.s2(a, "COMPLETE_ACCEPTED", n="ev3")
        self.assertEqual(self.state()[0]["attempts"][0]["stage2"]["evidence_rereads_used"], 1)
        RESULTS["5_reread_transport"] = "unchanged, then reread used"

    def test_stage1_transport_twice_then_stage1(self):
        a = self.launch()
        self.led.stage1_transport(self.row, a, "rbt1_" + a, sha("1"))
        self.led.stage1_transport(self.row, a, "rbt2_" + a, sha("2"))
        self.s1(a, "COMPLETE")
        history, _, _ = self.state()
        self.assertEqual(len(history["attempts"]), 1)
        self.assertFalse(history["attempts"][0]["transport_failed"])
        with self.assertRaises(L.LedgerError):
            self.led.stage1_transport(self.row, a, "rbt3_" + a, sha("3"))


class Retries(Base):
    def test_6_tier_a(self):
        a1 = self.launch()
        self.s1(a1, "FAILED")
        self.s2(a1, "FAILED_ACCEPTED", kind="oom")
        self.assertTrue(self.led.launchable(self.row))
        a2 = self.launch()
        self.s1(a2, "FAILED")
        self.s2(a2, "FAILED_ACCEPTED", kind="oom")
        history, _, _ = self.state()
        self.assertEqual(len(history["attempts"]), 2)
        self.assertFalse(self.led.launchable(self.row))  # registered single retry spent
        with self.assertRaises(L.LedgerError):
            self.launch()
        RESULTS["6_tier_a"] = "one retry, second refused"

    def _tier_b(self, value):
        a1 = self.launch()
        self.s1(a1, "FAILED")
        self.s2(a1, "FAILED_ACCEPTED", kind="memlike")
        history, _, _ = self.state()
        record = history["attempts"][-1]
        self.assertFalse(self.led.launchable(self.row))
        ruling = {"schema": sch.SCHEMA_RULING, "attempt_id": a1,
                  "failure_record_sha256": record["failure"]["record_sha256"],
                  "memory_like": sch.memory_like_label(record), "ruling": value,
                  "user_reply_verbatim": "ruling text", "replied_at_utc": "2026-11-20T01:00:00Z"}
        return a1, {a1: ruling}

    def test_6_tier_b_registered(self):
        a1, rulings = self._tier_b("REGISTERED_OOM")
        self.assertTrue(self.led.launchable(self.row, rulings))
        a2 = self.launch(rulings)
        self.s1(a2, "COMPLETE", rulings)
        self.assertEqual(len(self.state(rulings)[0]["attempts"]), 2)
        with self.assertRaises(L.LedgerError):  # without the ruling the history is not valid
            self.state()
        RESULTS["6_tier_b"] = "REGISTERED_OOM retry; NOT_OOM closed"

    def test_6_tier_b_not_oom(self):
        _, rulings = self._tier_b("NOT_OOM")
        self.assertFalse(self.led.launchable(self.row, rulings))


class Integrity(Base):
    def folder(self):
        return self.root / PLAN_SHA[:8] / self.rid

    def test_7_edited_history(self):
        a = self.launch()
        path = self.folder() / "h1.json"
        raw = path.read_bytes()
        path.chmod(0o644)
        path.write_bytes(raw.replace(b'"attempts":[]', b'"attempts": []'))
        with self.assertRaises(L.LedgerError):
            self.state()

    def test_7_broken_chain_and_interrupted(self):
        self.launch()
        (self.folder() / "t1.json").unlink()
        with self.assertRaises(L.LedgerError):  # h1 without t1 (interrupted write)
            self.state()

    def test_7_extra_file_and_second_plan(self):
        (self.folder() / "notes.txt").write_bytes(b"x")
        with self.assertRaises(L.LedgerError):
            self.state()
        (self.folder() / "notes.txt").unlink()
        with self.assertRaises(L.LedgerError):
            self.led.register_plan(self.row)

    def test_7_out_of_table_and_other_attempt(self):
        with self.assertRaises(L.LedgerError):  # stage 1 without a pending launch
            self.s1(self.aid(1), "COMPLETE")
        a = self.launch()
        with self.assertRaises(L.LedgerError):
            self.s1(self.aid(7), "COMPLETE")
        self.s1(a, "COMPLETE")
        with self.assertRaises(L.LedgerError):
            self.s2(self.aid(7), "COMPLETE_ACCEPTED")
        with self.assertRaises(L.LedgerError):  # stage-2 claim inconsistent with the schema (gate inputs on FAILED)
            self.led.stage2(self.row, a, "FAILED_ACCEPTED", "ev_" + a, "b" * 64, sha("s"),
                            gate_inputs=t2.gate_flat(self.row["updates"]))
        RESULTS["7_integrity"] = "refused"

    def test_7_swapped_transition(self):
        a = self.launch()
        self.s1(a, "COMPLETE")
        folder = self.folder()
        t1, t2b = (folder / "t1.json").read_bytes(), (folder / "t2.json").read_bytes()
        (folder / "t1.json").write_bytes(t2b)
        (folder / "t2.json").write_bytes(t1)
        with self.assertRaises(L.LedgerError):
            self.state()


if __name__ == "__main__":
    result = unittest.main(exit=False, verbosity=2).result
    print("LEDGER1_RESULTS " + json.dumps(RESULTS, sort_keys=True))
    sys.exit(0 if result.wasSuccessful() else 1)
