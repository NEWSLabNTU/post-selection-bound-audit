# -*- coding: utf-8 -*-
"""Server tests for e_attempt_schema_v1 (suite `eattempt`; package 1 round 2). Pure Python, CPU only.

Covers decision 3 / conflict C3 (one attempt record, one history), finding 7's explicit counts (reread count an int,
never bool; retry count derived; missing history refused), finding 7's re-verification of the failure projection,
C14 (no horizon, no zeroed_count), malformed evidence never passed on as gate input, NB(a) NOT_STARTED_PAUSED, the
lifecycle rule (fail-then-pass refused, OOM-then-OOM ends the history, paused-then-pass valid), combined case 7
(role/segment-qualified identities), decision 7 (one lock per row), C13 strict canonical bytes, and the amendment v6.1
calibration identity that never validates as E."""
from __future__ import annotations

import copy
import hashlib
import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s2_paths_v1  # noqa: E402,F401  (closure folders; pinned bytes checked)

import e_attempt_schema_v1 as sch  # noqa: E402
import e_roster_v1 as er  # noqa: E402
from formal_data_boundary_v3 import BoundaryError, canonical  # noqa: E402

RESULTS = {}
R, O, J = "raw_waypoint", "output_only_frozen_D", "joint_original"
U = 19200
PLAN_SHA = "e" * 64
UCAL_SHA = "f" * 64
LOCK = "d" * 64
OOM_TYPES = ["torch.OutOfMemoryError", "builtins.RuntimeError", "builtins.Exception", "builtins.BaseException"]
IO_TYPES = ["builtins.OSError", "builtins.Exception", "builtins.BaseException"]
RT_TYPES = ["builtins.RuntimeError", "builtins.Exception", "builtins.BaseException"]


def plan_row(segment, **want):
    branch = er.SEGMENT_BRANCH[segment]
    rows = [r for r in er.expected_rows(branch, segment, U) if all(r[k] == v for k, v in want.items())]
    assert len(rows) == 1, (segment, want, len(rows))
    row = rows[0]
    return {"run_id": "%s_x%d" % (segment.lower(), row["seed"]), "q": row["q"], "head": row["head"],
            "learning_rate": row["learning_rate"], "seed": row["seed"], "updates": row["updates"],
            "role": row["role"], "reference_run_id": None}


def ident(segment="Q1", **want):
    want = want or {"head": R, "seed": 1001}
    branch = er.SEGMENT_BRANCH[segment]
    return sch.history_identity(er.PLAN_SCHEMA_E, PLAN_SHA, segment, plan_row(segment, **want), er.ATTENTION[branch])


def cal_ident(head=R, seed=1001):
    row = [dict(r, run_id="ucal_%s_%d" % ("raw" if r["head"] == R else "out", r["seed"]))
           for r in er.calibration_rows() if r["head"] == head and r["seed"] == seed][0]
    return sch.history_identity(er.PLAN_SCHEMA_UCAL, UCAL_SHA, er.CALIBRATION_SEGMENT, row, "qk_rms")


def gate(updates, step0=10.0):
    step = updates // 20
    return {"step0_V0": step0, "validations": [{"update": step * k, "V0_ADE": 10.0 - 0.25 * k} for k in range(1, 21)],
            "completed_updates": updates, "rescaled_count": 0}


def other_failure(aid, types, error, kind):
    evidence = {"update": 12, "phase": "train", "check": types[0].rsplit(".", 1)[-1], "tensors": [],
                "exception_types": list(types), "raised_by_check": False}
    return {"record_sha256": "c" * 64, "attempt_id": aid, "failure_class": "OTHER", "failure_kind": kind,
            "error": error, "failure_evidence": evidence}


def numeric_failure(aid):
    return {"record_sha256": "c" * 64, "attempt_id": aid, "failure_class": "NUMERIC", "failure_kind": "nonfinite_loss",
            "error": "non-finite loss", "failure_evidence": {"update": 5, "phase": "train", "check": "loss_finite",
                                                              "tensors": [], "ended_by": "NumericFailure",
                                                              "loss": "nan"}}


