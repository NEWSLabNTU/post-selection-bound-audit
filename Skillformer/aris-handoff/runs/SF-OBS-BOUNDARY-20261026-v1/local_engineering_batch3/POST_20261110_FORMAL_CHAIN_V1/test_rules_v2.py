# -*- coding: utf-8 -*-
"""Server tests for eng_gates_v2 (suite `rules2`; package 1 round 2, 2026-11-13). Pure Python on the E path; the
calibration tests import formal_s6_diag_record_v1 (torch) through eng_gates_v2's pinned lazy import. CPU only.

Covers: conflict C1 (classify_segment is the only path to ACCEPTED_PASS; the v1 single-row classify is gone), finding 3
(derived low-end requirement and reference, exact Fraction comparison over the design's value set, null ratios, the
low-end x reference class matrix, refusal of caller-supplied gates/low_end/horizon/zeroed_count), finding 7 (re-verified
failure projections, history-derived registered retry count, the registered retry text; the v1 test that gave
INFRA_RETRY_ONCE for an OOM with no history is INVERTED: a missing or None history is refused), tier-B memory-like
failures as a stop for a user ruling, NB(a) (NOT_STARTED_PAUSED -> NOT_STARTED with cause PAUSED; disallowed stage
pairs refused), C13 (strict canonical plan bytes bound to their SHA), C14 (horizon from the roster), decision 7 (one
lock per segment), rule 7 on the v2 result, run_gates verbatim equality with v1, and the amendment v6.1 calibration
classifier (diagnostic_gates with horizon 38,400 and alarm strictly after 7,680; item-7 failure handling; malformed
evidence is an evidence problem, never instability)."""
from __future__ import annotations

import copy
import hashlib
import inspect
import json
import math
import os
import sys
import unittest
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s2_paths_v1  # noqa: E402,F401  (closure folders; pinned bytes checked)

import e_attempt_schema_v1 as sch  # noqa: E402
import e_roster_v1 as er  # noqa: E402
import eng_gates_v1 as g1  # noqa: E402
import eng_gates_v2 as g2  # noqa: E402
import failure_kind_v1 as fk  # noqa: E402
from formal_data_boundary_v3 import BoundaryError, canonical  # noqa: E402

RESULTS = {}
R, O, J = "raw_waypoint", "output_only_frozen_D", "joint_original"
U = 19200
LOCK = "d" * 64
LOCK2 = "9" * 64
UCAL_SHA = "f" * 64
OOM_TYPES = ["torch.OutOfMemoryError", "builtins.RuntimeError", "builtins.Exception", "builtins.BaseException"]
RETRY_TEXT = "1, infrastructure failures only (OOM, disconnect), never because of results"


# ---------------------------------------------------------------------------------------------------------------
# Builders

def make_plan(branch, u=U):
    segments = {}
    for segment in er.SEGMENTS[branch]:
        expected = er.expected_rows(branch, segment, u)
        rows = [{"run_id": "%s_%02d" % (segment.lower(), i), "q": r["q"], "head": r["head"],
                 "learning_rate": r["learning_rate"], "seed": r["seed"], "updates": r["updates"], "role": r["role"],
                 "reference_run_id": None} for i, r in enumerate(expected)]
        for i, r in enumerate(expected):
            if r["role"] == "low_end":
                ref = r["reference"]
                found = [rows[j]["run_id"] for j, o in enumerate(expected)
                         if o["role"] in er.REFERENCE_ROLES and all(o[k] == ref[k] for k in ref)]
                assert len(found) == 1, (segment, i)
                rows[i]["reference_run_id"] = found[0]
        segments[segment] = {"rows": rows}
    plan = {"schema": er.PLAN_SCHEMA_E, "branch": branch, "U": u, "attention": er.ATTENTION[branch],
            "segments": segments}
    raw = canonical(plan)
    return plan, raw, hashlib.sha256(raw).hexdigest()


def seg_rows(plan, segment):
    return {row["run_id"]: row for row in plan["segments"][segment]["rows"]}


def find_row(plan, segment, **want):
    rows = [row for row in plan["segments"][segment]["rows"] if all(row[k] == v for k, v in want.items())]
    assert len(rows) == 1, (segment, want, len(rows))
    return rows[0]


def e_ident(plan_sha, segment, row):
    branch = er.SEGMENT_BRANCH[segment]
    return sch.history_identity(er.PLAN_SCHEMA_E, plan_sha, segment, row, er.ATTENTION[branch])


def cal_rows():
    return [dict(r, run_id="ucal_%s_%d" % ("raw" if r["head"] == R else "out", r["seed"]))
            for r in er.calibration_rows()]


def cal_ident(row, plan_sha=UCAL_SHA):
    return sch.history_identity(er.PLAN_SCHEMA_UCAL, plan_sha, er.CALIBRATION_SEGMENT, row, "qk_rms")


def gate_values(updates, values, step0=10.0, rescaled=0):
    step = updates // 20
    assert len(values) == 20
    return {"step0_V0": float(step0), "validations": [{"update": step * k, "V0_ADE": float(v)}
                                                      for k, v in enumerate(values, 1)],
            "completed_updates": updates, "rescaled_count": rescaled}


def gate_flat(updates, median=2.0, step0=10.0):
    return gate_values(updates, [median] * 20, step0)


def evidence_of(exc, kind_expected):
    klass, kind, core, message = fk.classify_exception(exc, raised_by_check=False)
    assert (klass, kind) == ("OTHER", kind_expected), (klass, kind)
    return dict(core, update=12, phase="train"), message


def failure_for(aid, kind):
    if kind == "numeric":
        return {"record_sha256": "c" * 64, "attempt_id": aid, "failure_class": "NUMERIC",
                "failure_kind": "nonfinite_loss", "error": "non-finite loss",
                "failure_evidence": {"update": 5, "phase": "train", "check": "loss_finite", "tensors": [],
                                     "ended_by": "NumericFailure", "loss": "nan"}}
    if kind == "oom":
        evidence = {"update": 12, "phase": "train", "check": "OutOfMemoryError", "tensors": [],
                    "exception_types": list(OOM_TYPES), "raised_by_check": False}
        return {"record_sha256": "c" * 64, "attempt_id": aid, "failure_class": "OTHER",
                "failure_kind": "gpu_out_of_memory", "error": "CUDA out of memory. Tried to allocate 2.00 GiB",
                "failure_evidence": evidence}
    exc, want = {"io": (OSError(28, "No space left on device"), "io_error"),
                 "memlike": (RuntimeError("CUDA error: out of memory"), "other_exception"),
                 "timelimit": (BoundaryError("training time budget exceeded"), "time_or_authorization_limit"),
                 "config": (BoundaryError("request field differs"), "configuration_or_contract")}[kind]
    evidence, message = evidence_of(exc, want)
    return {"record_sha256": "c" * 64, "attempt_id": aid, "failure_class": "OTHER", "failure_kind": want,
            "error": message, "failure_evidence": evidence}


