# -*- coding: utf-8 -*-
"""Package 2d units (server, CPU). Suite `p2dunit`. PACKAGE2D_TIMELIMIT_DESIGN_V2.md section 5 items 1, 2 (ledger and
preparation evidence part) and 3, on the REAL ORIGINAL attempt and a byte copy of the real calibration ledger ce286e9e
(FIXTURES_P2D, restored per test into a temporary folder).

1  extension record (e_attempt_schema_v1t): accepted only for the ORIGINAL attempt; refused for another plan SHA with the
   same row name, another attempt id or request SHA, another failure SHA, a matching-looking timeout under the new cap,
   an authorization-expiry message of the same kind, NUMERIC, tier-A OOM, another excerpt SHA or decision text, a raw
   row, ucal_out_1002, an E identity, changed stage facts, a second extension in one history;
2  admission: the real ledger v1t refuses k2 for ucal_out_1001 without the record, with a non-original record, and for
   another calibration plan whose row has the same name (the replayed original attempt equals the real one byte for
   byte); prepare_step2_v1t verify_original_evidence refuses a missing entry, changed failure-file bytes, a changed
   summary;
3  lifecycle (classifier v2t) on ledger histories [ORIGINAL extended, k2 ...]: complete, timeout under 36,000 (final;
   no record extends k2), NUMERIC, failed gate, tier-A OOM (retry once, spent, then timeout), tier-B rulings,
   out_1002 [paused, complete], transport and UNKNOWN; the real current ledger with and without the record.
"""
from __future__ import annotations

import copy
import hashlib
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEP2 = HERE.parent
P1 = STEP2.parent / "POST_20261110_FORMAL_CHAIN_V1"
sys.path[:0] = [str(HERE), str(STEP2), str(P1)]
import s2_paths_v1  # noqa: E402,F401  (closure folders; pinned bytes checked)

import attempt_ledger_v1t as L  # noqa: E402
import e_attempt_schema_v1t as sch  # noqa: E402
import e_roster_v1 as er  # noqa: E402
import eng_gates_v2t as gates  # noqa: E402
import p2d_fixture_v1 as fx  # noqa: E402
import prepare_step2_v1t as prep  # noqa: E402
import test_rules_v2 as t2  # noqa: E402
from formal_data_boundary_v3 import canonical  # noqa: E402

RESULTS = {}
O = sch.ORIGINAL
K2 = "s2_k2_ucal_out_1001"
K3 = "s2_k3_ucal_out_1001"


def sha(text):
    return hashlib.sha256(text.encode() if isinstance(text, str) else text).hexdigest()


def ident(record):
    return record["identity"]


