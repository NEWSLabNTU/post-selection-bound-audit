# -*- coding: utf-8 -*-
"""Package 2f ledger v2f (server, CPU). Suite `p2fled`. PACKAGE2F_LAUNCH_FIX_DESIGN_V3.md section 4 test T3.

On a real make_e_plan_v1 plan (p2e World, U = 38,400 TEST sources) in a temporary ledger:
- withdrawal on the remote proof (a) and on a pinned recovery record (b): pending cleared, history bytes unchanged,
  the transition is the existing event launch_withdrawn with the proof's record SHA; the FROZEN attempt_ledger_v2
  reads the row (state, launchable, current_history_bytes); prepare v2c (through bindings v2f) generates the next
  batch of that row with attempt id s2_k1 again and common v26f check_ledger_admission admits it;
- refusals: no pending launch; another attempt; another launch entry with the same attempt id (Codex round-3 NB2);
  a malformed proof; a record whose SHA differs; a record naming another plan or not naming the row; a registered
  Q lock (Q1 frozen);
- the frozen writer launch_withdrawn with one SSH call is still refused (v2f and frozen v2).
"""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
STEP2 = HERE.parent
P1 = STEP2.parent / "POST_20261110_FORMAL_CHAIN_V1"
B3 = STEP2.parent
sys.path[:0] = [str(STEP2 / "CHAIN_S2EF"), str(HERE), str(STEP2 / "P2B"), str(STEP2), str(P1)]
import s2_paths_v1  # noqa: E402,F401
for extra in (B3 / "POST_20261106_SHARED_GPU_V1", B3 / "POST_20261106_DETACHED_LAUNCH_V1",
              B3 / "POST_20261108_STABILIZED_DEPLOY_V1"):
    sys.path.append(str(extra))
import a4_action_common_v26f as c  # noqa: E402  (first: the 241 wire wins)
import attempt_ledger_v2 as L  # noqa: E402
import attempt_ledger_v2f as LF  # noqa: E402
import bindings_s2_v2f as bind  # noqa: E402
import e_roster_v2 as er  # noqa: E402
import p2f_fixture_v1 as ff  # noqa: E402
from formal_data_boundary_v3 import BoundaryError, canonical  # noqa: E402

fx = ff.fx
RESULTS = {}
ENTRY = "a4_s2e_x_b1"