FAILED_KINDS = ("oom", "numeric", "io", "memlike", "timelimit", "config")


def attempt(identity, n, kind="pass", lock=None, rereads=0, gate=None):
    """kind: pass | oom | numeric | io | memlike | timelimit | config | gpu | deadline | paused | unknown | awaiting |
    incomplete | transport1 | transport2 | failed_awaiting."""
    aid = "a%02d_%s" % (n, identity["run_id"])
    status1 = {"pass": "COMPLETE", "awaiting": "COMPLETE", "incomplete": "COMPLETE", "transport2": "COMPLETE",
               "gpu": "NOT_STARTED_GPU", "deadline": "NOT_STARTED_DEADLINE", "paused": "NOT_STARTED_PAUSED",
               "unknown": "UNKNOWN"}.get(kind, "FAILED")
    status2 = ("COMPLETE_ACCEPTED" if kind == "pass" else "EVIDENCE_INCOMPLETE" if kind == "incomplete"
               else "FAILED_ACCEPTED" if kind in FAILED_KINDS else None)
    transport = kind in ("transport1", "transport2")
    return {"schema": sch.SCHEMA_ATTEMPT, "identity": copy.deepcopy(identity), "attempt_id": aid,
            "request_sha256": hashlib.sha256(aid.encode()).hexdigest(), "q_lock_sha256": lock,
            "transport_failed": transport,
            "stage1": None if kind == "transport1" else {"status": status1, "readback_entry": "rb_%02d" % n,
                                                          "summary_sha256": "a" * 64},
            "stage2": None if status2 is None else {"status": status2, "evidence_entry": "ev_%02d" % n,
                                                     "summary_sha256": "b" * 64, "evidence_rereads_used": rereads},
            "failure": failure_for(aid, kind) if kind in FAILED_KINDS else None,
            "gate_inputs": (gate or gate_flat(identity["updates"])) if kind == "pass" else None}


def history(identity, records):
    return {"schema": sch.SCHEMA_HISTORY, "identity": copy.deepcopy(identity), "attempts": records}


def hist(identity, kind, lock=None, median=2.0):
    """A whole history for a named row state (see BASE)."""
    updates = identity["updates"]
    if kind == "empty":
        records = []
    elif kind == "oom2":
        records = [attempt(identity, 0, "oom", lock), attempt(identity, 1, "oom", lock)]
    elif kind == "paused_then_oom":
        records = [attempt(identity, 0, "paused", lock), attempt(identity, 1, "oom", lock)]
    elif kind == "oom_paused_oom":
        records = [attempt(identity, 0, "oom", lock), attempt(identity, 1, "paused", lock),
                   attempt(identity, 2, "oom", lock)]
    elif kind == "paused_then_pass":
        records = [attempt(identity, 0, "paused", lock),
                   attempt(identity, 1, "pass", lock, gate=gate_flat(updates, median))]
    elif kind == "gatefail":
        records = [attempt(identity, 0, "pass", lock, gate=gate_flat(updates, 2.0, step0=1.0))]
    elif kind == "pass":
        records = [attempt(identity, 0, "pass", lock, gate=gate_flat(updates, median))]
    elif kind == "incomplete0":
        records = [attempt(identity, 0, "incomplete", lock, rereads=0)]
    elif kind == "incomplete1":
        records = [attempt(identity, 0, "incomplete", lock, rereads=1)]
    else:
        records = [attempt(identity, 0, kind, lock)]
    return history(identity, records)


BASE = {"pass": "ACCEPTED_PASS", "gatefail": "ACCEPTED_STABILITY_FAILURE", "numeric": "ACCEPTED_STABILITY_FAILURE",
        "empty": "NOT_STARTED", "gpu": "NOT_STARTED", "deadline": "NOT_STARTED", "paused": "NOT_STARTED",
        "unknown": "UNKNOWN_CONFIRM_FIRST", "oom": "INFRA_RETRY_ONCE", "oom2": "OTHER_STOP_REPORT",
        "io": "OTHER_STOP_REPORT", "memlike": "OTHER_STOP_REPORT", "timelimit": "OTHER_STOP_REPORT",
        "transport1": "TRANSPORT_REREAD", "transport2": "TRANSPORT_REREAD", "awaiting": "AWAITING_EVIDENCE_READBACK",
        "failed_awaiting": "AWAITING_EVIDENCE_READBACK", "incomplete0": "EVIDENCE_INCOMPLETE",
        "incomplete1": "EVIDENCE_INCOMPLETE"}
BASE_PENDING = {"empty", "gpu", "deadline", "paused", "unknown", "oom", "transport1", "transport2", "awaiting",
                "failed_awaiting", "incomplete0"}


def lock_for(segment):
    return LOCK if segment in er.SEGMENT_LOCK else None


class Fixture:
    def __init__(self, branch="Q", u=U):
        self.plan, self.raw, self.sha = make_plan(branch, u)
        self.approval = {"selected_candidate": branch, "U": u}

    def histories(self, segment, states=None, medians=None):
        states, medians = states or {}, medians or {}
        out = {}
        for run_id, row in seg_rows(self.plan, segment).items():
            identity = e_ident(self.sha, segment, row)
            out[run_id] = hist(identity, states.get(run_id, "empty"), lock_for(segment), medians.get(run_id, 2.0))
        return out

    def classify(self, segment, histories):
        return g2.classify_segment(self.raw, self.sha, self.approval, segment, histories)


# ---------------------------------------------------------------------------------------------------------------

def _find_prereg():
    candidates = []
    if os.environ.get("SKILLFORMER_PREREGISTRATION"):
        candidates.append(Path(os.environ["SKILLFORMER_PREREGISTRATION"]))
    for parent in HERE.parents:
        candidates.append(parent / "config" / "preregistration.json")
    for path in candidates:
        if path.is_file():
            return path
    return None