class Extension(unittest.TestCase):
    def setUp(self):
        self.real = fx.real_attempt()

    def stage_of_refusal(self, record, ext):
        try:
            checked = sch.validate_attempt(record)
        except sch.AttemptSchemaError:
            return "attempt"
        try:
            sch.validate_ruling(ext, checked)
        except sch.AttemptSchemaError:
            return "extension"
        return "ACCEPTED"

    def test_accept_original_only(self):
        ext = fx.extension()
        self.assertEqual(self.real["attempt_id"], O["attempt_id"])
        self.assertEqual(sch.validate_ruling(ext, sch.validate_attempt(self.real)), sch.EXTENSION_VALUE)
        self.assertEqual(sch.attempt_disposition(self.real, ext), "TIME_LIMIT_EXTENDED")
        history = fx.real_history()
        identity = ident(self.real)
        self.assertTrue(sch.requeue_eligible(history, identity, retry_limit=1, rulings={O["attempt_id"]: ext}))
        self.assertFalse(sch.requeue_eligible(history, identity, retry_limit=1))
        self.assertTrue(gates.requeue_eligible(history, identity, {O["attempt_id"]: ext}))
        self.assertFalse(gates.requeue_eligible(history, identity, None))
        RESULTS["1_accept_original"] = "TIME_LIMIT_EXTENDED; requeue only with the record"

    def test_refusals(self):
        real, table = self.real, {}

        def attempt(**change):
            record = copy.deepcopy(real)
            for key, value in change.items():
                if key == "identity":
                    record["identity"] = dict(record["identity"], **value)
                elif key == "failure":
                    record["failure"] = dict(record["failure"], **value)
                else:
                    record[key] = value
            return record

        later_failure = dict(real["failure"], attempt_id=K2, record_sha256="4" * 64)
        later = attempt(attempt_id=K2, request_sha256="5" * 64,
                        stage1={"status": "FAILED", "readback_entry": "a4_s2u_ce286e9e_b2_r1",
                                "summary_sha256": "6" * 64},
                        stage2={"status": "FAILED_ACCEPTED", "evidence_entry": "a4_s2u_ce286e9e_b2_e1",
                                "summary_sha256": "7" * 64, "evidence_rereads_used": 0}, failure=later_failure)
        numeric = t2.failure_for(O["attempt_id"], "numeric")
        oom = t2.failure_for(O["attempt_id"], "oom")
        cases = {
            "other_plan_sha_same_row": (attempt(identity={"plan_sha256": "d" * 64}), fx.extension()),
            "other_attempt_id_same_failure": (attempt(attempt_id=K2, failure={"attempt_id": K2}),
                                              fx.extension(attempt_id=K2)),
            "other_request_sha": (attempt(request_sha256="7" * 64), fx.extension()),
            "other_failure_sha": (attempt(failure={"record_sha256": "8" * 64}), fx.extension()),
            "other_failure_sha_record_matching": (attempt(failure={"record_sha256": "8" * 64}),
                                                  fx.extension(failure_record_sha256="8" * 64)),
            "timeout_under_new_cap": (later, fx.extension(attempt_id=K2, failure_record_sha256="4" * 64)),
            "timeout_under_new_cap_original_record": (later, fx.extension()),
            "authorization_expiry_same_kind": (attempt(failure={"error": "run authorization expired"}),
                                               fx.extension()),
            "numeric": (attempt(failure=dict(numeric, record_sha256=O["failure_record_sha256"])), fx.extension()),
            "tier_a_oom": (attempt(failure=dict(oom, record_sha256=O["failure_record_sha256"])), fx.extension()),
            "other_excerpt_sha": (copy.deepcopy(real), fx.extension(amendment_excerpt_sha256="9" * 64)),
            "other_decision_text": (copy.deepcopy(real), fx.extension(user_decision_verbatim="确认 v6.2")),
            "decision_time_malformed": (copy.deepcopy(real), fx.extension(decided_at_utc="2026-11-15 07:41")),
            "extra_key": (copy.deepcopy(real), dict(fx.extension(), note="x")),
            "stage2_rereads_1": (attempt(stage2=dict(real["stage2"], evidence_rereads_used=1)), fx.extension()),
            "stage1_other_summary": (attempt(stage1=dict(real["stage1"], summary_sha256="3" * 64)), fx.extension()),
            "raw_row": (attempt(identity={"run_id": "ucal_raw_1001", "head": "raw_waypoint"},
                                attempt_id="s2_k1_ucal_raw_1001", failure={"attempt_id": "s2_k1_ucal_raw_1001"}),
                        fx.extension(attempt_id="s2_k1_ucal_raw_1001")),
            "raw_row_original_record": (attempt(identity={"run_id": "ucal_raw_1001", "head": "raw_waypoint"},
                                                attempt_id="s2_k1_ucal_raw_1001",
                                                failure={"attempt_id": "s2_k1_ucal_raw_1001"}), fx.extension()),
            "ucal_out_1002": (attempt(identity={"run_id": "ucal_out_1002", "seed": 1002},
                                      attempt_id="s2_k1_ucal_out_1002", failure={"attempt_id": "s2_k1_ucal_out_1002"}),
                              fx.extension(attempt_id="s2_k1_ucal_out_1002")),
            "e_identity": (attempt(identity={"plan_schema": er.PLAN_SCHEMA_E}), fx.extension()),
        }
        for name, (record, ext) in cases.items():
            stage = self.stage_of_refusal(record, ext)
            table[name] = stage
            self.assertNotEqual(stage, "ACCEPTED", name)
            if name != "e_identity":  # an E identity may already fail the attempt schema; either refuses
                self.assertEqual(stage, "extension", name)
        # a second extension in one history; an extension naming an attempt outside the history
        identity = ident(real)
        two = sch.make_history(identity, [copy.deepcopy(real), later])
        with self.assertRaises(sch.AttemptSchemaError):
            sch.validate_history(two, identity, retry_limit=1,
                                 rulings={O["attempt_id"]: fx.extension(),
                                          K2: fx.extension(attempt_id=K2, failure_record_sha256="4" * 64)})
        table["second_extension_in_history"] = "refused"
        with self.assertRaises(sch.AttemptSchemaError):
            sch.validate_history(fx.real_history(), identity, retry_limit=1, rulings={K2: fx.extension(attempt_id=K2)})
        table["extension_outside_history"] = "refused"
        # the frozen 2a schema never accepts the record (it is a v1t-only value)
        import e_attempt_schema_v1 as sch1
        with self.assertRaises(sch1.AttemptSchemaError):
            sch1.attempt_disposition(real, fx.extension())
        table["frozen_schema_v1"] = "refused"
        RESULTS["1_refusals"] = table


