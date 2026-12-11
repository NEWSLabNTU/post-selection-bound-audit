# -*- coding: utf-8 -*-
"""E-det triple state: may E stage 2 proceed past E-det? (package 2b; PACKAGE2B_DESIGN_ADDENDUM_V3.md section 5,
design PASS CODEX_REVIEW_ATTEMPT20; carry-forward P2B_DESIGN_CARRY_FORWARD_V1 items 1-2).

Progression is separate from concurrency: this module decides COMPLETE_VALID / PENDING / INCOMPLETE; edet_report_v3
decides the lane count (release 1 or 2) and only for a COMPLETE_VALID triple. Release 1 never means permission.

Rows are recomputed with eng_gates_v3.classify_segment on the locked path's E-det segment (Edet_Qa for Q-a, Edet_Qb
for Q-b) from the ledger histories and tier-B rulings.
- Evidence closeouts (wait; they complete evidence of an attempt that already ran): TRANSPORT_REREAD,
  AWAITING_EVIDENCE_READBACK, EVIDENCE_INCOMPLETE with its reread unused, UNKNOWN_CONFIRM_FIRST.
- Pair members (edet_pair_a, edet_pair_b), one unit (check_edet_batch: the pair together at max_parallel 2; decision 13):
  - both never trained, each evidenced as never started (every attempt a NEVER_STARTED stage-1 record, or no attempt
    yet) -> the pair may be (re)queued together: PENDING. Never inferred from absent evidence, from UNKNOWN, or from a
    latest status that follows an earlier training attempt (carry-forward item 1);
  - otherwise any pair member whose last training attempt did not complete -> INCOMPLETE, whatever its class
    (NUMERIC, gates, closed stop, tier-A OOM INFRA_RETRY_ONCE, tier-B awaiting or ruled, never started while its
    partner trained). Row classes and retry eligibility are reported unchanged; recovery is decision 13's new identity,
    outside 2b. Both members failing with retry-eligible OOM is INCOMPLETE too (carry-forward item 2).
- The solo member (edet_solo; decision 13 names only pair members; the solo batch is the solo run alone at
  max_parallel 1): NOT_STARTED -> PENDING (requeue alone); INFRA_RETRY_ONCE -> PENDING (retry alone, registered single
  retry); tier-B awaiting a ruling -> PENDING; NUMERIC, gates, any closed stop (INFRA_RETRY_SPENT, NOT_OOM, ...),
  evidence incomplete after its reread -> INCOMPLETE.
- COMPLETE_VALID: all three ACCEPTED_PASS and the report (edet_report_v3, same plan and segment) has reproducibility
  other than "not_established". A missing report keeps the state PENDING; an invalid report is INCOMPLETE.
Pure; no I/O except this file's own SHA.
"""
from __future__ import annotations

import hashlib
from pathlib import Path

import e_attempt_schema_v2 as sch
import e_roster_v2 as roster
import edet_report_v3 as report_tool
import eng_gates_v3 as gates
from formal_data_boundary_v3 import BoundaryError, canonical, digest

SCHEMA = "skillformer_edet_triple_state_v1"
EVIDENCE_CLOSEOUT = ("TRANSPORT_REREAD", "AWAITING_EVIDENCE_READBACK", "EVIDENCE_INCOMPLETE", "UNKNOWN_CONFIRM_FIRST")
EDET_FOR_LOCK = {"Q-a": "Edet_Qa", "Q-b": "Edet_Qb"}
PAIR = ("edet_pair_a", "edet_pair_b")
SOLO = "edet_solo"


class TripleStateError(BoundaryError):
    pass


def _require(ok, message):
    if not ok:
        raise TripleStateError(message)


def _never_trained(history):
    """True when no attempt of the row ever started training: every attempt is an evidenced NEVER_STARTED stage-1
    record (or there is no attempt yet). A transport-failed or UNKNOWN attempt is not evidence of never starting."""
    for attempt in history["attempts"]:
        stage1 = attempt.get("stage1")
        if attempt.get("transport_failed") or stage1 is None or stage1.get("status") not in gates.NEVER_STARTED:
            return False
    return True


def _evidence_pending(out):
    return out["class"] in EVIDENCE_CLOSEOUT and out["closeout"] == "PENDING"