class LedgerV2f(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        for patcher in (patch.object(c, "TEMPLATE_LAUNCH", {"path": str(fx.FIX / "TEMPLATE_LAUNCH_qout1001.json"),
                                                            "sha256": c.TEMPLATE_LAUNCH["sha256"]}),
                        patch.object(c, "bundle_files", lambda: {}), patch.object(c, "check_bundle", lambda files: None)):
            patcher.start()
            self.addCleanup(patcher.stop)
        self.w = fx.World(self.tmp, c.WORK)
        self.rows = {r["run_id"]: r for r in self.w.plan["segments"]["Q1"]["rows"]}
        self.ids = self.w.ids("Q1")
        self.led = LF.Ledger(self.w.ledger, er.PLAN_SCHEMA_E, self.w.plan_sha, "Q1", er.ATTENTION["Q"], None)
        self.frozen = L.Ledger(self.w.ledger, er.PLAN_SCHEMA_E, self.w.plan_sha, "Q1", er.ATTENTION["Q"], None)

    def pend(self, rid, entry=ENTRY):
        aid = "s2_k1_" + rid
        self.led.register_launch(self.rows[rid], aid, ff.sha(aid.encode() + entry.encode()), entry, "d" * 64)
        return aid

    def record(self, rid, aid, **over):
        value = {"schema": LF.RECOVERY_SCHEMA, "launch_entry": ENTRY, "launch_plan_sha256": "1" * 64,
                 "e_plan_sha256": self.w.plan_sha, "summary_sha256": "2" * 64, "stdout_sha256": "3" * 64,
                 "remote_error": "step-2 batch control names differ", "remote_v18_sha256": "4" * 64,
                 "readbacks": [], "probe": {}, "rows": {rid: aid}, "tool_sha256": "5" * 64,
                 "user_decision": {}, "created_at_utc": "2026-11-16T00:00:00+00:00"}
        value.update(over)
        path = self.tmp / ("rec_%s.json" % ff.sha(canonical(value))[:8])
        path.write_bytes(canonical(value))
        return ff.pin(path)

    def test_1_withdraw_and_frozen_readers(self):
        out = {}
        a, b = self.ids[0], self.ids[1]
        aid = self.pend(a)
        h_before = L.current_history_bytes(self.frozen, self.rows[a])[1]
        self.led.launch_withdrawn_on_proof(self.rows[a], aid, ENTRY, "c" * 64, dict(ff.NEVER_STARTED))
        _, h_after, pending = L.current_history_bytes(self.frozen, self.rows[a])
        last = self.led.last_transition(self.rows[a])
        self.assertEqual((pending, h_after), (None, h_before))
        self.assertEqual((last["event"], last["attempt_id"], last["action_entry"], last["action_record_sha256"]),
                         ("launch_withdrawn", aid, ENTRY, "c" * 64))
        self.assertTrue(self.frozen.launchable(self.rows[a]))
        bid = self.pend(b)
        rec = self.record(b, bid)
        self.led.launch_withdrawn_on_proof(self.rows[b], bid, ENTRY, rec["sha256"], rec)
        self.assertIsNone(self.frozen.state(self.rows[b])[1])
        self.assertEqual(self.led.last_transition(self.rows[b])["action_record_sha256"], rec["sha256"])
        out["withdrawn"] = {"remote_proof": a, "recovery_record": b}
        folder, launch, _ = ff.make_batch(self, self.w, c, bind, 990, "Q1", [a, b], canonical)
        _, requests, _ = c.task_config(launch)
        self.assertEqual({requests[r]["attempt_id"] for r in (a, b)}, {"s2_k1_" + a, "s2_k1_" + b})
        c.check_ledger_admission(launch, ledger_root=self.w.ledger)
        out["next_batch"] = "generated by prepare v2c with attempt ids s2_k1 again; admitted by common v26f"
        RESULTS["1_withdraw_frozen_readers"] = out

    def test_2_refusals(self):
        out = {}
        a, b, d = self.ids[0], self.ids[1], self.ids[2]
        proof = dict(ff.NEVER_STARTED)
        cases = {}

        def refuse(name, fn, pattern):
            with self.assertRaisesRegex(BoundaryError, pattern, msg=name):  # v2 and v2f each have a LedgerError
                fn()
            cases[name] = pattern

        refuse("no_pending", lambda: self.led.launch_withdrawn_on_proof(self.rows[a], "s2_k1_" + a, ENTRY, "c" * 64,
                                                                        proof), "no pending launch")
        aid = self.pend(a)
        refuse("other_attempt", lambda: self.led.launch_withdrawn_on_proof(self.rows[a], "s2_k2_" + a, ENTRY, "c" * 64,
                                                                           proof), "no pending launch")
        refuse("other_entry_same_attempt", lambda: self.led.launch_withdrawn_on_proof(
            self.rows[a], aid, "a4_s2e_x_b2", "c" * 64, proof), "launch's own entry")
        refuse("malformed_proof", lambda: self.led.launch_withdrawn_on_proof(
            self.rows[a], aid, ENTRY, "c" * 64, dict(proof, phase="OTHER")), "never-started proof differs")
        refuse("not_a_proof", lambda: self.led.launch_withdrawn_on_proof(self.rows[a], aid, ENTRY, "c" * 64,
                                                                         {"x": 1}), "neither")
        rec = self.record(a, aid)
        refuse("record_sha_differs", lambda: self.led.launch_withdrawn_on_proof(
            self.rows[a], aid, ENTRY, "c" * 64, rec), "neither")
        other_plan = self.record(a, aid, e_plan_sha256="9" * 64)
        refuse("record_other_plan", lambda: self.led.launch_withdrawn_on_proof(
            self.rows[a], aid, ENTRY, other_plan["sha256"], other_plan), "another launch or plan")
        other_row = self.record(b, "s2_k1_" + b)
        refuse("record_other_row", lambda: self.led.launch_withdrawn_on_proof(
            self.rows[a], aid, ENTRY, other_row["sha256"], other_row), "this row's attempt")
        refuse("frozen_writer_ssh_call_v2f", lambda: self.led.launch_withdrawn(self.rows[a], aid, ENTRY, "c" * 64, 1),
               "never withdrawn")
        refuse("frozen_writer_ssh_call_v2", lambda: self.frozen.launch_withdrawn(self.rows[a], aid, ENTRY, "c" * 64, 1),
               "never withdrawn")
        did = self.pend(d)
        lock = self.w.ledger / self.w.plan_sha[:8] / "QLOCK" / "lock.json"
        lock.parent.mkdir()
        lock.write_bytes(b"{}\n")  # TEST: the freeze checks the lock file's existence only
        refuse("q_lock_registered", lambda: self.led.launch_withdrawn_on_proof(self.rows[d], did, ENTRY, "c" * 64,
                                                                               proof), "Q lock is registered")
        self.assertIsNotNone(self.frozen.state(self.rows[a])[1])  # nothing was written by a refusal
        out["refusals"] = cases
        RESULTS["2_refusals"] = out


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"status": "PASS" if program.result.wasSuccessful() else "FAIL",
                      "tests_run": program.result.testsRun, "results": RESULTS}, indent=1, default=str))
    sys.exit(0 if program.result.wasSuccessful() else 1)