def attempt(identity, n, kind="pass", lock=None, rereads=0):
    """kind: pass | oom | numeric | io | memlike | gpu | deadline | paused | unknown | awaiting | incomplete |
    transport1 | transport2 | failed_awaiting."""
    aid = "a%02d_%s" % (n, identity["run_id"])
    status1 = {"pass": "COMPLETE", "awaiting": "COMPLETE", "incomplete": "COMPLETE", "transport2": "COMPLETE",
               "gpu": "NOT_STARTED_GPU", "deadline": "NOT_STARTED_DEADLINE", "paused": "NOT_STARTED_PAUSED",
               "unknown": "UNKNOWN"}.get(kind, "FAILED")
    status2 = {"pass": "COMPLETE_ACCEPTED", "incomplete": "EVIDENCE_INCOMPLETE", "oom": "FAILED_ACCEPTED",
               "numeric": "FAILED_ACCEPTED", "io": "FAILED_ACCEPTED", "memlike": "FAILED_ACCEPTED"}.get(kind)
    failure = {"oom": lambda: other_failure(aid, OOM_TYPES, "CUDA out of memory. Tried to allocate 2.00 GiB",
                                            "gpu_out_of_memory"),
               "numeric": lambda: numeric_failure(aid),
               "io": lambda: other_failure(aid, IO_TYPES, "[Errno 28] No space left on device", "io_error"),
               "memlike": lambda: other_failure(aid, RT_TYPES, "CUDA error: out of memory", "other_exception")
               }.get(kind, lambda: None)()
    transport = kind in ("transport1", "transport2")
    return {"schema": sch.SCHEMA_ATTEMPT, "identity": copy.deepcopy(identity), "attempt_id": aid,
            "request_sha256": hashlib.sha256(aid.encode()).hexdigest(), "q_lock_sha256": lock,
            "transport_failed": transport,
            "stage1": None if kind == "transport1" else {"status": status1, "readback_entry": "rb_%02d" % n,
                                                          "summary_sha256": "a" * 64},
            "stage2": None if status2 is None else {"status": status2, "evidence_entry": "ev_%02d" % n,
                                                     "summary_sha256": "b" * 64, "evidence_rereads_used": rereads},
            "failure": failure, "gate_inputs": gate(identity["updates"]) if kind == "pass" else None}


def history(identity, records):
    return {"schema": sch.SCHEMA_HISTORY, "identity": copy.deepcopy(identity), "attempts": records}