class LedgerBase(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.paths = fx.restore(self.tmp / "fx")
        self.rows = fx.plan_rows()
        self.led = L.Ledger(self.paths["ledger"], er.PLAN_SCHEMA_UCAL, fx.PLAN_SHA, er.CALIBRATION_SEGMENT,
                            er.CALIBRATION_ATTENTION, None)
        self.row = self.rows[O["run_id"]]
        self.R = {O["attempt_id"]: fx.extension()}

    def add(self, aid, outcome, rulings=None, row=None, batch="b2"):
        """outcome: pass | gatefail | numeric | oom | memlike | timelimit | transport | unknown | paused | awaiting"""
        row = row or self.row
        rulings = self.R if rulings is None else rulings
        entry = "a4_s2u_ce286e9e_%s" % batch
        self.led.register_launch(row, aid, sha("req" + aid), entry, sha("launch" + aid), rulings)
        r1 = entry + "_r1"
        if outcome == "transport":
            self.led.stage1_transport(row, aid, r1, sha("t" + aid), rulings)
            return
        status1 = {"pass": "COMPLETE", "gatefail": "COMPLETE", "awaiting": "COMPLETE", "unknown": "UNKNOWN",
                   "paused": "NOT_STARTED_PAUSED"}.get(outcome, "FAILED")
        self.led.stage1(row, aid, {"status": status1, "readback_entry": r1, "summary_sha256": "a" * 64}, r1,
                        sha("s1" + aid), rulings)
        if outcome in ("unknown", "paused", "awaiting"):
            return
        e1 = entry + "_e1"
        if outcome == "pass":
            self.led.stage2(row, aid, "COMPLETE_ACCEPTED", e1, "b" * 64, sha("s2" + aid),
                            gate_inputs=t2.gate_flat(38400), rulings=rulings)
        elif outcome == "gatefail":
            self.led.stage2(row, aid, "COMPLETE_ACCEPTED", e1, "b" * 64, sha("s2" + aid),
                            gate_inputs=t2.gate_values(38400, [2.0] * 20, rescaled=2), rulings=rulings)
        else:
            self.led.stage2(row, aid, "FAILED_ACCEPTED", e1, "b" * 64, sha("s2" + aid),
                            failure=t2.failure_for(aid, outcome), rulings=rulings)

    def classify(self, rulings=None, row=None):
        row = row or self.row
        history, pending, _ = self.led.state(row, rulings)
        self.assertIsNone(pending)
        out = gates.classify_calibration_row(fx.PLAN_SHA, row, history, rulings)
        return out, history

    @staticmethod
    def tier_b(aid, value, label):
        return {"schema": sch.SCHEMA_RULING, "attempt_id": aid, "failure_record_sha256": "c" * 64,
                "memory_like": label, "ruling": value, "user_reply_verbatim": "test reply",
                "replied_at_utc": "2026-11-16T01:00:00Z"}


class Admission(LedgerBase):
    def test_ledger_refusals(self):
        table = {}
        with self.assertRaises(L.LedgerError):
            self.led.register_launch(self.row, K2, sha("req"), "a4_s2u_ce286e9e_b2", sha("l"), None)
        table["k2_without_record"] = "refused"
        for name, ext in (("decision_text_altered", fx.extension(user_decision_verbatim="确认")),
                          ("other_failure_sha", fx.extension(failure_record_sha256="8" * 64)),
                          ("names_other_attempt", None)):
            rulings = {O["attempt_id"]: ext} if ext is not None else {K2: fx.extension(attempt_id=K2)}
            with self.assertRaises((L.LedgerError, sch.AttemptSchemaError), msg=name):
                self.led.register_launch(self.row, K2, sha("req"), "a4_s2u_ce286e9e_b2", sha("l"), rulings)
            table[name] = "refused"
        out, history = self.classify(self.R)
        self.assertEqual(len(history["attempts"]), 1)  # nothing was written by the refusals
        # another calibration plan whose row has the same name: the replayed original attempt (other plan SHA)
        for plan_sha, label in ((fx.PLAN_SHA, "same_plan_replay"), ("c" * 64, "other_plan_same_row")):
            led = L.Ledger(self.tmp / ("replay_" + label), er.PLAN_SCHEMA_UCAL, plan_sha, er.CALIBRATION_SEGMENT,
                           er.CALIBRATION_ATTENTION, None)
            real = fx.real_attempt()
            led.register_plan(self.row)
            led.register_launch(self.row, O["attempt_id"], O["request_sha256"], "a4_s2u_ce286e9e_b1", "d" * 64)
            led.stage1(self.row, O["attempt_id"], dict(O["stage1"]), O["stage1"]["readback_entry"], "e" * 64)
            led.stage2(self.row, O["attempt_id"], "FAILED_ACCEPTED", O["stage2"]["evidence_entry"],
                       O["stage2"]["summary_sha256"], "f" * 64, failure=copy.deepcopy(real["failure"]))
            replayed = led.state(self.row)[0]["attempts"][0]
            if plan_sha == fx.PLAN_SHA:
                self.assertEqual(canonical(replayed), canonical(real))
                led.register_launch(self.row, K2, sha("req2"), "a4_s2u_ce286e9e_b2", sha("l2"), self.R)
                table[label] = "byte-equal to the real attempt; k2 admitted with the record"
            else:
                with self.assertRaises((L.LedgerError, sch.AttemptSchemaError)):
                    led.register_launch(self.row, K2, sha("req2"), "a4_s2u_ce286e9e_b2", sha("l2"), self.R)
                table[label] = "refused"
        RESULTS["2_ledger_admission"] = table

    def test_original_evidence(self):
        table = {}
        prep.verify_original_evidence(str(self.paths["entries"]), sch)
        table["real_entries"] = "verified"
        for name, change in (("failure_bytes_differ", lambda: self.paths["failure"].write_bytes(
                                 self.paths["failure"].read_bytes() + b" ")),
                             ("evidence_summary_differs", lambda: (self.paths["entries"] / "a4_s2u_ce286e9e_b1_e1"
                                                                   / "EVIDENCE_SUMMARY.json").write_bytes(b"{}")),
                             ("e1_entry_missing", lambda: shutil.rmtree(self.paths["entries"]
                                                                        / "a4_s2u_ce286e9e_b1_e1")),
                             ("r1_entry_missing", lambda: shutil.rmtree(self.paths["entries"]
                                                                        / "a4_s2u_ce286e9e_b1_r1")),
                             ("no_entries_root", None)):
            paths = fx.restore(self.tmp / ("ev_" + name))
            self.paths = paths
            if change is None:
                with self.assertRaises(prep.PrepareError):
                    prep.verify_original_evidence(None, sch)
            else:
                change()
                with self.assertRaises(prep.PrepareError, msg=name):
                    prep.verify_original_evidence(str(paths["entries"]), sch)
            table[name] = "refused"
        # a failure record whose fields contradict the constants cannot keep its SHA: shown by the pinned check
        rec = json.loads(self.paths["failure"].read_bytes()) if self.paths["failure"].exists() else None
        table["phase_in_file"] = None if rec is None else rec.get("phase")
        RESULTS["2_original_evidence"] = table


class Lifecycle(LedgerBase):
    def test_classes(self):
        table = {}
        # the real current ledger, with and without the record
        out, _ = self.classify(None)
        self.assertEqual((out["class"], out["cause"]), ("STOP_REPORT", "TIME_LIMIT"))
        out, _ = self.classify(self.R)
        self.assertEqual((out["class"], out["cause"], out["retries_used"]),
                         ("REQUEUE_UNDER_APPROVAL", "TIME_LIMIT_EXTENSION", 0))
        table["real_without_record"] = "STOP_REPORT TIME_LIMIT"
        table["real_with_record"] = "REQUEUE_UNDER_APPROVAL TIME_LIMIT_EXTENSION"
        RESULTS["3_real"] = table

    def run_case(self, outcomes, rulings_k=None):
        rulings = dict(self.R, **(rulings_k or {}))
        aids = [K2, K3, "s2_k4_ucal_out_1001"]
        for aid, outcome in zip(aids, outcomes):
            self.add(aid, outcome, rulings=self.R)
        out, history = self.classify(rulings)
        return out, history

    def test_k2_outcomes(self):
        table = {}
        cases = {"complete": (["pass"], ("CAL_PASS", None, 0)),
                 "timeout_under_36000": (["timelimit"], ("STOP_REPORT", "TIME_LIMIT", 0)),
                 "numeric": (["numeric"], ("CAL_STOP_STABILITY", "NUMERIC", 0)),
                 "gate_failure": (["gatefail"], ("CAL_STOP_STABILITY", "GATES", 0)),
                 "tier_a_oom": (["oom"], ("INFRA_RETRY_ONCE", "gpu_out_of_memory", 0)),
                 "oom_oom": (["oom", "oom"], ("STOP_REPORT", "INFRA_RETRY_SPENT", 1)),
                 "oom_timeout": (["oom", "timelimit"], ("STOP_REPORT", "TIME_LIMIT", 1)),
                 "transport": (["transport"], ("STOP_REPORT", "TRANSPORT", 0)),
                 "unknown": (["unknown"], ("STOP_REPORT", "UNKNOWN", 0)),
                 "awaiting": (["awaiting"], ("CAL_AWAITING_EVIDENCE_READBACK", None, 0))}
        for name, (outcomes, want) in cases.items():
            with self.subTest(name):
                self.setUp()
                out, history = self.run_case(outcomes)
                self.assertEqual((out["class"], out["cause"], out["retries_used"]), want, name)
                self.assertEqual(out["last_attempt_id"], history["attempts"][-1]["attempt_id"])
                table[name] = "%s %s retries=%d" % want
        # timeout under the new cap is final: no record can extend k2, and the row is not launchable again
        self.setUp()
        self.add(K2, "timelimit")
        self.assertFalse(self.led.launchable(self.row, self.R))
        failure = self.led.state(self.row, self.R)[0]["attempts"][-1]["failure"]
        for ext in (fx.extension(attempt_id=K2, failure_record_sha256=failure["record_sha256"]),):
            with self.assertRaises((L.LedgerError, sch.AttemptSchemaError)):
                self.led.register_launch(self.row, K3, sha("req3"), "a4_s2u_ce286e9e_b3", sha("l3"),
                                         dict(self.R, **{K2: ext}))
        table["k2_timeout_final"] = "not launchable; a k2 extension is refused"
        RESULTS["3_k2_outcomes"] = table

    def test_tier_b_on_k2(self):
        table = {}
        for value, want in (("REGISTERED_OOM", ("INFRA_RETRY_ONCE", "MEMORY_LIKE_RULED_OOM")),
                            ("NOT_OOM", ("STOP_REPORT", "MEMORY_LIKE_RULED_NOT_OOM")),
                            (None, ("STOP_REPORT_USER_RULING", "MEMORY_LIKE"))):
            self.setUp()
            self.add(K2, "memlike")
            last = self.led.state(self.row, self.R)[0]["attempts"][-1]
            label = sch.memory_like_label(last)
            extra = {} if value is None else {K2: self.tier_b(K2, value, label)}
            out, _ = self.classify(dict(self.R, **extra))
            self.assertEqual((out["class"], out["cause"]), want, value)
            table[str(value)] = "%s %s" % want
        RESULTS["3_tier_b_k2"] = table

    def test_out_1002_paused_then_complete(self):
        row = self.rows["ucal_out_1002"]
        out, history = self.classify(None, row)
        self.assertEqual((out["class"], out["cause"]), ("REQUEUE_UNDER_APPROVAL", "PAUSED"))
        self.add("s2_k2_ucal_out_1002", "pass", rulings={}, row=row)
        out, history = self.classify(None, row)
        self.assertEqual(out["class"], "CAL_PASS")
        with self.assertRaises(gates.CalibrationEvidenceError):  # the record never applies to out_1002
            gates.classify_calibration_row(fx.PLAN_SHA, row, history,
                                           {"s2_k1_ucal_out_1002": fx.extension(attempt_id="s2_k1_ucal_out_1002")})
        RESULTS["3_out_1002"] = "REQUEUE PAUSED -> CAL_PASS; record refused"


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"status": "PASS" if program.result.wasSuccessful() else "FAIL",
                      "tests_run": program.result.testsRun, "results": RESULTS}, indent=1, default=str,
                     ensure_ascii=False))
    sys.exit(0 if program.result.wasSuccessful() else 1)
