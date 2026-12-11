# -*- coding: utf-8 -*-
"""Tier-B OOM rulings (two-tier OOM decision, user 2026-11-13 "Adopt two tiers") through e_attempt_schema_v1 and
eng_gates_v2 (server, CPU only, no torch: calibration rows other than the one under test have no attempt). Suite
`tierb`.

The decision: tier A (torch.OutOfMemoryError with the anchored "CUDA out of memory" message, or MemoryError) is the
registered infrastructure OOM with one automatic retry; tier B (failure_kind_v1.memory_like labels) stops and reports;
a pinned user ruling skillformer_oom_tier_b_ruling_v1 of REGISTERED_OOM makes that attempt use the same single retry;
NOT_OOM (or no ruling) keeps it a stop. Neither tier is instability or a Q-b trigger.

Covered:
- validate_ruling: accepted for a recomputed tier-B failure; refused for a wrong schema or key set, another attempt or
  failure record, a label that differs from the recomputation, a tier-A, NUMERIC or passing attempt, an unknown
  ruling value, a blank verbatim reply and a time without UTC;
- dispositions and histories: no ruling / NOT_OOM -> CLOSED (nothing may follow); REGISTERED_OOM ->
  INFRA_OOM_EVIDENCE (one retry may follow; the count is shared with tier A); a ruling naming an attempt outside the
  history is refused; requeue_eligible follows;
- eng_gates_v2.classify_segment (E): MEMORY_LIKE_USER_RULING, INFRA_RETRY_ONCE, MEMORY_LIKE_RULED_NOT_OOM,
  INFRA_RETRY_SPENT after a tier-A retry, ACCEPTED_PASS after a ruled retry; rulings outside the segment refused;
- eng_gates_v2.classify_calibration (v6.1 item 7): STOP_REPORT_USER_RULING, INFRA_RETRY_ONCE with cause
  MEMORY_LIKE_RULED_OOM, STOP_REPORT MEMORY_LIKE_RULED_NOT_OOM, INFRA_RETRY_SPENT; an invalid ruling is an evidence
  problem of that row (never instability); rulings outside the roster refused.
"""
from __future__ import annotations

import copy
import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s2_paths_v1  # noqa: E402,F401  (closure folders; pinned bytes checked)

import e_attempt_schema_v1 as sch  # noqa: E402
import eng_gates_v2 as g2  # noqa: E402
import failure_kind_v1 as fk  # noqa: E402
import test_rules_v2 as t2  # noqa: E402  (builders; its TestCases are not collected here)

RESULTS = {}
LIMIT = g2.RETRY_LIMIT


def ruling_for(record, value="REGISTERED_OOM", **change):
    failure = record["failure"]
    label = fk.memory_like(failure["failure_evidence"]["exception_types"], failure["error"])
    out = {"schema": sch.SCHEMA_RULING, "attempt_id": record["attempt_id"],
           "failure_record_sha256": failure["record_sha256"], "memory_like": label, "ruling": value,
           "user_reply_verbatim": "Registered OOM, retry once", "replied_at_utc": "2026-11-14T01:00:00Z"}
    out.update(change)
    return out