class Attempt(unittest.TestCase):
    def test_valid_kinds_and_dispositions(self):
        identity = ident()
        table = {"pass": "CLOSED", "oom": "INFRA_OOM_EVIDENCE", "numeric": "CLOSED", "io": "CLOSED",
                 "memlike": "CLOSED", "gpu": "NEVER_STARTED", "deadline": "NEVER_STARTED", "paused": "NEVER_STARTED",
                 "unknown": "OPEN", "awaiting": "OPEN", "incomplete": "OPEN", "transport1": "OPEN",
                 "transport2": "OPEN", "failed_awaiting": "OPEN"}
        out = {}
        for n, (kind, want) in enumerate(table.items()):
            record = attempt(identity, n, kind)
            checked = sch.validate_attempt(record)
            self.assertEqual(checked, record)
            self.assertIsNot(checked, record)
            self.assertEqual(sch.attempt_disposition(record), want, kind)
            out[kind] = want
        self.assertEqual(sch.attempt_disposition(attempt(identity, 30, "incomplete", rereads=1)), "CLOSED")
        self.assertEqual(sch.memory_like_label(attempt(identity, 31, "memlike")), "cuda_error_out_of_memory")
        self.assertIsNone(sch.memory_like_label(attempt(identity, 32, "oom")))
        self.assertIsNone(sch.memory_like_label(attempt(identity, 33, "numeric")))
        self.assertTrue(issubclass(sch.AttemptSchemaError, BoundaryError))
        RESULTS["dispositions"] = out

    def test_refusals(self):
        identity = ident()
        cases = {}

        def mut(kind, fn, n=0, ident_=identity, lock=None):
            record = attempt(ident_, n, kind, lock=lock)
            fn(record)
            return record
        cases["reread_bool"] = mut("incomplete", lambda r: r["stage2"].update(evidence_rereads_used=True))
        cases["reread_false"] = mut("pass", lambda r: r["stage2"].update(evidence_rereads_used=False))
        cases["reread_float"] = mut("incomplete", lambda r: r["stage2"].update(evidence_rereads_used=0.0))
        cases["reread_missing"] = mut("incomplete", lambda r: r["stage2"].pop("evidence_rereads_used"))
        cases["reread_two"] = mut("incomplete", lambda r: r["stage2"].update(evidence_rereads_used=2))
        cases["reread_negative"] = mut("incomplete", lambda r: r["stage2"].update(evidence_rereads_used=-1))
        cases["gate_horizon_key"] = mut("pass", lambda r: r["gate_inputs"].update(horizon=U))
        cases["gate_zeroed_key"] = mut("pass", lambda r: r["gate_inputs"].update(zeroed_count=0))
        cases["gate_rescaled_bool"] = mut("pass", lambda r: r["gate_inputs"].update(rescaled_count=False))
        cases["gate_completed_short"] = mut("pass", lambda r: r["gate_inputs"].update(completed_updates=U - 1))
        cases["gate_19_points"] = mut("pass", lambda r: r["gate_inputs"]["validations"].pop())
        cases["gate_unordered"] = mut("pass", lambda r: r["gate_inputs"]["validations"].reverse())
        cases["gate_nan_v0"] = mut("pass", lambda r: r["gate_inputs"]["validations"][3].update(V0_ADE=float("nan")))
        cases["gate_int_v0"] = mut("pass", lambda r: r["gate_inputs"]["validations"][3].update(V0_ADE=5))
        cases["gate_negative_v0"] = mut("pass", lambda r: r["gate_inputs"]["validations"][3].update(V0_ADE=-0.5))
        cases["gate_step0_inf"] = mut("pass", lambda r: r["gate_inputs"].update(step0_V0=float("inf")))
        cases["gate_update_bool"] = mut("pass", lambda r: r["gate_inputs"]["validations"][0].update(update=True))
        cases["gate_missing_on_pass"] = mut("pass", lambda r: r.update(gate_inputs=None))
        cases["gate_on_failed"] = mut("oom", lambda r: r.update(gate_inputs=gate(U)))
        cases["gate_on_awaiting"] = mut("awaiting", lambda r: r.update(gate_inputs=gate(U)))
        cases["failure_missing"] = mut("oom", lambda r: r.update(failure=None))
        cases["failure_on_pass"] = mut("pass", lambda r: r.update(failure=numeric_failure(r["attempt_id"])))
        cases["failure_other_attempt"] = mut("oom", lambda r: r["failure"].update(attempt_id="a99_q1_x1001"))
        cases["oom_label_on_oserror"] = mut("io", lambda r: r["failure"].update(failure_kind="gpu_out_of_memory"))
        cases["oom_label_on_cuda_error"] = mut("memlike", lambda r: r["failure"].update(
            failure_kind="gpu_out_of_memory"))
        cases["numeric_labelled_other"] = mut("numeric", lambda r: r["failure"].update(failure_class="OTHER",
                                                                                         failure_kind="other_exception"))
        cases["failure_class_unknown"] = mut("oom", lambda r: r["failure"].update(failure_class="INFRA"))
        cases["failure_extra_key"] = mut("oom", lambda r: r["failure"].update(infra_retries_used=0))
        cases["record_class_label"] = mut("oom", lambda r: r.update({"class": "INFRA_RETRY_ONCE"}))
        cases["stage2_on_never_started"] = mut("paused", lambda r: r.update(stage2={
            "status": "EVIDENCE_INCOMPLETE", "evidence_entry": "ev", "summary_sha256": "b" * 64,
            "evidence_rereads_used": 0}))
        cases["failed_accepted_on_complete"] = mut("oom", lambda r: r["stage1"].update(status="COMPLETE"))
        cases["complete_accepted_on_failed"] = mut("pass", lambda r: r["stage1"].update(status="FAILED"))
        cases["stage2_on_unknown"] = mut("unknown", lambda r: r.update(stage2={
            "status": "COMPLETE_ACCEPTED", "evidence_entry": "ev", "summary_sha256": "b" * 64,
            "evidence_rereads_used": 0}, gate_inputs=gate(U)))
        cases["stage1_unknown_status"] = mut("pass", lambda r: r["stage1"].update(status="DONE"))
        cases["stage1_missing_without_transport"] = mut("pass", lambda r: r.update(stage1=None))
        cases["transport_with_stage2"] = mut("pass", lambda r: r.update(transport_failed=True))
        cases["transport_never_started"] = mut("paused", lambda r: r.update(transport_failed=True))
        cases["transport_int"] = mut("transport1", lambda r: r.update(transport_failed=1))
        cases["attempt_id_other_run"] = mut("pass", lambda r: r.update(attempt_id="a00_q1_x1002"))
        cases["attempt_id_spaces"] = mut("pass", lambda r: r.update(attempt_id=" a00_q1_x1001"))
        cases["request_sha_upper"] = mut("pass", lambda r: r.update(request_sha256="A" * 64))
        cases["summary_sha_short"] = mut("pass", lambda r: r["stage1"].update(summary_sha256="a" * 63))
        cases["entry_with_slash"] = mut("pass", lambda r: r["stage1"].update(readback_entry="../x"))
        cases["schema_other"] = mut("pass", lambda r: r.update(schema="skillformer_infra_retry_history_v1"))
        cases["lock_on_q1"] = mut("pass", lambda r: r.update(q_lock_sha256=LOCK))
        q2a = ident("Q2a", q="ego_map", head=R, seed=1001)
        cases["no_lock_on_q2a"] = mut("pass", lambda r: None, ident_=q2a)
        cases["bad_lock_on_q2a"] = mut("pass", lambda r: None, ident_=q2a, lock="D" * 64)
        cases["identity_not_roster"] = mut("pass", lambda r: r["identity"].update(learning_rate=3e-4))
        cases["identity_attention"] = mut("pass", lambda r: r["identity"].update(attention="standard"))
        cases["identity_seed_bool"] = mut("pass", lambda r: r["identity"].update(seed=True))
        cases["identity_plan_schema_v1"] = mut("pass", lambda r: r["identity"].update(
            plan_schema="skillformer_e_plan_v1"))
        cases["identity_extra_key"] = mut("pass", lambda r: r["identity"].update(reference_run_id=None))
        cases["identity_calibration_segment_as_e"] = mut("pass", lambda r: r["identity"].update(
            segment=er.CALIBRATION_SEGMENT))
        cal = cal_ident()
        cases["calibration_with_lock"] = mut("pass", lambda r: None, ident_=cal, lock=LOCK)
        cases["calibration_as_e_schema"] = mut("pass", lambda r: r["identity"].update(plan_schema=er.PLAN_SCHEMA_E),
                                               ident_=cal)
        cases["calibration_role_main"] = mut("pass", lambda r: r["identity"].update(role="main"), ident_=cal)
        cases["calibration_horizon_19200_gate"] = mut("pass", lambda r: r.update(gate_inputs=gate(U)), ident_=cal)
        cases["not_dict"] = "attempt"
        out = {}
        for name, record in cases.items():
            try:
                sch.validate_attempt(record)
            except sch.AttemptSchemaError:
                out[name] = "refused"
            except Exception as exc:  # noqa: BLE001 - a crash is a failure, not a refusal
                self.fail("%s raised %s instead of AttemptSchemaError" % (name, type(exc).__name__))
            else:
                self.fail("%s was accepted" % name)
        RESULTS["attempt_refusals"] = out

    def test_identities(self):
        out = {}
        q2a = ident("Q2a", q="ego_map", head=R, seed=1001)
        sch.validate_attempt(attempt(q2a, 0, "pass", lock=LOCK))
        edet = {role: ident("Edet_Qb", role=role) for role in er.EDET_ROLES}
        self.assertEqual(len({sch.identity_sha256(i) for i in edet.values()}), 3)
        sch.validate_attempt(attempt(edet["edet_solo"], 0, "pass", lock=LOCK))
        self.assertEqual(edet["edet_solo"]["updates"], 960)
        qa_joint = ident("Q2a", q="full", head=J)
        qb_joint = ident("Q2b", q="full", head=J)
        self.assertNotEqual(sch.identity_sha256(qa_joint), sch.identity_sha256(qb_joint))
        cal = cal_ident(O, 1003)
        record = attempt(cal, 0, "pass")
        self.assertEqual(record["gate_inputs"]["validations"][0]["update"], 1920)
        sch.validate_attempt(record)
        l_edet = ident("Edet", role="edet_pair_a")
        self.assertEqual(l_edet["attention"], "standard")
        sch.validate_attempt(attempt(l_edet, 0, "pass"))
        with self.assertRaises(sch.AttemptSchemaError):
            sch.history_identity(er.PLAN_SCHEMA_E, PLAN_SHA, "Q1", {"run_id": "q1_x"}, "qk_rms")
        with self.assertRaises(sch.AttemptSchemaError):
            sch.history_identity(er.PLAN_SCHEMA_E, PLAN_SHA, "Q1", None, "qk_rms")
        out["edet_roles_distinct"] = 3
        out["q2_joint_distinct_by_segment"] = True
        RESULTS["identities"] = out