class RegisteredRule(unittest.TestCase):
    def test_retry_rule_text_and_limit(self):
        self.assertEqual(g2.REGISTERED_RETRY_RULE, RETRY_TEXT)
        self.assertEqual(g2.RETRY_LIMIT, 1)
        self.assertIs(type(g2.RETRY_LIMIT), int)
        self.assertIs(g2.OOM_KINDS, fk.OOM_KINDS)
        self.assertEqual(g2.STAGE1, sch.STAGE1)
        self.assertIn("NOT_STARTED_PAUSED", g2.STAGE1)
        with self.assertRaises(BoundaryError):
            g2._parse_retry_limit("2, any failure")
        self.assertFalse(hasattr(g2, "classify"), "the v1 single-row classify must not exist (conflict C1)")
        self.assertFalse(hasattr(g2, "low_end_check"), "the v1 caller-fed low_end_check must not exist (finding 3)")
        path = _find_prereg()
        if path is None:
            RESULTS["registered_retry_rule"] = {"text_literal": "EQUAL", "file": "NOT_PRESENT_ON_THIS_HOST"}
            self.skipTest("preregistration.json not present; literal checked only")
        data = json.loads(path.read_text(encoding="utf-8"))
        text = (data["unresolved"]["formal_compute_job_time_storage_retry_limits"]["decision"]["stage_1_envelope"]
                ["retry_limit"])
        self.assertEqual(text, g2.REGISTERED_RETRY_RULE)
        self.assertEqual(int(text.split(",", 1)[0]), g2.RETRY_LIMIT)
        RESULTS["registered_retry_rule"] = {"text_literal": "EQUAL", "file": str(path),
                                            "file_sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


def curve(values, horizon=U):
    step = horizon // 20
    return [{"update": step * (i + 1), "V0_ADE": float(v)} for i, v in enumerate(values)]


class RunGatesV2(unittest.TestCase):
    def test_source_verbatim(self):
        self.assertEqual(inspect.getsource(g1.run_gates), inspect.getsource(g2.run_gates))
        self.assertEqual(inspect.getsource(g1._finite), inspect.getsource(g2._finite))
        RESULTS["run_gates_source_equal_v1"] = True

    def test_equivalence_table(self):
        good = [5, 4, 3, 2.5, 2, 1.9, 1.8, 1.7, 1.6, 1.5, 1.4, 1.3, 1.2, 1.1, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]
        cases = {
            "pass": (good, 6.0, U, 0, U),
            "median_not_below_step0": (good, 1.0, U, 0, U),
            "alarm_pair_starting_at_4th": (good[:3] + [9.1, 9.1] + good[5:], 6.0, U, 0, U),
            "pair_starting_at_3rd_not_counted": ([5, 4, 13, 13] + good[4:], 14.0, U, 0, U),
            "single_spike_no_alarm": (good[:6] + [9.0] + good[7:], 6.0, U, 0, U),
            "rescaled_once": (good, 6.0, U, 1, U),
            "short_grid": (good[:19], 6.0, U, 0, U),
            "nan_point": (good[:19] + [float("nan")], 6.0, U, 0, U),
            "step0_missing": (good, None, U, 0, U),
            "incomplete_horizon": (good, 6.0, 15360, 0, U),
            "edet_960": (good, 6.0, 960, 0, 960),
            "u_38400": (good, 6.0, 38400, 0, 38400),
            "zero_curve": ([0.0] * 20, 6.0, U, 0, U),
        }
        table = {}
        for name, (values, step0, completed, rescaled, horizon) in cases.items():
            a = g1.run_gates(step0, curve(values, horizon), completed, horizon, rescaled)
            b = g2.run_gates(step0, curve(values, horizon), completed, horizon, rescaled)
            self.assertEqual(json.dumps(a, sort_keys=True), json.dumps(b, sort_keys=True), name)
            table[name] = [b["numerical_gate"], b["learning_gate"], b["alarm_update"]]
        RESULTS["run_gates_equivalence_v1"] = table


VALUES = [0.0, -0.0, 5e-324, 2.2e-308, 1.0, 1.0 + 2.0 ** -52, 1.5, 1.5 + 2.0 ** -51, 2.0, 3.0, 1e308,
          1.7976931348623157e308]


class LowEndCompare(unittest.TestCase):
    def test_oracle_cross_product(self):
        count = 0
        for low in VALUES:
            for ref in VALUES:
                result = g2.low_end_compare(low, ref)
                oracle = Fraction(low) <= Fraction(3, 2) * Fraction(ref)
                self.assertEqual(result["pass"], oracle, (low, ref))
                self.assertEqual(result["status"], "PASS" if oracle else "CLEARLY_NOT_LEARNING")
                ratio = result["ratio_for_reporting"]
                self.assertTrue(ratio is None or (type(ratio) is float and math.isfinite(ratio)), (low, ref))
                if ref == 0.0:
                    self.assertIsNone(ratio)
                self.assertEqual(result["rule"], "low_median <= 1.5 * reference_median")
                json.dumps(result, allow_nan=False)
                count += 1
        RESULTS["low_end_oracle_pairs"] = count

    def test_named_cases(self):
        out = {}
        boundary = g2.low_end_compare(3.0, 2.0)
        self.assertEqual((boundary["status"], boundary["ratio_for_reporting"]), ("PASS", 1.5))
        ref, low = 1.0 + 2.0 ** -52, 1.5 + 2.0 ** -51
        self.assertTrue(low <= 1.5 * ref, "float rounding makes the v1 test pass at 1 ulp")
        self.assertEqual(g2.low_end_compare(low, ref)["status"], "CLEARLY_NOT_LEARNING")
        zero = g2.low_end_compare(0.0, 0.0)
        self.assertEqual((zero["status"], zero["ratio_for_reporting"]), ("PASS", None))
        zero_low_pos = g2.low_end_compare(0.1, 0.0)
        self.assertEqual((zero_low_pos["status"], zero_low_pos["ratio_for_reporting"]), ("CLEARLY_NOT_LEARNING", None))
        neg_zero = g2.low_end_compare(0.0, -0.0)
        self.assertEqual((neg_zero["status"], neg_zero["ratio_for_reporting"]), ("PASS", None))
        self.assertEqual(g2.low_end_compare(0.1, -0.0)["status"], "CLEARLY_NOT_LEARNING")
        sub = g2.low_end_compare(1.0, 5e-324)
        self.assertEqual((sub["status"], sub["ratio_for_reporting"]), ("CLEARLY_NOT_LEARNING", None))
        json.dumps(sub, allow_nan=False)
        huge = g2.low_end_compare(1.0e308, 1.7e308)
        self.assertEqual(huge["status"], "PASS")
        self.assertTrue(math.isfinite(huge["ratio_for_reporting"]))
        for name, value in (("boundary", boundary), ("zero_zero", zero), ("zero_ref_positive_low", zero_low_pos),
                            ("subnormal_ref", sub), ("huge_ref", huge)):
            out[name] = [value["status"], value["ratio_for_reporting"]]
        RESULTS["low_end_named"] = out

    def test_refusals(self):
        bad = [float("nan"), float("inf"), float("-inf"), -0.5, -5e-324, 1, 0, True, False, "1.0", None, Fraction(1)]
        for value in bad:
            with self.assertRaises(g2.EvidenceError, msg=repr(value)):
                g2.low_end_compare(value, 1.0)
            with self.assertRaises(g2.EvidenceError, msg=repr(value)):
                g2.low_end_compare(1.0, value)
        self.assertTrue(issubclass(g2.EvidenceError, BoundaryError))
        RESULTS["low_end_refusals"] = len(bad) * 2


class SegmentLowEnd(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fx = Fixture("Q")
        cls.low = find_row(cls.fx.plan, "Q2b", role="low_end", q="full", head=R)["run_id"]
        cls.ref = find_row(cls.fx.plan, "Q2b", role="low_end_reference", q="full", head=R)["run_id"]
        cls.ego_low = find_row(cls.fx.plan, "Q2b", role="low_end", q="ego_only", head=O)["run_id"]

    def expected(self, low_kind, ref_kind):
        low_base, ref_base = BASE[low_kind], BASE[ref_kind]
        if low_base != "ACCEPTED_PASS":
            return low_base, ("NOT_EVALUATED_LOW_RUN_PENDING" if low_kind in BASE_PENDING
                              else "NOT_EVALUATED_LOW_RUN_NOT_PASSING")
        if ref_base == "ACCEPTED_PASS":
            return "ACCEPTED_PASS", "PASS"
        if ref_kind in BASE_PENDING:
            return "LOW_END_AWAITING_REFERENCE", "AWAITING_REFERENCE"
        if ref_base == "ACCEPTED_STABILITY_FAILURE":
            return "LOW_END_UNEVALUABLE", "REFERENCE_DID_NOT_PASS"
        return "LOW_END_UNEVALUABLE", "REFERENCE_UNAVAILABLE"

    def test_low_end_matrix(self):
        kinds = sorted(BASE)
        table = {}
        for low_kind in kinds:
            for ref_kind in kinds:
                histories = self.fx.histories("Q2b", {self.low: low_kind, self.ref: ref_kind})
                result = self.fx.classify("Q2b", histories)
                run = result["runs"][self.low]
                want = self.expected(low_kind, ref_kind)
                self.assertEqual((run["class"], run["low_end"]["status"]), want, (low_kind, ref_kind))
                self.assertEqual(result["runs"][self.ref]["class"], BASE[ref_kind])
                self.assertIsNone(result["runs"][self.ref]["low_end"])
                if run["class"] == "ACCEPTED_PASS":
                    self.assertEqual(result["runs"][self.ref]["class"], "ACCEPTED_PASS")
                json.dumps(result, allow_nan=False)
                table["%s|%s" % (low_kind, ref_kind)] = list(want)
        RESULTS["low_end_matrix_size"] = len(table)
        RESULTS["low_end_matrix_sample"] = {k: table[k] for k in ("pass|pass", "pass|paused", "pass|numeric",
                                                                  "pass|io", "pass|incomplete1", "pass|incomplete0",
                                                                  "awaiting|pass", "gatefail|pass")}

    def test_comparison_outcomes(self):
        out = {}
        for name, (low_median, ref_median, want, ratio) in {
                "boundary_pass": (3.0, 2.0, "ACCEPTED_PASS", 1.5),
                "above_fails": (3.1, 2.0, "LOW_END_NOT_LEARNING", 1.55),
                "zero_ref_zero_low": (0.0, 0.0, "ACCEPTED_PASS", None),
                "zero_ref_positive_low": (0.1, 0.0, "LOW_END_NOT_LEARNING", None)}.items():
            histories = self.fx.histories("Q2b", {self.low: "pass", self.ref: "pass"},
                                          {self.low: low_median, self.ref: ref_median})
            result = self.fx.classify("Q2b", histories)
            run = result["runs"][self.low]
            self.assertEqual(run["class"], want, name)
            self.assertEqual(run["low_end"]["ratio_for_reporting"], ratio, name)
            if want == "LOW_END_NOT_LEARNING":
                self.assertEqual(run["closeout"], "STOP")
                self.assertIn(self.low, result["stops"])
            out[name] = run["class"]
        # ego_only low-end pairs with the Q2b ego_only 3e-4 seed-1001 main row (reading R17C)
        ref_id = find_row(self.fx.plan, "Q2b", role="main", q="ego_only", head=O, seed=1001)["run_id"]
        result = self.fx.classify("Q2b", self.fx.histories("Q2b", {self.ego_low: "pass", ref_id: "pass"}))
        self.assertEqual(result["runs"][self.ego_low]["class"], "ACCEPTED_PASS")
        self.assertEqual(result["runs"][self.ego_low]["reference_run_id"], ref_id)
        self.assertEqual(len(result["low_end_required"]), 4)
        RESULTS["low_end_comparisons"] = out

    def test_omission_cannot_pass(self):
        # the reviewer's example: a passing low-end run without any caller low_end field and no reference evidence
        result = self.fx.classify("Q2b", self.fx.histories("Q2b", {self.low: "pass"}))
        self.assertEqual(result["runs"][self.low]["class"], "LOW_END_AWAITING_REFERENCE")
        self.assertFalse(result["all_pass"])
        RESULTS["omitted_low_end"] = result["runs"][self.low]["class"]

    def test_caller_fields_refused(self):
        refused = {}
        base = self.fx.histories("Q2b", {self.low: "pass", self.ref: "pass"})
        mutations = {
            "attempt_gates": lambda h: h[self.low]["attempts"][0].update(gates={"pass": True}),
            "attempt_low_end": lambda h: h[self.low]["attempts"][0].update(low_end={"pass": True}),
            "main_run_low_end": lambda h: h[self.ref]["attempts"][0].update(low_end={"pass": False}),
            "gate_horizon": lambda h: h[self.low]["attempts"][0]["gate_inputs"].update(horizon=U),
            "gate_zeroed_count": lambda h: h[self.low]["attempts"][0]["gate_inputs"].update(zeroed_count=0),
            "gate_all_finite": lambda h: h[self.low]["attempts"][0]["gate_inputs"].update(all_finite=True),
            "legacy_infra_retries_used": lambda h: h[self.low]["attempts"][0].update(infra_retries_used=0),
            "history_extra_key": lambda h: h[self.low].update(infra_retries_used=0),
            "negative_ade": lambda h: h[self.low]["attempts"][0]["gate_inputs"]["validations"][19].update(V0_ADE=-0.5),
            "completed_short": lambda h: h[self.low]["attempts"][0]["gate_inputs"].update(completed_updates=U - 1),
            "missing_state": lambda h: h.pop(self.ref),
            "extra_state": lambda h: h.update(foreign_run=copy.deepcopy(h[self.ref])),
            "history_none": lambda h: h.update({self.ref: None}),
        }
        for name, mutate in mutations.items():
            histories = copy.deepcopy(base)
            mutate(histories)
            with self.assertRaises(BoundaryError, msg=name):
                self.fx.classify("Q2b", histories)
            refused[name] = "REFUSED"
        RESULTS["caller_fields_refused"] = refused


class SegmentRetryAndStates(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fx = Fixture("Q")
        cls.rid = find_row(cls.fx.plan, "Q1", head=R, seed=1001)["run_id"]

    def one(self, state):
        result = self.fx.classify("Q1", self.fx.histories("Q1", {self.rid: state}))
        return result["runs"][self.rid]

    def test_retry_table(self):
        table = {
            "empty": ("NOT_STARTED", 0, None),
            "oom": ("INFRA_RETRY_ONCE", 0, None),
            "oom2": ("OTHER_STOP_REPORT", 1, "INFRA_RETRY_SPENT"),
            "paused_then_oom": ("INFRA_RETRY_ONCE", 0, None),
            "oom_paused_oom": ("OTHER_STOP_REPORT", 1, "INFRA_RETRY_SPENT"),
            "paused_then_pass": ("ACCEPTED_PASS", 0, None),
            "io": ("OTHER_STOP_REPORT", 0, "OTHER_FAILURE"),
            "timelimit": ("OTHER_STOP_REPORT", 0, "TIME_LIMIT"),
            "memlike": ("OTHER_STOP_REPORT", 0, "MEMORY_LIKE_USER_RULING"),
            "numeric": ("ACCEPTED_STABILITY_FAILURE", 0, "NUMERIC"),
            "gatefail": ("ACCEPTED_STABILITY_FAILURE", 0, "GATES"),
            "incomplete1": ("EVIDENCE_INCOMPLETE", 0, "EVIDENCE_INCOMPLETE_AFTER_REREAD"),
        }
        out = {}
        for state, (klass, used, reason) in table.items():
            run = self.one(state)
            self.assertEqual((run["class"], run["retries_used"], run["stop_reason"]), (klass, used, reason), state)
            out[state] = [run["class"], run["retries_used"], run["stop_reason"]]
        self.assertEqual(self.one("memlike")["memory_like"], "cuda_error_out_of_memory")
        self.assertEqual(self.one("incomplete1")["closeout"], "STOP")
        self.assertEqual(self.one("incomplete0")["closeout"], "PENDING")
        RESULTS["retry_table"] = out

    def test_inverted_v1_oom_without_history(self):
        # test_rules_v1.py:143-144 gave INFRA_RETRY_ONCE for an OOM with no history; v2 refuses.
        histories = self.fx.histories("Q1", {self.rid: "oom"})
        for name, mutate in {"history_none": lambda h: h.update({self.rid: None}),
                             "history_absent": lambda h: h.pop(self.rid),
                             "history_empty_dict": lambda h: h.update({self.rid: {}}),
                             "history_wrong_schema": lambda h: h[self.rid].update(
                                 schema="skillformer_infra_retry_history_v1")}.items():
            bad = copy.deepcopy(histories)
            mutate(bad)
            with self.assertRaises(BoundaryError, msg=name):
                self.fx.classify("Q1", bad)
        identity = e_ident(self.fx.sha, "Q1", seg_rows(self.fx.plan, "Q1")[self.rid])
        with self.assertRaises(sch.AttemptSchemaError):
            g2.retries_used(None, identity)
        with self.assertRaises(sch.AttemptSchemaError):
            g2.validate_history(None, identity)
        self.assertEqual(g2.retries_used(hist(identity, "oom2"), identity), 1)
        self.assertEqual(g2.retries_used(hist(identity, "oom_paused_oom"), identity), 1)
        self.assertTrue(g2.requeue_eligible(hist(identity, "oom"), identity))
        self.assertFalse(g2.requeue_eligible(hist(identity, "oom2"), identity))
        self.assertTrue(g2.requeue_eligible(hist(identity, "paused"), identity))
        RESULTS["inverted_v1_oom_no_history"] = "REFUSED"

    def test_history_refusals(self):
        identity = e_ident(self.fx.sha, "Q1", seg_rows(self.fx.plan, "Q1")[self.rid])
        oom = attempt(identity, 0, "oom")
        cases = {
            "three_ooms": [attempt(identity, 0, "oom"), attempt(identity, 1, "oom"), attempt(identity, 2, "oom")],
            "fail_then_pass": [attempt(identity, 0, "numeric"), attempt(identity, 1, "pass")],
            "io_then_pass": [attempt(identity, 0, "io"), attempt(identity, 1, "pass")],
            "memlike_then_retry": [attempt(identity, 0, "memlike"), attempt(identity, 1, "pass")],
            "duplicate_attempt": [oom, copy.deepcopy(oom)],
            "forged_oom_on_oserror": [dict(attempt(identity, 0, "io"))],
            "numeric_relabelled_oom": [attempt(identity, 0, "numeric")],
        }
        cases["forged_oom_on_oserror"][0]["failure"]["failure_kind"] = "gpu_out_of_memory"
        cases["numeric_relabelled_oom"][0]["failure"].update(failure_class="OTHER", failure_kind="gpu_out_of_memory")
        out = {}
        for name, records in cases.items():
            histories = self.fx.histories("Q1")
            histories[self.rid] = history(identity, records)
            with self.assertRaises(BoundaryError, msg=name):
                self.fx.classify("Q1", histories)
            out[name] = "REFUSED"
        other_row = find_row(self.fx.plan, "Q1", head=R, seed=1002)
        histories = self.fx.histories("Q1")
        histories[self.rid] = hist(e_ident(self.fx.sha, "Q1", other_row), "pass")
        with self.assertRaises(BoundaryError):
            self.fx.classify("Q1", histories)
        out["identity_of_another_row"] = "REFUSED"
        RESULTS["history_refusals"] = out

    def test_not_started_paused_and_stage_pairs(self):
        run = self.one("paused")
        self.assertEqual((run["class"], run["not_started_cause"], run["closeout"]), ("NOT_STARTED", "PAUSED", "PENDING"))
        self.assertEqual(self.one("gpu")["not_started_cause"], "GPU")
        self.assertEqual(self.one("deadline")["not_started_cause"], "DEADLINE")
        self.assertEqual(self.one("empty")["not_started_cause"], "NO_ATTEMPT")
        identity = e_ident(self.fx.sha, "Q1", seg_rows(self.fx.plan, "Q1")[self.rid])
        self.assertEqual(g2.not_started_cause(attempt(identity, 0, "paused")), "PAUSED")
        with self.assertRaises(BoundaryError):
            g2.not_started_cause(attempt(identity, 0, "pass"))
        pairs = {
            "paused_with_stage2": ("paused", {"status": "COMPLETE_ACCEPTED"}),
            "unknown_with_stage2": ("unknown", {"status": "EVIDENCE_INCOMPLETE"}),
            "complete_with_failed_accepted": ("pass", {"status": "FAILED_ACCEPTED"}),
            "failed_with_complete_accepted": ("oom", {"status": "COMPLETE_ACCEPTED"}),
        }
        out = {}
        for name, (kind, stage2) in pairs.items():
            record = attempt(identity, 0, kind)
            record["stage2"] = dict({"evidence_entry": "ev", "summary_sha256": "b" * 64, "evidence_rereads_used": 0},
                                    **stage2)
            histories = self.fx.histories("Q1")
            histories[self.rid] = history(identity, [record])
            with self.assertRaises(BoundaryError, msg=name):
                self.fx.classify("Q1", histories)
            out[name] = "REFUSED"
        RESULTS["paused_and_pairs"] = out

    def test_all_pass_and_q1_has_no_low_end(self):
        rows = seg_rows(self.fx.plan, "Q1")
        result = self.fx.classify("Q1", self.fx.histories("Q1", dict.fromkeys(rows, "pass")))
        self.assertTrue(result["all_pass"])
        self.assertEqual(result["low_end_required"], [])
        self.assertIsNone(result["q_lock_sha256"])
        self.assertEqual(result["U"], U)
        self.assertEqual(result["roster_sha256"], er.roster_sha256(self.fx.plan, "Q1"))
        result = self.fx.classify("Q1", self.fx.histories("Q1", dict(dict.fromkeys(rows, "pass"), **{self.rid: "oom"})))
        self.assertFalse(result["all_pass"])
        self.assertEqual(result["pending"], {self.rid: "INFRA_RETRY_ONCE"})
        json.dumps(result, allow_nan=False)
        with self.assertRaises(BoundaryError):
            g2.outside_q_first_segment(result)
        RESULTS["q1_all_pass"] = True


class SegmentBinding(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fx = Fixture("Q")

    def test_plan_binding(self):
        fx = self.fx
        histories = fx.histories("Q1")
        out = {}
        tampered = fx.raw.replace(b'"U":19200', b'"U":38400', 1)
        with self.assertRaises(BoundaryError):
            g2.classify_segment(tampered, fx.sha, fx.approval, "Q1", histories)
        out["tampered_bytes"] = "REFUSED"
        indented = json.dumps(fx.plan, indent=1, sort_keys=True).encode("utf-8")
        with self.assertRaises(BoundaryError):
            g2.classify_segment(indented, hashlib.sha256(indented).hexdigest(), fx.approval, "Q1", histories)
        out["non_canonical_plan"] = "REFUSED"
        for name, approval in {"approval_branch_l": {"selected_candidate": "L", "U": U},
                               "approval_other_u": {"selected_candidate": "Q", "U": 38400},
                               "approval_missing": {}}.items():
            with self.assertRaises(BoundaryError, msg=name):
                g2.classify_segment(fx.raw, fx.sha, approval, "Q1", histories)
            out[name] = "REFUSED"
        for name, segment in {"segment_of_other_branch": "L", "segment_unknown": "Q3", "segment_calibration":
                              er.CALIBRATION_SEGMENT}.items():
            with self.assertRaises(BoundaryError, msg=name):
                g2.classify_segment(fx.raw, fx.sha, fx.approval, segment, histories)
            out[name] = "REFUSED"
        # Q2a histories passed as Q2b
        with self.assertRaises(BoundaryError):
            g2.classify_segment(fx.raw, fx.sha, fx.approval, "Q2b", fx.histories("Q2a"))
        out["q2a_states_for_q2b"] = "REFUSED"
        # a history of another plan SHA
        run = find_row(fx.plan, "Q1", head=R, seed=1001)
        other = e_ident("0" * 64, "Q1", run)
        bad = copy.deepcopy(histories)
        bad[run["run_id"]] = hist(other, "pass")
        with self.assertRaises(BoundaryError):
            fx.classify("Q1", bad)
        out["history_of_other_plan"] = "REFUSED"
        # a calibration history can never stand for an E row
        crow = dict(cal_rows()[0], run_id=run["run_id"])
        bad = copy.deepcopy(histories)
        bad[run["run_id"]] = hist(cal_ident(crow), "pass")
        with self.assertRaises(BoundaryError):
            fx.classify("Q1", bad)
        out["calibration_history_as_e"] = "REFUSED"
        RESULTS["plan_binding"] = out

    def test_one_lock_per_segment(self):
        fx = self.fx
        rows = sorted(seg_rows(fx.plan, "Q2a"))
        histories = fx.histories("Q2a", {rows[0]: "pass", rows[1]: "pass"})
        result = fx.classify("Q2a", histories)
        self.assertEqual(result["q_lock_sha256"], LOCK)
        identity = histories[rows[1]]["identity"]
        histories[rows[1]] = history(identity, [attempt(identity, 0, "pass", lock=LOCK2)])
        with self.assertRaises(BoundaryError):
            fx.classify("Q2a", histories)
        RESULTS["one_lock_per_segment"] = "REFUSED_SECOND_LOCK"

    def test_edet_segment(self):
        fx = self.fx
        rows = seg_rows(fx.plan, "Edet_Qa")
        self.assertTrue(all(row["updates"] == er.EDET_UPDATES for row in rows.values()))
        result = fx.classify("Edet_Qa", fx.histories("Edet_Qa", dict.fromkeys(rows, "pass")))
        self.assertTrue(result["all_pass"])
        self.assertEqual({run["role"] for run in result["runs"].values()}, set(er.EDET_ROLES))
        rule7 = g2.outside_q_first_segment(result)
        self.assertFalse(rule7["stop_and_report"])
        RESULTS["edet_qa_960_all_pass"] = True

    def test_rule7(self):
        fx = self.fx
        low = find_row(fx.plan, "Q2b", role="low_end", q="full", head=R)["run_id"]
        ref = find_row(fx.plan, "Q2b", role="low_end_reference", q="full", head=R)["run_id"]
        unevaluable = fx.classify("Q2b", fx.histories("Q2b", {low: "pass", ref: "numeric"}))
        rule7 = g2.outside_q_first_segment(unevaluable)
        self.assertTrue(rule7["stop_and_report"])
        self.assertEqual(rule7["stopping_runs"], {low: "LOW_END_UNEVALUABLE", ref: "ACCEPTED_STABILITY_FAILURE"})
        awaiting = fx.classify("Q2b", fx.histories("Q2b", {low: "pass", ref: "paused"}))
        rule7b = g2.outside_q_first_segment(awaiting)
        self.assertFalse(rule7b["stop_and_report"])
        self.assertEqual(rule7b["pending"][low], "LOW_END_AWAITING_REFERENCE")
        forged = copy.deepcopy(awaiting)
        forged["runs"][low]["class"] = "WEIRD"
        with self.assertRaises(BoundaryError):
            g2.outside_q_first_segment(forged)
        forged = copy.deepcopy(awaiting)
        forged["runs"][low]["closeout"] = "PASS"
        with self.assertRaises(BoundaryError):
            g2.outside_q_first_segment(forged)
        RESULTS["rule7"] = {"unevaluable": rule7["stopping_runs"], "awaiting_pending": rule7b["pending"][low]}

    def test_closeout(self):
        self.assertEqual(g2.closeout("ACCEPTED_PASS"), "PASS")
        self.assertEqual(g2.closeout("EVIDENCE_INCOMPLETE", 0), "PENDING")
        self.assertEqual(g2.closeout("EVIDENCE_INCOMPLETE", 1), "STOP")
        self.assertEqual(g2.closeout("LOW_END_AWAITING_REFERENCE"), "PENDING")
        self.assertEqual(g2.closeout("LOW_END_UNEVALUABLE"), "STOP")
        for args in (("EVIDENCE_INCOMPLETE", True), ("EVIDENCE_INCOMPLETE", 0.0), ("EVIDENCE_INCOMPLETE", None),
                     ("EVIDENCE_INCOMPLETE", 2), ("ACCEPTED_PASS", 0), ("UNKNOWN", None), (None, None)):
            with self.assertRaises(BoundaryError, msg=repr(args)):
                g2.closeout(*args)
        RESULTS["closeout"] = "OK"

    def test_l_branch_dormant_table(self):
        fx = Fixture("L")
        low = find_row(fx.plan, "L", role="low_end", q="ego_only", head=R)
        ref = find_row(fx.plan, "L", role="main", q="ego_only", head=R, seed=1001)
        self.assertEqual(low["reference_run_id"], ref["run_id"])
        full_low = find_row(fx.plan, "L", role="low_end", q="full", head=O)
        full_ref = find_row(fx.plan, "L", role="low_end_reference", q="full", head=O)
        result = fx.classify("L", fx.histories("L", {low["run_id"]: "pass", ref["run_id"]: "pass",
                                                     full_low["run_id"]: "pass", full_ref["run_id"]: "gatefail"}))
        self.assertEqual(result["runs"][low["run_id"]]["class"], "ACCEPTED_PASS")
        self.assertEqual(result["runs"][full_low["run_id"]]["class"], "LOW_END_UNEVALUABLE")
        self.assertIsNone(result["q_lock_sha256"])
        RESULTS["l_branch_low_end"] = {"ego_only": "ACCEPTED_PASS", "full_ref_gatefail": "LOW_END_UNEVALUABLE"}


class Calibration(unittest.TestCase):
    def run_cal(self, kinds, gates=None):
        rows = cal_rows()
        histories = {}
        for row in rows:
            identity = cal_ident(row)
            kind = kinds.get(row["run_id"], "pass")
            if gates and row["run_id"] in gates:
                histories[row["run_id"]] = history(identity, [attempt(identity, 0, "pass",
                                                                      gate=gates[row["run_id"]])])
            else:
                histories[row["run_id"]] = hist(identity, kind)
        return g2.classify_calibration(UCAL_SHA, rows, histories), rows, histories

    def test_item7_table(self):
        first = cal_rows()[0]["run_id"]
        table = {
            "pass": ("CAL_PASS", None),
            "numeric": ("CAL_STOP_STABILITY", "NUMERIC"),
            "gatefail": ("CAL_STOP_STABILITY", "GATES"),
            "oom": ("INFRA_RETRY_ONCE", "gpu_out_of_memory"),
            "oom2": ("STOP_REPORT", "INFRA_RETRY_SPENT"),
            "paused_then_oom": ("INFRA_RETRY_ONCE", "gpu_out_of_memory"),
            "memlike": ("STOP_REPORT_USER_RULING", "MEMORY_LIKE"),
            "paused": ("REQUEUE_UNDER_APPROVAL", "PAUSED"),
            "gpu": ("REQUEUE_UNDER_APPROVAL", "GPU"),
            "deadline": ("REQUEUE_UNDER_APPROVAL", "DEADLINE"),
            "unknown": ("STOP_REPORT", "UNKNOWN"),
            "transport1": ("STOP_REPORT", "TRANSPORT"),
            "transport2": ("STOP_REPORT", "TRANSPORT"),
            "awaiting": ("CAL_AWAITING_EVIDENCE_READBACK", None),
            "failed_awaiting": ("CAL_AWAITING_EVIDENCE_READBACK", None),
            "incomplete0": ("CAL_EVIDENCE_REREAD", None),
            "incomplete1": ("STOP_REPORT", "EVIDENCE_INCOMPLETE_AFTER_REREAD"),
            "io": ("STOP_REPORT", "OTHER_FAILURE"),
            "timelimit": ("STOP_REPORT", "TIME_LIMIT"),
            "config": ("STOP_REPORT", "CONFIGURATION"),
            "empty": ("CAL_NOT_RUN", None),
        }
        out = {}
        for kind, (klass, cause) in table.items():
            result, _, _ = self.run_cal({first: kind})
            run = result["runs"][first]
            self.assertEqual((run["class"], run["cause"]), (klass, cause), kind)
            self.assertEqual(run["instability"], klass == "CAL_STOP_STABILITY", kind)
            self.assertEqual(result["stability_stop"], klass == "CAL_STOP_STABILITY", kind)
            self.assertEqual(result["all_pass"], klass == "CAL_PASS", kind)
            self.assertEqual(result["u_inputs_ready"], klass == "CAL_PASS", kind)
            json.dumps(result, allow_nan=False)
            out[kind] = [run["class"], run["cause"], run["closeout"]]
        self.assertEqual(self.run_cal({first: "memlike"})[0]["runs"][first]["memory_like"], "cuda_error_out_of_memory")
        RESULTS["calibration_item7"] = out

    def test_alarm_strictly_after_7680_and_scaled_gates(self):
        first = cal_rows()[0]["run_id"]
        tail = [2.5, 2.0, 1.9, 1.8, 1.7, 1.6, 1.5, 1.4, 1.3, 1.2, 1.1, 1.0, 1.0, 1.0, 1.0]
        pair_at_7680 = gate_values(38400, [5, 4, 3, 13, 13] + tail, step0=20.0)
        pair_after = gate_values(38400, [5, 4, 3, 3, 13, 13] + tail[1:], step0=20.0)
        rescaled = dict(gate_flat(38400), rescaled_count=1)
        out = {}
        result = self.run_cal({}, {first: pair_at_7680})[0]["runs"][first]
        self.assertEqual(result["class"], "CAL_PASS")
        self.assertIsNone(result["gates"]["alarm_update"])
        e_rule = g2.run_gates(20.0, pair_at_7680["validations"], 38400, 38400, 0)
        self.assertFalse(e_rule["learning_gate"], "the E rule (inclusive U/5) alarms on the same curve")
        out["pair_starting_at_7680"] = ["CAL_PASS", "E_rule_alarm_%s" % e_rule["alarm_update"]]
        result = self.run_cal({}, {first: pair_after})[0]["runs"][first]
        self.assertEqual((result["class"], result["cause"], result["gates"]["alarm_update"]),
                         ("CAL_STOP_STABILITY", "GATES", 11520))
        out["pair_starting_at_9600"] = [result["class"], result["gates"]["alarm_update"]]
        result = self.run_cal({}, {first: rescaled})[0]["runs"][first]
        self.assertEqual((result["class"], result["gates"]["numerical_gate"]), ("CAL_STOP_STABILITY", False))
        out["rescaled_once"] = result["class"]
        self.assertEqual(g2.DIAG_RECORD_SHA256, "b95c1e3e701544c5392f65098b31f90a68f9dd1e83974afcf3196256f283f457")
        RESULTS["calibration_alarm"] = out

    def test_evidence_problem_is_not_instability(self):
        rows = cal_rows()
        first = rows[0]
        identity = cal_ident(first)
        base = {row["run_id"]: hist(cal_ident(row), "pass") for row in rows}
        short = gate_flat(38400)
        short["validations"].pop()
        e_fx = Fixture("Q")
        e_row = find_row(e_fx.plan, "Q1", head=R, seed=1001)
        problems = {
            "history_none": None,
            "history_wrong_schema": dict(hist(identity, "pass"), schema="skillformer_infra_retry_history_v1"),
            "gate_19_points": history(identity, [dict(attempt(identity, 0, "pass"), gate_inputs=short)]),
            "forged_oom_on_oserror": history(identity, [attempt(identity, 0, "io")]),
            "e_history": hist(e_ident(e_fx.sha, "Q1", dict(e_row, run_id=first["run_id"])), "pass"),
            "other_plan_sha": hist(cal_ident(first, plan_sha="1" * 64), "pass"),
            "three_ooms": history(identity, [attempt(identity, n, "oom") for n in range(3)]),
            "fail_then_pass": history(identity, [attempt(identity, 0, "numeric"), attempt(identity, 1, "pass")]),
        }
        problems["forged_oom_on_oserror"]["attempts"][0]["failure"]["failure_kind"] = "gpu_out_of_memory"
        out = {}
        for name, value in problems.items():
            histories = dict(base, **{first["run_id"]: value})
            result = g2.classify_calibration(UCAL_SHA, rows, histories)
            run = result["runs"][first["run_id"]]
            self.assertEqual((run["class"], run["cause"], run["instability"]), ("STOP_REPORT", "EVIDENCE_PROBLEM", False),
                             name)
            self.assertFalse(result["stability_stop"], name)
            with self.assertRaises(BoundaryError, msg=name):
                g2.classify_calibration_row(UCAL_SHA, first, value)
            out[name] = "EVIDENCE_PROBLEM"
        RESULTS["calibration_evidence_problems"] = out

    def test_roster_refusals(self):
        rows = cal_rows()
        histories = {row["run_id"]: hist(cal_ident(row), "pass") for row in rows}
        with self.assertRaises(BoundaryError):
            g2.classify_calibration(UCAL_SHA, rows, {k: v for k, v in list(histories.items())[:5]})
        with self.assertRaises(BoundaryError):
            g2.classify_calibration(UCAL_SHA, rows[:5], histories)
        with self.assertRaises(BoundaryError):
            g2.classify_calibration(UCAL_SHA, [dict(rows[0], learning_rate=1e-3)] + rows[1:], histories)
        with self.assertRaises(BoundaryError):
            g2.classify_calibration("F" * 64, rows, histories)
        result = g2.classify_calibration(UCAL_SHA, rows, histories)
        self.assertTrue(result["all_pass"] and result["u_inputs_ready"] and not result["stability_stop"])
        self.assertEqual(result["schema"], "skillformer_ucal_classes_v1")
        self.assertEqual(g2.DISCONNECT_EVIDENCE_KINDS, ())
        RESULTS["calibration_roster"] = "OK"


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    report = {"status": "PASS" if program.result.wasSuccessful() else "FAIL", "tests_run": program.result.testsRun,
              "failures": len(program.result.failures), "errors": len(program.result.errors),
              "skipped": len(program.result.skipped), "results": RESULTS}
    print(json.dumps(report, indent=1, sort_keys=True, default=str, ensure_ascii=False))
    sys.exit(0 if program.result.wasSuccessful() else 1)
