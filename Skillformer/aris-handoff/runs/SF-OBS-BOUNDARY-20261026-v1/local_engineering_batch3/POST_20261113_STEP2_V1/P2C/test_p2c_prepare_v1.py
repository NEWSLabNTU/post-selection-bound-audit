# -*- coding: utf-8 -*-
"""prepare_enf_v1 through the REAL attempt_ledger_v2, eng_gates_v3 classifier, step2 entries and stage v21 (package 2c;
PACKAGE2C_ENF_DESIGN_V3.md section 7 tests 6 and 7; suite `p2cprep`, server, CPU).

Test-only inputs (labelled): the synthetic U sources of test_p2b_prepare_v1, synthetic E requests built from the
reviewed 241 template request, synthetic checkpoint / prefix bytes and the entries written by p2c_fixture_v1.World
(every ledger SHA names real entry bytes). No patch.
1  All final rows on the Q-b path (PASS, gate failure, numeric failure with prefix, OTHER stop without prefix,
   EVIDENCE_INCOMPLETE after its reread, LOW_END_NOT_LEARNING, LOW_END_UNEVALUABLE): categories and reasons; the
   unevaluable error is EVIDENCE_INCOMPLETE_AFTER_REREAD with the class kept; deterministic; the frozen path
   regenerates the same bytes; the REAL stage v21 check_batch accepts the spec (enf_gate on the 241 controls) and
   refuses two runs or max_parallel 2.
2  Record classes (NOT_STARTED, INFRA_RETRY_ONCE, MEMORY_LIKE_USER_RULING, NOT_STARTED after an OOM,
   LOW_END_AWAITING_REFERENCE with its reference INFRA_RETRY_ONCE): refused without records, with only the reference's
   or only the low-end row's record, with a record bound to an older history, and with a record for a final row;
   eligible with all records: categories, the selected attempt and every outstanding obligation (carry-forward 3);
   ledger and classes unchanged afterwards.
3  Refuse classes: TRANSPORT_REREAD, AWAITING_EVIDENCE_READBACK, UNKNOWN_CONFIRM_FIRST, EVIDENCE_INCOMPLETE before its
   reread, a pending launch: refused with or without records.
9  Coverage: every class of eng_gates_v3.CLASSES occurred in cases 1-3.
"""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import p2c_fixture_v1 as fx  # noqa: E402

import e_roster_v2 as er  # noqa: E402
import eng_gates_v3 as gates  # noqa: E402
import prepare_enf_v1 as pe  # noqa: E402
from formal_data_boundary_v3 import canonical  # noqa: E402

RESULTS = {}
SEEN = set()