class History(unittest.TestCase):
    def check(self, identity, kinds, limit=1, lock=None):
        records = [attempt(identity, n, kind, lock=lock) for n, kind in enumerate(kinds)]
        return sch.validate_history(history(identity, records), identity, retry_limit=limit)

    def test_valid_histories(self):
        identity = ident()
        out = {}
        for kinds, retries, eligible in (([], 0, True), (["gpu"], 0, True), (["oom"], 0, True),
                                         (["oom", "pass"], 1, False), (["paused", "pass"], 0, False),
                                         (["deadline", "gpu", "oom"], 0, True), (["oom", "oom"], 1, False),
                                         (["paused", "oom", "paused"], 1, True), (["oom", "unknown"], 1, False),
                                         (["oom", "awaiting"], 1, False), (["pass"], 0, False),
                                         (["numeric"], 0, False), (["memlike"], 0, False), (["io"], 0, False)):
            self.check(identity, kinds)
            h = history(identity, [attempt(identity, n, k) for n, k in enumerate(kinds)])
            self.assertEqual(sch.retries_before_last(h, identity, retry_limit=1), retries, kinds)
            self.assertEqual(sch.requeue_eligible(h, identity, retry_limit=1), eligible, kinds)
            last = sch.last_attempt(h, identity, retry_limit=1)
            self.assertEqual(last is None, not kinds)
            out["+".join(kinds) or "empty"] = {"retries": retries, "requeue": eligible}
        self.assertFalse(sch.requeue_eligible(history(identity, [attempt(identity, 0, "oom")]), identity,
                                              retry_limit=0))
        RESULTS["valid_histories"] = out

    def test_refused_histories(self):
        identity = ident()
        other = ident(head=O, seed=1002)
        cases = {
            "fail_then_pass": (["numeric", "pass"], 1),
            "pass_then_pass": (["pass", "pass"], 1),
            "unknown_then_pass": (["unknown", "pass"], 1),
            "transport_then_pass": (["transport1", "pass"], 1),
            "awaiting_then_pass": (["awaiting", "pass"], 1),
            "incomplete_then_pass": (["incomplete", "pass"], 1),
            "io_then_pass": (["io", "pass"], 1),
            "memlike_then_pass": (["memlike", "pass"], 1),
            "oom_oom_pass": (["oom", "oom", "pass"], 1),
            "oom_then_pass_limit_0": (["oom", "pass"], 0)}
        out = {}
        for name, (kinds, limit) in cases.items():
            with self.assertRaises(sch.AttemptSchemaError, msg=name):
                self.check(identity, kinds, limit)
            out[name] = "refused"
        good = [attempt(identity, 0, "gpu"), attempt(identity, 1, "pass")]
        structural = {
            "none": None,
            "legacy_schema": {"schema": "skillformer_infra_retry_history_v1", "identity": identity,
                              "prior_attempts": []},
            "extra_key": dict(history(identity, good), infra_retries_used=0),
            "attempts_not_list": history(identity, {"0": good[0]}),
            "identity_other_row": history(other, [attempt(other, 0, "pass")]),
            "attempt_of_other_row": history(identity, [attempt(other, 0, "gpu"), good[1]]),
            "duplicate_attempt_id": history(identity, [good[0], dict(copy.deepcopy(good[0]))]),
            "duplicate_request": history(identity, [good[0], dict(copy.deepcopy(good[1]),
                                                                  request_sha256=good[0]["request_sha256"])]),
            "too_many": history(identity, [attempt(identity, n, "gpu") for n in range(sch.MAX_ATTEMPTS + 1)])}
        for name, h in structural.items():
            with self.assertRaises(sch.AttemptSchemaError, msg=name):
                sch.validate_history(h, identity, retry_limit=1)
            out[name] = "refused"
        for name, limit in (("limit_bool", True), ("limit_none", None), ("limit_negative", -1), ("limit_float", 1.0)):
            with self.assertRaises(sch.AttemptSchemaError, msg=name):
                sch.validate_history(history(identity, good), identity, retry_limit=limit)
            out[name] = "refused"
        with self.assertRaises(sch.AttemptSchemaError):
            sch.validate_history(history(identity, good), None, retry_limit=1)
        with self.assertRaises(TypeError):
            sch.validate_history(history(identity, good), identity)  # retry_limit is a required keyword
        q2b = ident("Q2b", q="ego_only", head=O, seed=1002)
        locks = history(q2b, [attempt(q2b, 0, "paused", lock=LOCK), attempt(q2b, 1, "pass", lock="9" * 64)])
        with self.assertRaises(sch.AttemptSchemaError):
            sch.validate_history(locks, q2b, retry_limit=1)
        sch.validate_history(history(q2b, [attempt(q2b, 0, "paused", lock=LOCK), attempt(q2b, 1, "pass", lock=LOCK)]),
                             q2b, retry_limit=1)
        pair_a, solo = ident("Edet_Qa", role="edet_pair_a"), ident("Edet_Qa", role="edet_solo")
        mixed = history(pair_a, [attempt(solo, 0, "oom", lock=LOCK)])
        with self.assertRaises(sch.AttemptSchemaError):
            sch.validate_history(mixed, pair_a, retry_limit=1)
        out["lock_drift"] = out["edet_role_collision"] = "refused"
        RESULTS["refused_histories"] = out