class Schema(unittest.TestCase):
    def setUp(self):
        self.fx = t2.Fixture()
        row = next(iter(t2.seg_rows(self.fx.plan, "Q1").values()))
        self.ident = t2.e_ident(self.fx.sha, "Q1", row)

    def att(self, n, kind):
        return t2.attempt(self.ident, n, kind)

    def test_validate_ruling(self):
        memlike = sch.validate_attempt(self.att(0, "memlike"))
        self.assertEqual(sch.validate_ruling(ruling_for(memlike), memlike), "REGISTERED_OOM")
        self.assertEqual(sch.validate_ruling(ruling_for(memlike, "NOT_OOM"), memlike), "NOT_OOM")
        self.assertEqual(sch.validate_ruling(ruling_for(memlike, replied_at_utc="2026-11-14T01:00:00.5+00:00"),
                                             memlike), "REGISTERED_OOM")
        good = ruling_for(memlike)
        extra = dict(good, note="x")
        missing = {k: v for k, v in good.items() if k != "user_reply_verbatim"}
        cases = {"schema": (dict(good, schema="skillformer_oom_tier_b_ruling_v0"), memlike),
                 "extra_key": (extra, memlike), "missing_key": (missing, memlike),
                 "other_attempt": (dict(good, attempt_id="a09_x"), memlike),
                 "other_record": (dict(good, failure_record_sha256="0" * 64), memlike),
                 "label_differs": (dict(good, memory_like="cuda_oom_text"), memlike),
                 "value_unknown": (dict(good, ruling="MAYBE"), memlike),
                 "blank_reply": (dict(good, user_reply_verbatim="  "), memlike),
                 "naive_time": (dict(good, replied_at_utc="2026-11-14T01:00:00"), memlike),
                 "offset_time": (dict(good, replied_at_utc="2026-11-14T09:00:00+08:00"), memlike)}
        oom = sch.validate_attempt(self.att(1, "oom"))
        cases["tier_a_attempt"] = (dict(good, attempt_id=oom["attempt_id"], memory_like=fk.memory_like(
            oom["failure"]["failure_evidence"]["exception_types"], oom["failure"]["error"])), oom)
        numeric = sch.validate_attempt(self.att(2, "numeric"))
        cases["numeric_attempt"] = (dict(good, attempt_id=numeric["attempt_id"]), numeric)
        passed = sch.validate_attempt(self.att(3, "pass"))
        cases["passing_attempt"] = (dict(good, attempt_id=passed["attempt_id"]), passed)
        io = sch.validate_attempt(self.att(4, "io"))
        cases["io_error_not_memory_like"] = (dict(good, attempt_id=io["attempt_id"]), io)
        table = {}
        for name, (ruling, record) in cases.items():
            with self.assertRaises((ValueError, KeyError, TypeError), msg=name) as caught:
                sch.validate_ruling(ruling, record)
            table[name] = str(caught.exception)[:80]
        RESULTS["validate_ruling_refusals"] = table

    def test_dispositions_histories_requeue(self):
        memlike = self.att(0, "memlike")
        reg = {memlike["attempt_id"]: ruling_for(sch.validate_attempt(memlike))}
        notoom = {memlike["attempt_id"]: ruling_for(sch.validate_attempt(memlike), "NOT_OOM")}
        table = {"none": sch.attempt_disposition(memlike),
                 "registered": sch.attempt_disposition(memlike, reg[memlike["attempt_id"]]),
                 "not_oom": sch.attempt_disposition(memlike, notoom[memlike["attempt_id"]])}
        self.assertEqual(table, {"none": "CLOSED", "registered": "INFRA_OOM_EVIDENCE", "not_oom": "CLOSED"})
        then_pass = t2.history(self.ident, [memlike, self.att(1, "pass")])
        sch.validate_history(then_pass, self.ident, retry_limit=LIMIT, rulings=reg)
        for name, rulings in (("unruled", None), ("not_oom", notoom)):
            with self.assertRaises(ValueError, msg=name):
                sch.validate_history(then_pass, self.ident, retry_limit=LIMIT, rulings=rulings)
        with self.assertRaises(ValueError):
            sch.validate_history(t2.history(self.ident, [memlike]), self.ident, retry_limit=LIMIT,
                                 rulings={"a09_elsewhere": reg[memlike["attempt_id"]]})
        two = t2.history(self.ident, [self.att(0, "oom"), self.att(1, "memlike")])
        ruled_second = {two["attempts"][1]["attempt_id"]: ruling_for(sch.validate_attempt(two["attempts"][1]))}
        reg_then_oom = t2.history(self.ident, [memlike, self.att(1, "oom")])
        eligible = {
            "memlike_registered": sch.requeue_eligible(t2.history(self.ident, [memlike]), self.ident,
                                                       retry_limit=LIMIT, rulings=reg),
            "memlike_unruled": sch.requeue_eligible(t2.history(self.ident, [memlike]), self.ident, retry_limit=LIMIT),
            "memlike_not_oom": sch.requeue_eligible(t2.history(self.ident, [memlike]), self.ident, retry_limit=LIMIT,
                                                    rulings=notoom),
            "oom_then_registered": sch.requeue_eligible(two, self.ident, retry_limit=LIMIT, rulings=ruled_second),
            "registered_then_oom": sch.requeue_eligible(reg_then_oom, self.ident, retry_limit=LIMIT, rulings=reg)}
        self.assertEqual(eligible, {"memlike_registered": True, "memlike_unruled": False, "memlike_not_oom": False,
                                    "oom_then_registered": False, "registered_then_oom": False})
        with self.assertRaises(ValueError):  # a third attempt after two counted OOMs exceeds the registered count
            sch.validate_history(t2.history(self.ident, [memlike, self.att(1, "oom"), self.att(2, "pass")]),
                                 self.ident, retry_limit=LIMIT, rulings=reg)
        RESULTS["dispositions_and_requeue"] = {"dispositions": table, "requeue": eligible}