class Base(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.w = fx.World(tmp.name)
        self.lock = self.w.register_qb()
        self.assertEqual(self.lock["stage2_segments"], ["Q2b", "Edet_Qb"])
        self.pairs = er.low_end_pairs(self.w.index, "Q2b")

    def classes(self):
        out = {rid: row["class"] for rid, (row, _, _) in self.w.classes().items()}
        SEEN.update(out.values())
        return out

    def build(self, decisions=(), k=1, frozen=None):
        return pe.build(self.w.config(k=k, decisions=decisions), frozen)

    def refused(self, pattern, decisions=()):
        with self.assertRaisesRegex(pe.PrepareError, pattern):
            self.build(decisions)

    def request(self, files):
        return json.loads(files["task/request_enf.json"])

    def ledger_snapshot(self):
        return {rid: canonical(history) for rid, (_, history, _) in self.w.classes().items()}


class FinalRows(Base):
    def test_1_final_rows(self):
        q1c = sorted(self.w.rows("Q1c"))
        q2b = sorted(self.w.rows("Q2b"))
        lows = sorted(self.pairs)
        low_nl, low_un = lows[0], lows[1]
        others = [r for r in q2b if r not in self.pairs and r not in self.pairs.values()]
        overrides = {q1c[0]: "numeric", q1c[1]: "gatefail", others[0]: "io", others[1]: "incomplete1",
                     self.pairs[low_un]: "numeric"}
        options = {low_nl: {"median": 5.0}, others[0]: {"prefix": False}}
        self.w.settle_default(("Q1c", "Q2b", "Edet_Qb"), overrides, options)
        classes = self.classes()
        self.assertEqual((classes[q1c[0]], classes[q1c[1]], classes[others[0]], classes[others[1]], classes[low_nl],
                          classes[low_un]),
                         ("ACCEPTED_STABILITY_FAILURE", "ACCEPTED_STABILITY_FAILURE", "OTHER_STOP_REPORT",
                          "EVIDENCE_INCOMPLETE", "LOW_END_NOT_LEARNING", "LOW_END_UNEVALUABLE"))
        files = self.build()
        request = self.request(files)
        targets = {t["run_id"]: t for t in request["targets"]}
        uneval = {u["run_id"]: u for u in request["unevaluable"]}
        q1 = self.w.rows("Q1")
        path = set(q1) | set(self.w.rows("Q1c")) | set(q2b) | set(self.w.rows("Edet_Qb"))
        self.assertEqual(set(targets) | set(uneval), path)
        self.assertEqual(targets[q1c[0]]["category"], "CALIBRATION_PREFIX_ONLY")
        self.assertTrue(targets[q1c[0]]["checkpoint"]["path"].endswith("/training/prefix/prefix_best_checkpoint_u%d.pt"
                                                                        % (q1[sorted(q1)[0]]["updates"] // 2)))
        self.assertEqual(targets[q1c[1]]["category"], "PRODUCT")
        self.assertEqual((uneval[others[0]]["status"], uneval[others[0]]["e_class"]),
                         ("UNEVALUABLE_NO_CHECKPOINT", "OTHER_STOP_REPORT"))
        self.assertEqual((uneval[others[1]]["status"], uneval[others[1]]["reason"], uneval[others[1]]["e_class"]),
                         ("UNEVALUABLE_ERROR", "EVIDENCE_INCOMPLETE_AFTER_REREAD", "EVIDENCE_INCOMPLETE"))
        self.assertEqual((targets[low_nl]["category"], targets[low_nl]["e_class"]), ("PRODUCT", "LOW_END_NOT_LEARNING"))
        self.assertEqual((targets[low_un]["category"], targets[low_un]["e_class"]), ("PRODUCT", "LOW_END_UNEVALUABLE"))
        self.assertTrue(all(t["outstanding"] == [] for t in request["targets"]))
        self.assertEqual(request["outstanding_decisions"], [])
        self.assertEqual(files, self.build(), "prepare is not deterministic")
        frozen = {"targets": files["task/targets.json"], "lock": files["task/q_lock.json"]}
        self.assertEqual(files, self.build(frozen=frozen), "the frozen path regenerates other bytes")
        self.assertEqual(request["attempt_id"], "s2n_k1_enf")
        self.assertEqual(self.request(self.build(k=2))["attempt_id"], "s2n_k2_enf")
        entry = json.loads(files["PREPARE_MANIFEST.json"])["entry"]
        bundle = self.w.assemble(files, entry)
        info = fx.real_check(bundle, self.w.work / entry)
        self.assertEqual((info["purpose"], info["segment"], info["runs"]), ("enf_readonly_eval", "ENF", ["enf"]))
        spec = json.loads(files["task/task_spec.json"])
        two = dict(spec, runs=spec["runs"] * 2)
        with self.assertRaisesRegex(AssertionError, "exactly one run|one run 'enf'"):
            fx.real_check(bundle, self.w.work / entry, two)
        with self.assertRaisesRegex(AssertionError, "max_parallel 1"):
            fx.real_check(bundle, self.w.work / entry, dict(spec, max_parallel=2))
        RESULTS["final"] = {"targets": len(targets), "unevaluable": len(uneval), "stage_v21": info}


class RecordRows(Base):
    def test_2_record_rows(self):
        q2b = sorted(self.w.rows("Q2b"))
        lows = sorted(self.pairs)
        low = lows[0]
        ref = self.pairs[low]
        others = [r for r in q2b if r not in self.pairs and r not in self.pairs.values()]
        empty, oom, memlike, oom_never = others[0], others[1], others[2], others[3]
        overrides = {oom: "oom", memlike: "memlike", oom_never: ["oom", "never"], ref: "oom"}
        kinds = {}
        for segment in ("Q1c", "Q2b", "Edet_Qb"):
            for rid in sorted(self.w.rows(segment)):
                if rid != empty:
                    kinds[rid] = overrides.get(rid, "pass")
        self.w.settle(kinds)
        classes = self.classes()
        self.assertEqual((classes[empty], classes[oom], classes[memlike], classes[oom_never], classes[low], classes[ref]),
                         ("NOT_STARTED", "INFRA_RETRY_ONCE", "OTHER_STOP_REPORT", "NOT_STARTED",
                          "LOW_END_AWAITING_REFERENCE", "INFRA_RETRY_ONCE"))
        before = self.ledger_snapshot()
        record_rows = sorted({empty, oom, memlike, oom_never, low, ref})
        self.refused("EVALUATE_AS_IS record")
        all_records = self.w.records()
        self.assertEqual(len(all_records), len(record_rows))
        by_row = {json.loads(Path(p["path"]).read_bytes())["run_id"]: p for p in all_records}
        others_pins = [by_row[r] for r in record_rows if r not in (low, ref)]
        self.refused(low + r".*EVALUATE_AS_IS", others_pins + [by_row[ref]])
        self.refused(ref + r".*EVALUATE_AS_IS", others_pins + [by_row[low]])
        stale = self.w.records([oom], history_override={oom: "0" * 64})
        self.refused("names another history", [p for p in all_records if p is not by_row[oom]] + stale)
        final_row = sorted(self.w.rows("Q1c"))[0]
        extra = self.w.records([final_row])
        self.refused("needs none", all_records + extra)
        files = self.build(all_records)
        request = self.request(files)
        targets = {t["run_id"]: t for t in request["targets"]}
        uneval = {u["run_id"]: u for u in request["unevaluable"]}
        self.assertEqual((uneval[empty]["status"], uneval[empty]["outstanding"], uneval[empty]["e_attempt_id"]),
                         ("UNEVALUABLE_NOT_STARTED", [gates.CLOSABLE["NOT_STARTED"]], None))
        self.assertEqual((targets[oom]["category"], targets[oom]["outstanding"]),
                         ("CALIBRATION_PREFIX_ONLY", [gates.CLOSABLE["INFRA_RETRY_ONCE"]]))
        self.assertEqual((targets[memlike]["category"], targets[memlike]["outstanding"]),
                         ("CALIBRATION_PREFIX_ONLY", [pe.TIER_B_OUTSTANDING]))
        self.assertEqual((targets[oom_never]["category"], targets[oom_never]["e_attempt_id"],
                          targets[oom_never]["outstanding"]),
                         ("CALIBRATION_PREFIX_ONLY", "s2_k1_" + oom_never, [gates.CLOSABLE["NOT_STARTED"]]))
        self.assertEqual((targets[low]["category"], targets[low]["e_class"], targets[low]["outstanding"]),
                         ("PRODUCT", "LOW_END_AWAITING_REFERENCE", [gates.AWAIT_REFERENCE]))
        self.assertEqual((targets[ref]["category"], targets[ref]["e_class"]),
                         ("CALIBRATION_PREFIX_ONLY", "INFRA_RETRY_ONCE"))
        self.assertEqual(sorted(json.loads(Path(p["path"]).read_bytes())["run_id"] for p in all_records),
                         sorted(r for r in record_rows))
        self.assertEqual(len(request["outstanding_decisions"]), len(record_rows))
        self.assertEqual(self.ledger_snapshot(), before, "a record changed the ledger")
        self.assertEqual(self.classes(), classes, "a record changed a class")
        RESULTS["records"] = {"rows": len(record_rows), "partial_refused": True, "stale_refused": True}


class RefuseRows(Base):
    def case(self, kind):
        q1c = sorted(self.w.rows("Q1c"))
        target = q1c[2]
        overrides = {target: kind}
        self.w.settle_default(("Q1c", "Q2b", "Edet_Qb"), overrides)
        klass = self.classes()[target]
        records = self.w.records()
        self.refused(r"pending launch" if kind == "pending" else target + r" is " + klass, records)
        return klass

    def test_3a_transport(self):
        self.assertEqual(self.case("transport"), "TRANSPORT_REREAD")

    def test_3b_awaiting(self):
        self.assertEqual(self.case("awaiting"), "AWAITING_EVIDENCE_READBACK")

    def test_3c_unknown(self):
        self.assertEqual(self.case("unknown"), "UNKNOWN_CONFIRM_FIRST")

    def test_3d_incomplete_before_reread(self):
        self.assertEqual(self.case("incomplete0"), "EVIDENCE_INCOMPLETE")

    def test_3e_pending_launch(self):
        self.case("pending")


class ZCoverage(unittest.TestCase):
    def test_9_class_coverage(self):
        if len(RESULTS) < 2:
            self.skipTest("run with the whole suite")
        self.assertEqual(SEEN, set(gates.CLASSES), "classes not covered: %s" % sorted(set(gates.CLASSES) - SEEN))
        RESULTS["coverage"] = sorted(SEEN)


if __name__ == "__main__":
    result = unittest.main(exit=False, verbosity=2).result
    print("RESULTS " + json.dumps(RESULTS, sort_keys=True, default=str))
    sys.exit(0 if result.wasSuccessful() else 1)