class Serialized(unittest.TestCase):
    def test_strict_bytes(self):
        identity = ident()
        h = history(identity, [attempt(identity, 0, "oom"), attempt(identity, 1, "pass")])
        raw = sch.dumps(h)
        self.assertEqual(raw, canonical(h))
        self.assertEqual(sch.load_history(raw, identity, retry_limit=1)["attempts"][1]["stage1"]["status"], "COMPLETE")
        record = attempt(identity, 2, "numeric")
        self.assertEqual(sch.load_attempt(sch.dumps(record)), record)
        bad = {
            "indented": json.dumps(h, indent=1, sort_keys=True).encode("utf-8"),
            "no_newline": raw[:-1],
            "duplicate_key": b'{"a":1,"a":2}\n',
            "nan_token": b'{"a":NaN}\n',
            "infinity_token": b'{"a":-Infinity}\n',
            "overflow": b'{"a":1e999}\n',
            "not_utf8": b'\xff\xfe\n',
            "not_bytes": "{}\n"}
        out = {}
        for name, data in bad.items():
            with self.assertRaises(sch.AttemptSchemaError, msg=name):
                sch.strict_loads(data)
            out[name] = "refused"
        with self.assertRaises(sch.AttemptSchemaError):
            sch.load_history(raw.replace(b'"FAILED_ACCEPTED"', b'"FAILED_ACCEPTED","status":"COMPLETE_ACCEPTED"', 1),
                             identity, retry_limit=1)
        RESULTS["strict_bytes"] = out


if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    report = {"status": "PASS" if program.result.wasSuccessful() else "FAIL", "tests_run": program.result.testsRun,
              "failures": len(program.result.failures), "errors": len(program.result.errors), "results": RESULTS}
    print(json.dumps(report, indent=1, sort_keys=True, default=str, ensure_ascii=False))
    sys.exit(0 if program.result.wasSuccessful() else 1)