class Gates(unittest.TestCase):
    def test_e_segment(self):
        fx = t2.Fixture()
        rows = t2.seg_rows(fx.plan, "Q1")
        rid = sorted(rows)[0]
        ident = t2.e_ident(fx.sha, "Q1", rows[rid])
        memlike = t2.attempt(ident, 0, "memlike")
        ruling = ruling_for(sch.validate_attempt(memlike))
        oom = t2.attempt(ident, 0, "oom")
        memlike1 = t2.attempt(ident, 1, "memlike")
        ruling1 = ruling_for(sch.validate_attempt(memlike1))

        def run(records, rulings=None):
            histories = fx.histories("Q1")
            histories[rid] = t2.history(ident, records)
            result = g2.classify_segment(fx.raw, fx.sha, fx.approval, "Q1", histories,
                                         None if rulings is None else {rid: rulings})
            out = result["runs"][rid]
            return out["class"], out["stop_reason"], out["closeout"], out["retries_used"], out["memory_like"]

        label = ruling["memory_like"]
        table = {
            "unruled": run([memlike]),
            "registered": run([memlike], {memlike["attempt_id"]: ruling}),
            "not_oom": run([memlike], {memlike["attempt_id"]: dict(ruling, ruling="NOT_OOM")}),
            "tier_a_then_registered": run([oom, memlike1], {memlike1["attempt_id"]: ruling1}),
            "registered_then_pass": run([memlike, t2.attempt(ident, 1, "pass")], {memlike["attempt_id"]: ruling}),
        }
        self.assertEqual(table, {
            "unruled": ("OTHER_STOP_REPORT", "MEMORY_LIKE_USER_RULING", "STOP", 0, label),
            "registered": ("INFRA_RETRY_ONCE", None, "PENDING", 0, label),
            "not_oom": ("OTHER_STOP_REPORT", "MEMORY_LIKE_RULED_NOT_OOM", "STOP", 0, label),
            "tier_a_then_registered": ("OTHER_STOP_REPORT", "INFRA_RETRY_SPENT", "STOP", 1, label),
            "registered_then_pass": ("ACCEPTED_PASS", None, "PASS", 1, None)})
        histories = fx.histories("Q1")
        histories[rid] = t2.history(ident, [memlike])
        refusals = {}
        for name, rulings in (("outside_segment", {"q2a_00": {}}),
                              ("tier_a_ruled", {rid: {oom["attempt_id"]: dict(ruling, attempt_id=oom["attempt_id"])}}),
                              ("not_a_dict", [ruling])):
            if name == "tier_a_ruled":
                histories[rid] = t2.history(ident, [oom])
            with self.assertRaises(ValueError, msg=name) as caught:
                g2.classify_segment(fx.raw, fx.sha, fx.approval, "Q1", histories, rulings)
            refusals[name] = str(caught.exception)[:80]
        RESULTS["e_segment"] = {"classes": table, "refusals": refusals}

    def test_calibration(self):
        rows = t2.cal_rows()
        first = rows[0]
        ident = t2.cal_ident(first)
        memlike = t2.attempt(ident, 0, "memlike")
        ruling = ruling_for(sch.validate_attempt(memlike))

        def run(records, rulings=None):
            histories = {row["run_id"]: t2.history(t2.cal_ident(row), []) for row in rows}
            histories[first["run_id"]] = t2.history(ident, records)
            result = g2.classify_calibration(t2.UCAL_SHA, rows, histories,
                                             None if rulings is None else {first["run_id"]: rulings})
            out = result["runs"][first["run_id"]]
            self.assertFalse(result["stability_stop"])
            return out["class"], out["cause"], out["instability"]

        oom = t2.attempt(ident, 0, "oom")
        memlike1 = t2.attempt(ident, 1, "memlike")
        table = {
            "unruled": run([memlike]),
            "registered": run([memlike], {memlike["attempt_id"]: ruling}),
            "not_oom": run([memlike], {memlike["attempt_id"]: dict(ruling, ruling="NOT_OOM")}),
            "tier_a_then_registered": run([oom, memlike1],
                                          {memlike1["attempt_id"]: ruling_for(sch.validate_attempt(memlike1))}),
            "invalid_ruling": run([memlike], {memlike["attempt_id"]: dict(ruling, memory_like="other_label")}),
        }
        self.assertEqual(table, {
            "unruled": ("STOP_REPORT_USER_RULING", "MEMORY_LIKE", False),
            "registered": ("INFRA_RETRY_ONCE", "MEMORY_LIKE_RULED_OOM", False),
            "not_oom": ("STOP_REPORT", "MEMORY_LIKE_RULED_NOT_OOM", False),
            "tier_a_then_registered": ("STOP_REPORT", "INFRA_RETRY_SPENT", False),
            "invalid_ruling": ("STOP_REPORT", "EVIDENCE_PROBLEM", False)})
        histories = {row["run_id"]: t2.history(t2.cal_ident(row), []) for row in rows}
        with self.assertRaises(ValueError):
            g2.classify_calibration(t2.UCAL_SHA, rows, histories, {"ucal_elsewhere": {}})
        RESULTS["calibration"] = table


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"status": "PASS" if program.result.wasSuccessful() else "FAIL",
                      "tests_run": program.result.testsRun, "results": RESULTS}, indent=1, default=str))
    sys.exit(0 if program.result.wasSuccessful() else 1)