def triple_state(plan_raw, plan_sha256, approval, lock_raw, histories, rulings=None, report=None):
    """Returns the canonical bytes and the record of the triple state. `lock_raw` is the registered, verified lock's
    bytes (its decision picks the E-det segment). `report` is edet_report_v3's report dict or None."""
    _require(isinstance(lock_raw, (bytes, bytearray)), "the lock is not bytes")
    lock_record = sch.strict_loads(bytes(lock_raw))
    _require(isinstance(lock_record, dict) and lock_record.get("decision") in EDET_FOR_LOCK
             and lock_record.get("e_plan_sha256") == plan_sha256, "no decided lock of this plan")
    segment = EDET_FOR_LOCK[lock_record["decision"]]
    result = gates.classify_segment(plan_raw, plan_sha256, approval, segment, histories, rulings)
    runs = result["runs"]
    roles = {out["role"]: run_id for run_id, out in runs.items()}
    _require(sorted(roles) == sorted(PAIR + (SOLO,)) and len(runs) == 3, "the E-det segment is not the three roles")
    rows, reasons = {}, []
    incomplete = pending = False
    pair_never = all(_never_trained(histories[roles[role]]) and runs[roles[role]]["class"] == "NOT_STARTED"
                     for role in PAIR)
    for role in PAIR + (SOLO,):
        run_id = roles[role]
        out = runs[run_id]
        klass = out["class"]
        if klass == "ACCEPTED_PASS":
            verdict = "PASS"
        elif _evidence_pending(out):
            verdict = "PENDING_EVIDENCE"
        elif role in PAIR:
            if klass == "NOT_STARTED" and pair_never:
                verdict = "PENDING_PAIR_REQUEUE"
            else:
                verdict = "INCOMPLETE"
                reasons.append("%s (%s): %s%s - the pair cannot be repaired under its identity (decision 13)"
                               % (run_id, role, klass, "" if out["stop_reason"] is None else "/" + out["stop_reason"]))
        else:
            if klass in ("NOT_STARTED", "INFRA_RETRY_ONCE") or (
                    klass == "OTHER_STOP_REPORT" and out["stop_reason"] == "MEMORY_LIKE_USER_RULING"):
                verdict = "PENDING_SOLO_RECOVERY"
            else:
                verdict = "INCOMPLETE"
                reasons.append("%s (solo): %s%s" % (run_id, klass, "" if out["stop_reason"] is None
                                                    else "/" + out["stop_reason"]))
        incomplete = incomplete or verdict == "INCOMPLETE"
        pending = pending or verdict.startswith("PENDING")
        rows[run_id] = {"role": role, "class": klass, "closeout": out["closeout"], "stop_reason": out["stop_reason"],
                        "retries_used": out["retries_used"], "never_trained": _never_trained(histories[run_id]),
                        "verdict": verdict, "history_sha256": digest(canonical(histories[run_id]))}
    report_sha = release = None
    if incomplete:
        state = "INCOMPLETE"
    elif pending:
        state = "PENDING"
    elif report is None:
        state = "PENDING"
        reasons.append("all three rows passed; the determinism report is not computed yet")
    else:
        _require(isinstance(report, dict) and report.get("schema") == report_tool.SCHEMA
                 and report.get("plan_sha256") == plan_sha256, "the report belongs to another plan or version")
        report_sha = digest(canonical(report))
        if report.get("segment") != segment or report.get("reproducibility") == "not_established":
            state = "INCOMPLETE"
            reasons.append("the determinism report evidence does not validate: %s" % report.get("reasons"))
        else:
            _require(report.get("release") in (1, 2), "the report release is not 1 or 2")
            state, release = "COMPLETE_VALID", report["release"]
    record = {"schema": SCHEMA, "e_plan_sha256": plan_sha256, "segment": segment,
              "lock_sha256": digest(bytes(lock_raw)),
              "state": state, "release": release, "report_sha256": report_sha, "rows": rows, "reasons": reasons,
              "tool_sha256": hashlib.sha256(Path(__file__).resolve().read_bytes()).hexdigest()}
    return canonical(record), record


def admits_q2(state_record, plan_sha256, lock_sha256, max_parallel):
    """Q2 admission: a COMPLETE_VALID state of this plan and lock; max_parallel 1, or 2 only with release 2."""
    _require(isinstance(state_record, dict) and state_record.get("schema") == SCHEMA
             and state_record.get("e_plan_sha256") == plan_sha256 and state_record.get("lock_sha256") == lock_sha256,
             "the triple state belongs to another plan or lock")
    _require(state_record["state"] == "COMPLETE_VALID",
             "E-det is %s: no Q2 batch at any lane count" % state_record["state"])
    _require(type(max_parallel) is int and max_parallel in (1, 2), "max_parallel is 1 or 2")
    _require(max_parallel == 1 or state_record["release"] == 2, "two lanes need an E-det release of 2")
    return True
