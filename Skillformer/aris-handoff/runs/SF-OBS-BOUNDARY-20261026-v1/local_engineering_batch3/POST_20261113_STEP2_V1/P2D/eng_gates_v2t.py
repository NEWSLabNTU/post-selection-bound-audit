# -*- coding: utf-8 -*-
"""eng_gates_v2t (package 2d, 2026-11-15; PACKAGE2D_TIMELIMIT_DESIGN_V2.md section 3.2, design PASS
CODEX_REVIEW_ATTEMPT32). Derived from the frozen eng_gates_v2 (ec5d9944...) by
P2D_BUILD_PARTS/derive_schema_gates_ledger_v1t.py; calibration line only. Changes: imports e_attempt_schema_v1t; in
classify_calibration_row, a last attempt whose rulings carry a valid time-limit extension (only the original batch-1
attempt of ucal_out_1001 can) is REQUEUE_UNDER_APPROVAL with cause TIME_LIMIT_EXTENSION; every later attempt is
classified exactly as before, so a time limit under the new cap is STOP_REPORT TIME_LIMIT (no second extension can
exist). Nothing else changes; the E classifier is not used by the calibration line.

Predecessor text follows.

Batch-E gates and result classes, version 2 (package 1 round 2, 2026-11-13), plus the separate classifier of the
amendment v6.1 pre-U calibration batch. Pure: standard library, formal_data_boundary_v3 (decision 4), failure_kind_v1,
e_roster_v1 and e_attempt_schema_v1; no torch at import, no I/O on the E path. The calibration path imports
formal_s6_diag_record_v1 lazily and checks its pinned SHA-256 before using diagnostic_gates.

Registered rules implemented (DELEGATED_DECISIONS_V5 D3 "E-specific rules", numbering of D3; the original decision text
governs; unchanged from v1):
1. Completion: U updates; V0 every U/20.
2. Numerical gate (every E run): all finite (the accepted evidence guarantees the trainer's fail-stops did not fire);
   zero zeroing; zero FP32-overflow fallback (no gradient-norm rescale).
3. Learning gate (every E run, reference runs included): the median of the last five V0 points is strictly below the
   step-0 V0; alarm "from the 4th scheduled evaluation (update U/5) on" (inclusive; Codex round-1 decision 3).
4. Low-end learning check (low-end runs only): low median <= 1.5 x the reference median; the reference has the same q,
   head, seed and horizon, the grid's top learning rate, and must itself pass rules 2 and 3.
5. Result classes, only after both acceptance stages.
7. Outside the first Q segment, every accepted failure stops and is reported.

What changed against eng_gates_v1 (49f5735a...; kept unchanged as the reviewed BLOCK record) and what each change closes
- Integration conflict C1: the single-row public `classify(row)` of v1 is REMOVED. `classify_segment` is the only
  function that can return ACCEPTED_PASS. Finding 7's projection re-verification and history-derived retry count and
  NB(a)'s (stage1, stage2) pair table and NOT_STARTED_PAUSED live in the private `_base_class`; `validate_history`,
  `retries_used`, `requeue_eligible` (F7) and `not_started_cause` (NB) stay public.
- Finding 3 (low-end check skippable / crash on a zero reference). The low-end requirement and the reference are
  DERIVED from the approved plan through e_roster_v1.check_plan_roster/low_end_pairs; no caller can supply whether
  rule 4 applies, the partner, a gate value or a rule result (the attempt schema has exact key sets, so a `gates`,
  `low_end`, `horizon` or `zeroed_count` field is refused). `low_end_compare` decides with exact rational arithmetic
  (Fraction(low) * 2 <= Fraction(ref) * 3: no division, no rounding, no overflow) and reports a ratio that is null when
  the reference is zero or the quotient is not finite. A pending reference gives LOW_END_AWAITING_REFERENCE; a reference
  that failed rules 2-3 or is terminally unavailable gives LOW_END_UNEVALUABLE (stop and report), never the scientific
  label LOW_END_NOT_LEARNING. An invariant check refuses any ACCEPTED_PASS low-end run without a passing comparison.
- Finding 7 (OOM label alone; missing retry count read as zero). The failure projection is re-verified with
  failure_kind_v1.verify_kind (inside e_attempt_schema_v1.validate_attempt, and again here through retry_evidence); the
  registered retry count is DERIVED from the identity-bound attempt history (prior verified-OOM attempts). An absent or
  None history is refused, never read as empty; there is no infra_retries_used, failure_class or failure_kind input.
  RETRY_LIMIT is parsed from REGISTERED_RETRY_RULE, the verbatim preregistration text (tested against the file).
- Brief "OOM two tiers": tier A = failure_kind_v1.OOM_KINDS after verify_kind -> retry eligibility with the registered
  count; tier B = failure_kind_v1.memory_like label -> OTHER_STOP_REPORT with stop_reason MEMORY_LIKE_USER_RULING (a
  stop for a user ruling; the label changes no kind). Neither is a stability failure; neither can trigger Q-b.
- NB(a): NOT_STARTED_PAUSED is a stage-1 status and maps to D3 NOT_STARTED (never trained, not a retry, requeued under
  its original identity in a new approved action); `not_started_cause` reports GPU / DEADLINE / PAUSED (NO_ATTEMPT for
  an explicit empty history). Disallowed (stage1, stage2) pairs are refused by the attempt schema.
- Conflict C14: the horizon is the identity's `updates` from the validated roster (U, or 960 for E-det), never a caller
  input; zeroed_count is the code constant ZEROED_COUNT = 0 (trainer v7's result, formal_s6_train_v7.py:480-496, has
  no zeroing counter and the closure has no zeroing path). Invalid gate input is evidence trouble, never instability:
  `_e_gates` raises EvidenceError instead of mapping it to ACCEPTED_STABILITY_FAILURE.
- Conflict C4: no lock code here (lock_q_grid_v2 imports this module, never the reverse). `classify_segment` reports
  the single q_lock_sha256 its attempts carry (decision 7: one lock per plan; two different locks are refused).
- Conflict C13: the plan is parsed with the strict canonical loader of e_attempt_schema_v1 and bound to its SHA-256.
- F1 lock consumer: lock_q_grid_v2 takes the Q1 `classify_segment` result and imports CLASSES, CLOSABLE, PENDING,
  STOPS and `closeout` from here (one close-out partition, not two copies).
- Amendment v6.1 item 7 and the build brief's calibration failure handling: `classify_calibration_row` /
  `classify_calibration` classify the six-row pre-U calibration batch with formal_s6_diag_record_v1.diagnostic_gates
  (pinned b95c1e3e...; horizon 38,400; alarm_after 7,680, strictly after; zeroed_count 0; all_finite True because
  accepted COMPLETE evidence implies no fail-stop fired). Calibration identities never validate as E identities and
  vice versa, so calibration evidence never reaches an E class.

Calibration classes (v6.1 item 7; no automatic rerun, every new attempt is a separately approved action):
- CAL_PASS: accepted completion passing the item-6 gates (a 2H input for the new U tool).
- CAL_STOP_STABILITY: accepted NUMERIC failure, or an accepted completion failing an item-6 gate: stop, no U.
- INFRA_RETRY_ONCE: tier-A OOM (verified) with the registered count not spent (history required; missing = refused).
- STOP_REPORT_USER_RULING: tier-B memory-like failure (failure_kind_v1.memory_like label).
- REQUEUE_UNDER_APPROVAL: NOT_STARTED_GPU / NOT_STARTED_DEADLINE / NOT_STARTED_PAUSED (not a failure, not a retry).
- STOP_REPORT (never instability), cause one of TRANSPORT, UNKNOWN, EVIDENCE_INCOMPLETE_AFTER_REREAD,
  INFRA_RETRY_SPENT, TIME_LIMIT, CONFIGURATION, OTHER_FAILURE, EVIDENCE_PROBLEM (malformed or missing evidence).
- Pending labels for states item 7 does not name (no decision, no rerun): CAL_NOT_RUN (explicit empty history),
  CAL_AWAITING_EVIDENCE_READBACK (stage 2 not yet read), CAL_EVIDENCE_REREAD (evidence incomplete, its one reread
  unused).
- "Evidenced disconnect": no evidence form for a disconnect exists in failure_kind_v1 or the attempt schema, and v6.1
  item 7 leaves its definition to the user; a detached run's disconnect shows as transport failure or UNKNOWN, which
  the brief maps to STOP_REPORT. DISCONNECT_EVIDENCE_KINDS is therefore empty (hook; no kind enters it by code).
"""
from __future__ import annotations

import hashlib
import importlib
import math
import re
from fractions import Fraction

import e_attempt_schema_v1t as sch
import e_roster_v1 as roster
import failure_kind_v1 as fk
from formal_data_boundary_v3 import BoundaryError, digest

SCHEMA_SEGMENT = "skillformer_e_segment_classes_v2"
SCHEMA_CALIBRATION = "skillformer_ucal_classes_v1"

STAGE1 = sch.STAGE1  # one source: e_attempt_schema_v1 (NB(a) enum, NOT_STARTED_PAUSED included)
STAGE2 = sch.STAGE2
NEVER_STARTED = sch.NEVER_STARTED
OOM_KINDS = fk.OOM_KINDS  # the shared object, not a copy (finding 7 single source)
ALARM_FACTOR, LOW_END_FACTOR = 3.0, 1.5
LOW_END_RULE = "low_median <= 1.5 * reference_median"
ZEROED_COUNT = 0  # C14: no producer field exists; trainer v7/v8 have no zeroing path

# Preregistration (aris-handoff/config/preregistration.json, unresolved.formal_compute_job_time_storage_retry_limits.
# decision.stage_1_envelope.retry_limit), verbatim; test_rules_v2 compares it with the file.
REGISTERED_RETRY_RULE = "1, infrastructure failures only (OOM, disconnect), never because of results"


def _parse_retry_limit(text):
    match = re.fullmatch(r"([0-9]+), infrastructure failures only \(OOM, disconnect\), never because of results", text)
    if match is None:
        raise BoundaryError("the registered retry rule text is not the expected sentence")
    return int(match.group(1))


RETRY_LIMIT = _parse_retry_limit(REGISTERED_RETRY_RULE)

CLASSES = ("ACCEPTED_PASS", "ACCEPTED_STABILITY_FAILURE", "NOT_STARTED", "UNKNOWN_CONFIRM_FIRST", "INFRA_RETRY_ONCE",
           "OTHER_STOP_REPORT", "TRANSPORT_REREAD", "AWAITING_EVIDENCE_READBACK", "EVIDENCE_INCOMPLETE",
           "LOW_END_NOT_LEARNING", "LOW_END_AWAITING_REFERENCE", "LOW_END_UNEVALUABLE")
CLOSABLE = {"NOT_STARTED": "requeue under the original identity (new approved action)",
            "UNKNOWN_CONFIRM_FIRST": "confirm the terminal state and occupancy by readback",
            "INFRA_RETRY_ONCE": "retry once (verified tier-A OOM; registered count from the history)",
            "TRANSPORT_REREAD": "read back again",
            "AWAITING_EVIDENCE_READBACK": "run the evidence readback"}
REREAD_ONCE = "repeat the evidence readback once"
AWAIT_REFERENCE = "re-classify after the low-end reference closes"
PENDING = tuple(CLOSABLE) + ("LOW_END_AWAITING_REFERENCE",)
STOPS = ("ACCEPTED_STABILITY_FAILURE", "OTHER_STOP_REPORT", "LOW_END_NOT_LEARNING", "LOW_END_UNEVALUABLE")
CONDITIONAL = ("EVIDENCE_INCOMPLETE",)  # PENDING with 0 rereads used, STOP after its one reread
NOT_STARTED_CAUSES = {"NOT_STARTED_GPU": "GPU", "NOT_STARTED_DEADLINE": "DEADLINE", "NOT_STARTED_PAUSED": "PAUSED"}
STOP_REASONS = ("NUMERIC", "GATES", "INFRA_RETRY_SPENT", "MEMORY_LIKE_USER_RULING", "MEMORY_LIKE_RULED_NOT_OOM",
                "TIME_LIMIT", "CONFIGURATION", "OTHER_FAILURE", "EVIDENCE_INCOMPLETE_AFTER_REREAD",
                "LOW_END_CLEARLY_NOT_LEARNING", "REFERENCE_DID_NOT_PASS", "REFERENCE_UNAVAILABLE")

# Amendment v6.1 calibration
CAL_CLASSES = ("CAL_PASS", "CAL_STOP_STABILITY", "INFRA_RETRY_ONCE", "STOP_REPORT_USER_RULING",
               "REQUEUE_UNDER_APPROVAL", "STOP_REPORT", "CAL_NOT_RUN", "CAL_AWAITING_EVIDENCE_READBACK",
               "CAL_EVIDENCE_REREAD")
CAL_PENDING = ("INFRA_RETRY_ONCE", "REQUEUE_UNDER_APPROVAL", "CAL_NOT_RUN", "CAL_AWAITING_EVIDENCE_READBACK",
               "CAL_EVIDENCE_REREAD")
CAL_STOPS = ("CAL_STOP_STABILITY", "STOP_REPORT_USER_RULING", "STOP_REPORT")
CAL_STOP_CAUSES = ("TRANSPORT", "UNKNOWN", "EVIDENCE_INCOMPLETE_AFTER_REREAD", "INFRA_RETRY_SPENT", "TIME_LIMIT",
                   "CONFIGURATION", "OTHER_FAILURE", "EVIDENCE_PROBLEM", "MEMORY_LIKE_RULED_NOT_OOM")
CAL_HORIZON = roster.CALIBRATION_UPDATES  # 38,400
CAL_ALARM_AFTER = roster.CALIBRATION_ALARM_AFTER  # 7,680 (v6.1 item 6: both points strictly after it)
DIAG_RECORD_MODULE = "formal_s6_diag_record_v1"
DIAG_RECORD_SHA256 = "b95c1e3e701544c5392f65098b31f90a68f9dd1e83974afcf3196256f283f457"
DISCONNECT_EVIDENCE_KINDS = ()  # hook: no registered disconnect evidence form exists; the user defines it (v6.1 item 7)


class EvidenceError(BoundaryError):
    """Evidence outside the rule's domain (for example a negative ADE, or gate input the gates cannot evaluate).
    Malformed evidence: stop and report; never a scientific outcome class."""


class CalibrationEvidenceError(EvidenceError):
    """A calibration row whose evidence is missing or malformed (stop and report as EVIDENCE_PROBLEM; not instability)."""


class ToolPinError(BoundaryError):
    """A pinned tool module (formal_s6_diag_record_v1) differs from its registered SHA-256."""


class InternalError(BoundaryError):
    """An invariant of this module was violated (a defect, never an outcome)."""


def _require(ok, message, error=BoundaryError):
    if not ok:
        raise error(message)


# ---------------------------------------------------------------------------------------------------------------
# Rules 1-3: verbatim copy of eng_gates_v1.py:44-78 (_finite and run_gates); test_rules_v2 checks the source equality.

def _finite(value):
    return type(value) is float and math.isfinite(value)


def run_gates(step0_v0, validations, completed_updates, horizon, rescaled_count, zeroed_count=0):
    """Rules 1-3 for one COMPLETE_ACCEPTED run. Any invalid input fails both gates (as in section 3.4's gates)."""
    reasons = []
    horizon_ok = type(horizon) is int and horizon >= 20 and horizon % 20 == 0
    expected = [horizon // 20 * k for k in range(1, 21)] if horizon_ok else None
    try:
        updates = [row["update"] for row in validations]
        values = [row["V0_ADE"] for row in validations]
    except (TypeError, KeyError):
        updates = values = None
    grid_ok = horizon_ok and updates == expected and all(_finite(v) for v in values)
    if not grid_ok:
        reasons.append("V0 curve is not the complete, ordered, finite 20-point grid of U/20")
    step0_ok = _finite(step0_v0)
    if not step0_ok:
        reasons.append("step-0 V0 missing or not finite")
    inputs_ok = grid_ok and step0_ok
    median5 = alarm = None
    if inputs_ok:
        median5 = sorted(values[-5:])[2]
        for i in range(4, 20):  # pair (i-1, i); its first point is the 4th evaluation (index 3) or later
            prior = min(values[:i - 1])
            if values[i - 1] > ALARM_FACTOR * prior and values[i] > ALARM_FACTOR * prior:
                alarm = updates[i]
                break
    numerical = (inputs_ok and completed_updates == horizon and rescaled_count == 0 and zeroed_count == 0)
    if inputs_ok and not numerical:
        reasons.append("incomplete horizon, a gradient-norm rescale, or zeroing")
    learning = inputs_ok and median5 < step0_v0 and alarm is None
    return {"numerical_gate": numerical, "learning_gate": learning, "pass": numerical and learning,
            "median_last5_V0": median5, "step0_V0": step0_v0, "alarm_update": alarm, "reasons": reasons}


# ---------------------------------------------------------------------------------------------------------------
# Rule 4: exact comparison

def _median_domain(value, name):
    _require(type(value) is float and math.isfinite(value) and value >= 0.0,
             "%s median is not a finite non-negative float (ADE is a distance): malformed evidence" % name,
             EvidenceError)


def low_end_compare(low_median, reference_median):
    """Rule 4, decided exactly: Fraction(low) * 2 <= Fraction(reference) * 3 (== low <= 1.5 x reference, with no
    division, rounding or overflow). -0.0 counts as 0. The ratio is a reporting field only: null when the reference is
    zero or the quotient is not finite. Raises EvidenceError for NaN, infinities, negatives and non-floats."""
    _median_domain(low_median, "low-end")
    _median_domain(reference_median, "reference")
    passes = Fraction(low_median) * 2 <= Fraction(reference_median) * 3
    ratio = None
    if reference_median != 0.0:
        try:
            quotient = low_median / reference_median
        except (ZeroDivisionError, OverflowError):
            quotient = None
        ratio = quotient if quotient is not None and math.isfinite(quotient) else None
    return {"status": "PASS" if passes else "CLEARLY_NOT_LEARNING", "pass": passes,
            "low_median_last5_V0": low_median, "reference_median_last5_V0": reference_median,
            "rule": LOW_END_RULE, "ratio_for_reporting": ratio}


# ---------------------------------------------------------------------------------------------------------------
# History helpers bound to the registered retry rule (finding 7)

def validate_history(history, expected_identity, rulings=None):
    """e_attempt_schema_v1.validate_history with retry_limit = RETRY_LIMIT (parsed from the registered text). An absent
    or None history is refused, never read as empty. `rulings` = {attempt_id: tier-B ruling record} (two-tier OOM
    decision) or None. Used by stage v19's continuation check."""
    return sch.validate_history(history, expected_identity, retry_limit=RETRY_LIMIT, rulings=rulings)


def retries_used(history, expected_identity, rulings=None):
    """Registered infrastructure retries already used before the last attempt: the prior attempts with verified tier-A
    OOM evidence or a tier-B failure the user ruled REGISTERED_OOM. NOT_STARTED attempts are not retries. Derived from
    the history, never read from a field."""
    return sch.retries_before_last(history, expected_identity, retry_limit=RETRY_LIMIT, rulings=rulings)


def requeue_eligible(history, expected_identity, rulings=None):
    """True when one more attempt may be scheduled under a new approved action (see e_attempt_schema_v1)."""
    return sch.requeue_eligible(history, expected_identity, retry_limit=RETRY_LIMIT, rulings=rulings)


def not_started_cause(record):
    """'GPU' | 'DEADLINE' | 'PAUSED' for a never-started attempt record (report only; design C4b: paused runs are
    reported to the user before they go into a new plan). Raises for any other record."""
    checked = sch.validate_attempt(record)
    stage1 = checked["stage1"]
    _require(not checked["transport_failed"] and stage1 is not None and stage1["status"] in NOT_STARTED_CAUSES,
             "the attempt is not a never-started attempt")
    return NOT_STARTED_CAUSES[stage1["status"]]


def _oom_tier_a(failure):
    """Re-verify the projection at the decision point; True only for a verified OTHER failure with an OOM kind."""
    try:
        return fk.retry_evidence(failure["failure_class"], failure["failure_kind"], failure["error"],
                                 failure["failure_evidence"])
    except (fk.KindEvidenceError, fk.KindInputError) as exc:
        raise EvidenceError("failure evidence does not reproduce its kind: %s" % exc) from exc


def _memory_like(failure):
    if failure["failure_class"] != "OTHER":
        return None
    types = failure["failure_evidence"].get("exception_types")
    return None if types is None else fk.memory_like(types, failure["error"])


def _prior_oom(attempts, rulings=None):
    """Registered retries used before the last attempt of a validated history (public disposition function), with the
    user's tier-B rulings {attempt_id: ruling record} applied."""
    rulings = rulings or {}
    return sum(1 for item in attempts[:-1]
               if sch.attempt_disposition(item, rulings.get(item["attempt_id"])) == "INFRA_OOM_EVIDENCE")


def _tier_b(failure, last, rulings):
    """(label, ruling value or None) for an accepted OTHER failure that is not tier A."""
    label = _memory_like(failure)
    if label is None:
        return None, None
    ruling = (rulings or {}).get(last["attempt_id"])
    return label, (None if ruling is None else sch.validate_ruling(ruling, last))


def _other_cause(kind):
    if kind == "time_or_authorization_limit":
        return "TIME_LIMIT"
    if kind == "configuration_or_contract":
        return "CONFIGURATION"
    return "OTHER_FAILURE"


# ---------------------------------------------------------------------------------------------------------------
# E classification

def closeout(klass, evidence_rereads_used=None):
    """'PASS' | 'PENDING' | 'STOP' for an E class. EVIDENCE_INCOMPLETE needs an explicit int reread count (0 pending,
    1 stop); for every other class the count must be None."""
    _require(isinstance(klass, str) and klass in CLASSES, "unknown E class: %r" % (klass,))
    if klass in CONDITIONAL:
        _require(type(evidence_rereads_used) is int and 0 <= evidence_rereads_used <= sch.EVIDENCE_REREAD_LIMIT,
                 "EVIDENCE_INCOMPLETE needs an explicit int reread count (never bool, float or absent)")
        return "PENDING" if evidence_rereads_used < sch.EVIDENCE_REREAD_LIMIT else "STOP"
    _require(evidence_rereads_used is None, "a reread count belongs only to EVIDENCE_INCOMPLETE")
    if klass == "ACCEPTED_PASS":
        return "PASS"
    return "PENDING" if klass in PENDING else "STOP"


def _e_gates(gate_inputs, horizon):
    """Rules 1-3 on accepted evidence, horizon from the roster, zeroed_count the code constant. Evidence the gates
    cannot evaluate raises EvidenceError: invalid input is never read as instability."""
    gates = run_gates(gate_inputs["step0_V0"], gate_inputs["validations"], gate_inputs["completed_updates"], horizon,
                      gate_inputs["rescaled_count"], ZEROED_COUNT)
    _require(gates["median_last5_V0"] is not None,
             "accepted gate inputs are not evaluable by the gates: malformed evidence, not instability", EvidenceError)
    return gates


def _empty_run(role, reference_run_id):
    return {"class": None, "closeout": None, "role": role, "reference_run_id": reference_run_id, "gates": None,
            "low_end": None, "retries_used": 0, "evidence_rereads_used": None, "not_started_cause": None,
            "stop_reason": None, "memory_like": None, "last_attempt_id": None, "close_out_means": None}


def _base_class(checked_history, horizon, out, rulings=None):
    """The D3 rule-5 class of one row from its validated history (no low-end part). Fills `out` and returns the class.
    `rulings` = {attempt_id: tier-B ruling record} for this row, or None."""
    attempts = checked_history["attempts"]
    out["retries_used"] = _prior_oom(attempts, rulings)
    if not attempts:
        out["not_started_cause"] = "NO_ATTEMPT"
        return "NOT_STARTED"
    last = attempts[-1]
    out["last_attempt_id"] = last["attempt_id"]
    if last["transport_failed"]:
        return "TRANSPORT_REREAD"
    status1 = last["stage1"]["status"]
    stage2 = last["stage2"]
    if status1 in NEVER_STARTED:
        out["not_started_cause"] = NOT_STARTED_CAUSES[status1]
        return "NOT_STARTED"
    if status1 == "UNKNOWN":
        return "UNKNOWN_CONFIRM_FIRST"
    if stage2 is None:
        return "AWAITING_EVIDENCE_READBACK"
    status2 = stage2["status"]
    if status2 == "EVIDENCE_INCOMPLETE":
        out["evidence_rereads_used"] = stage2["evidence_rereads_used"]
        if stage2["evidence_rereads_used"] >= sch.EVIDENCE_REREAD_LIMIT:
            out["stop_reason"] = "EVIDENCE_INCOMPLETE_AFTER_REREAD"
        return "EVIDENCE_INCOMPLETE"
    if status2 == "FAILED_ACCEPTED":
        _require(status1 == "FAILED", "stage 2 FAILED_ACCEPTED needs a stage-1 FAILED", InternalError)
        failure = last["failure"]
        if failure["failure_class"] == "NUMERIC":
            out["stop_reason"] = "NUMERIC"
            return "ACCEPTED_STABILITY_FAILURE"
        _require(failure["failure_class"] == "OTHER", "unknown failure class", InternalError)
        if _oom_tier_a(failure):
            if out["retries_used"] < RETRY_LIMIT:
                return "INFRA_RETRY_ONCE"
            out["stop_reason"] = "INFRA_RETRY_SPENT"
            return "OTHER_STOP_REPORT"
        label, ruling = _tier_b(failure, last, rulings)
        if label is not None:
            out["memory_like"] = label
            if ruling == "REGISTERED_OOM":
                if out["retries_used"] < RETRY_LIMIT:
                    return "INFRA_RETRY_ONCE"
                out["stop_reason"] = "INFRA_RETRY_SPENT"
                return "OTHER_STOP_REPORT"
            out["stop_reason"] = "MEMORY_LIKE_RULED_NOT_OOM" if ruling == "NOT_OOM" else "MEMORY_LIKE_USER_RULING"
            return "OTHER_STOP_REPORT"
        out["stop_reason"] = _other_cause(failure["failure_kind"])
        return "OTHER_STOP_REPORT"
    _require(status2 == "COMPLETE_ACCEPTED" and status1 == "COMPLETE", "unexpected stage pair", InternalError)
    gates = _e_gates(last["gate_inputs"], horizon)
    out["gates"] = gates
    if gates["pass"]:
        return "ACCEPTED_PASS"
    out["stop_reason"] = "GATES"
    return "ACCEPTED_STABILITY_FAILURE"


def _load_plan(plan_raw, plan_sha256):
    _require(isinstance(plan_sha256, str) and re.fullmatch(r"[0-9a-f]{64}", plan_sha256) is not None,
             "plan_sha256 is not 64 lowercase hex")
    _require(isinstance(plan_raw, (bytes, bytearray)), "plan_raw is not bytes")
    _require(digest(bytes(plan_raw)) == plan_sha256, "the plan bytes differ from plan_sha256")
    return sch.strict_loads(bytes(plan_raw))


def classify_segment(plan_raw, plan_sha256, approval, segment, histories, rulings=None):
    """The only path to ACCEPTED_PASS (conflict C1).

    plan_raw / plan_sha256: canonical bytes of the whole-branch E plan (skillformer_e_plan_v2) and their SHA-256.
    approval: the U approval result (u_approval_check_v2); e_roster_v1 reads only selected_candidate and U.
    segment: one E segment of the approved branch.
    histories: {run_id: attempt history (skillformer_e_attempt_history_v1)} for EXACTLY the segment's run ids; a row
    with no attempt yet needs an explicit empty history. Each history is validated against the identity derived from
    the plan row (plan schema + plan SHA + segment + run_id + roster identity + attention) with the registered retry
    limit.
    rulings: {run_id: {attempt_id: tier-B ruling record}} (two-tier OOM decision, 2026-11-13) or None.

    Returns {schema, plan_sha256, branch, segment, U, roster_sha256, q_lock_sha256, runs: {run_id: {class, closeout,
    role, reference_run_id, gates, low_end, retries_used, evidence_rereads_used, not_started_cause, stop_reason,
    memory_like, last_attempt_id, close_out_means}}, low_end_required, stops, pending, all_pass}.
    Raises (never classifies) on a plan, roster, history or evidence fault."""
    plan = _load_plan(plan_raw, plan_sha256)
    index = roster.check_plan_roster(plan, approval)
    branch = plan["branch"]
    _require(isinstance(segment, str) and segment in roster.SEGMENTS[branch],
             "segment is not an E segment of the approved branch", roster.RosterError)
    attention = roster.ATTENTION[branch]
    rows = {run_id: row for run_id, (seg, row) in index.items() if seg == segment}
    _require(isinstance(histories, dict) and set(histories) == set(rows),
             "histories must name exactly the segment's roster run ids", roster.RosterError)
    pairs = roster.low_end_pairs(index, segment)
    rulings = {} if rulings is None else rulings
    _require(isinstance(rulings, dict) and set(rulings) <= set(rows),
             "tier-B rulings name a run outside the segment", roster.RosterError)
    runs, locks = {}, set()
    for run_id in sorted(rows):
        row = rows[run_id]
        identity = sch.history_identity(roster.PLAN_SCHEMA_E, plan_sha256, segment, row, attention)
        row_rulings = rulings.get(run_id)
        checked = validate_history(histories[run_id], identity, row_rulings)
        for item in checked["attempts"]:
            locks.add(item["q_lock_sha256"])
        out = _empty_run(row["role"], row["reference_run_id"])
        out["class"] = _base_class(checked, row["updates"], out, row_rulings)
        runs[run_id] = out
    _require(len(locks) <= 1, "attempts of one segment carry different Q locks (one lock per plan)")
    for low, ref in sorted(pairs.items()):
        _apply_low_end(runs[low], runs[ref])
    for run_id, out in runs.items():
        out["closeout"] = closeout(out["class"], out["evidence_rereads_used"]
                                   if out["class"] in CONDITIONAL else None)
        if out["closeout"] == "PENDING":
            out["close_out_means"] = (REREAD_ONCE if out["class"] == "EVIDENCE_INCOMPLETE" else
                                      AWAIT_REFERENCE if out["class"] == "LOW_END_AWAITING_REFERENCE" else
                                      CLOSABLE[out["class"]])
    _check_invariants(runs, pairs)
    stops = {run_id: out["class"] for run_id, out in sorted(runs.items()) if out["closeout"] == "STOP"}
    pending = {run_id: out["class"] for run_id, out in sorted(runs.items()) if out["closeout"] == "PENDING"}
    return {"schema": SCHEMA_SEGMENT, "plan_sha256": plan_sha256, "branch": branch, "segment": segment,
            "U": plan["U"], "roster_sha256": roster.roster_sha256(plan, segment),
            "q_lock_sha256": next(iter(locks)) if locks else None, "runs": runs,
            "low_end_required": sorted(pairs), "stops": stops, "pending": pending,
            "all_pass": all(out["closeout"] == "PASS" for out in runs.values())}


def _apply_low_end(low, ref):
    """Finding 3's table for one low-end run `low` with its derived reference `ref` (both with base classes)."""
    base = low["class"]
    if base != "ACCEPTED_PASS":
        pending = base in PENDING or (base == "EVIDENCE_INCOMPLETE" and low["evidence_rereads_used"] == 0)
        low["low_end"] = {"status": "NOT_EVALUATED_LOW_RUN_PENDING" if pending
                          else "NOT_EVALUATED_LOW_RUN_NOT_PASSING"}
        return
    ref_class = ref["class"]
    if ref_class == "ACCEPTED_PASS":
        compared = low_end_compare(low["gates"]["median_last5_V0"], ref["gates"]["median_last5_V0"])
        low["low_end"] = compared
        if not compared["pass"]:
            low["class"] = "LOW_END_NOT_LEARNING"
            low["stop_reason"] = "LOW_END_CLEARLY_NOT_LEARNING"
        return
    if ref_class in CLOSABLE or (ref_class == "EVIDENCE_INCOMPLETE" and ref["evidence_rereads_used"] == 0):
        low["class"] = "LOW_END_AWAITING_REFERENCE"
        low["low_end"] = {"status": "AWAITING_REFERENCE", "reference_class": ref_class}
        return
    if ref_class == "ACCEPTED_STABILITY_FAILURE":
        low["class"] = "LOW_END_UNEVALUABLE"
        low["stop_reason"] = "REFERENCE_DID_NOT_PASS"
        low["low_end"] = {"status": "REFERENCE_DID_NOT_PASS", "reference_class": ref_class}
        return
    if ref_class == "OTHER_STOP_REPORT" or ref_class == "EVIDENCE_INCOMPLETE":
        low["class"] = "LOW_END_UNEVALUABLE"
        low["stop_reason"] = "REFERENCE_UNAVAILABLE"
        low["low_end"] = {"status": "REFERENCE_UNAVAILABLE", "reference_class": ref_class}
        return
    raise InternalError("the low-end reference has a class outside the closed enum: %r" % (ref_class,))


def _check_invariants(runs, pairs):
    for run_id, out in runs.items():
        _require(out["class"] in CLASSES, "class outside the enum", InternalError)
        if out["role"] == "low_end":
            _require(run_id in pairs, "a low-end run has no derived reference", InternalError)
            if out["class"] == "ACCEPTED_PASS":
                _require(out["low_end"] is not None and out["low_end"].get("status") == "PASS"
                         and runs[pairs[run_id]]["class"] == "ACCEPTED_PASS",
                         "a low-end run is ACCEPTED_PASS without a passing rule-4 comparison", InternalError)
        else:
            _require(out["low_end"] is None and not out["class"].startswith("LOW_END_"),
                     "a rule-4 result on a run that is not low-end", InternalError)


def outside_q_first_segment(result):
    """Rule 7 on a classify_segment result: outside the first Q segment, every accepted failure stops and is reported.
    Refuses segment Q1, unknown classes and a closeout that differs from the class."""
    _require(isinstance(result, dict) and result.get("schema") == SCHEMA_SEGMENT, "not a classify_segment result")
    segment = result.get("segment")
    _require(isinstance(segment, str) and segment in roster.ALL_SEGMENTS, "unknown E segment")
    _require(segment != "Q1", "rule 7 does not apply to the first Q segment (lock_q_grid_v2 decides Q1)")
    runs = result.get("runs")
    _require(isinstance(runs, dict) and runs, "the result names no runs")
    stops, pending = {}, {}
    for run_id, out in sorted(runs.items()):
        _require(isinstance(out, dict), "malformed run result")
        klass = out.get("class")
        rereads = out.get("evidence_rereads_used") if klass in CONDITIONAL else None
        state = closeout(klass, rereads)
        _require(out.get("closeout") == state, "a run's closeout differs from its class")
        if state == "STOP":
            stops[run_id] = klass
        elif state == "PENDING":
            pending[run_id] = klass
    return {"segment": segment, "stop_and_report": bool(stops), "stopping_runs": stops, "pending": pending}


# ---------------------------------------------------------------------------------------------------------------
# Amendment v6.1 pre-U calibration classifier (separate from E)

_DIAG_GATES = []


def _diagnostic_gates():
    """formal_s6_diag_record_v1.diagnostic_gates, imported lazily (it imports torch) after its SHA-256 equals the pin."""
    if _DIAG_GATES:
        return _DIAG_GATES[0]
    module = importlib.import_module(DIAG_RECORD_MODULE)
    path = getattr(module, "__file__", None)
    _require(isinstance(path, str) and path.endswith(".py"), "the diagnostic recorder has no source file", ToolPinError)
    with open(path, "rb") as handle:
        data = handle.read()
    _require(hashlib.sha256(data).hexdigest() == DIAG_RECORD_SHA256,
             "formal_s6_diag_record_v1.py differs from its pinned SHA-256", ToolPinError)
    function = getattr(module, "diagnostic_gates", None)
    _require(callable(function), "the diagnostic recorder has no diagnostic_gates", ToolPinError)
    _DIAG_GATES.append(function)
    return function


def _calibration_gates(gate_inputs):
    gates = _diagnostic_gates()(gate_inputs["step0_V0"], gate_inputs["validations"], gate_inputs["completed_updates"],
                                CAL_HORIZON, gate_inputs["rescaled_count"], ZEROED_COUNT, True,
                                alarm_after=CAL_ALARM_AFTER)
    _require(isinstance(gates, dict) and gates.get("median_last5_V0") is not None,
             "accepted calibration gate inputs are not evaluable: evidence problem, not instability",
             CalibrationEvidenceError)
    return gates


def _cal_identity(plan_sha256, row):
    try:
        return sch.history_identity(roster.PLAN_SCHEMA_UCAL, plan_sha256, roster.CALIBRATION_SEGMENT, row,
                                    roster.CALIBRATION_ATTENTION)
    except sch.AttemptSchemaError as exc:
        raise CalibrationEvidenceError("calibration identity: %s" % exc) from exc


def _cal_result(klass, cause=None, **extra):
    out = {"class": klass, "cause": cause, "instability": klass == "CAL_STOP_STABILITY",
           "closeout": "PASS" if klass == "CAL_PASS" else "PENDING" if klass in CAL_PENDING else "STOP",
           "retries_used": 0, "gates": None, "memory_like": None, "last_attempt_id": None, "detail": None}
    out.update(extra)
    _require(klass in CAL_CLASSES, "calibration class outside the enum", InternalError)
    _require(klass != "STOP_REPORT" or cause in CAL_STOP_CAUSES, "STOP_REPORT without a registered cause",
             InternalError)
    return out


def classify_calibration_row(plan_sha256, row, history, rulings=None):
    """v6.1 item 7 for one calibration row (strict): raises CalibrationEvidenceError (or AttemptSchemaError) for missing
    or malformed evidence, which the caller reports as an evidence problem (stop and report, never instability).
    `rulings` = {attempt_id: tier-B ruling record} for this row, or None."""
    identity = _cal_identity(plan_sha256, row)
    try:
        checked = validate_history(history, identity, rulings)
    except sch.AttemptSchemaError as exc:
        raise CalibrationEvidenceError("calibration history refused: %s" % exc) from exc
    attempts = checked["attempts"]
    used = _prior_oom(attempts, rulings)
    if not attempts:
        return _cal_result("CAL_NOT_RUN", retries_used=used)
    last = attempts[-1]
    common = {"retries_used": used, "last_attempt_id": last["attempt_id"]}
    if last["transport_failed"]:
        return _cal_result("STOP_REPORT", "TRANSPORT", **common)
    status1, stage2 = last["stage1"]["status"], last["stage2"]
    if status1 in NEVER_STARTED:
        return _cal_result("REQUEUE_UNDER_APPROVAL", NOT_STARTED_CAUSES[status1], **common)
    if status1 == "UNKNOWN":
        return _cal_result("STOP_REPORT", "UNKNOWN", **common)
    if stage2 is None:
        return _cal_result("CAL_AWAITING_EVIDENCE_READBACK", **common)
    status2 = stage2["status"]
    if status2 == "EVIDENCE_INCOMPLETE":
        if stage2["evidence_rereads_used"] < sch.EVIDENCE_REREAD_LIMIT:
            return _cal_result("CAL_EVIDENCE_REREAD", **common)
        return _cal_result("STOP_REPORT", "EVIDENCE_INCOMPLETE_AFTER_REREAD", **common)
    if status2 == "FAILED_ACCEPTED":
        failure = last["failure"]
        extension = (rulings or {}).get(last["attempt_id"])
        if sch.is_extension(extension):  # v2t: amendment v6.2 (validated: only the original attempt)
            sch.validate_ruling(extension, last)
            return _cal_result("REQUEUE_UNDER_APPROVAL", "TIME_LIMIT_EXTENSION", **common)
        if failure["failure_class"] == "NUMERIC":
            return _cal_result("CAL_STOP_STABILITY", "NUMERIC", **common)
        try:
            tier_a = _oom_tier_a(failure)
        except EvidenceError as exc:
            raise CalibrationEvidenceError(str(exc)) from exc
        if tier_a:
            if used < RETRY_LIMIT:
                return _cal_result("INFRA_RETRY_ONCE", failure["failure_kind"], **common)
            return _cal_result("STOP_REPORT", "INFRA_RETRY_SPENT", **common)
        label, ruling = _tier_b(failure, last, rulings)
        if label is not None:
            if ruling == "REGISTERED_OOM":
                if used < RETRY_LIMIT:
                    return _cal_result("INFRA_RETRY_ONCE", "MEMORY_LIKE_RULED_OOM", memory_like=label, **common)
                return _cal_result("STOP_REPORT", "INFRA_RETRY_SPENT", memory_like=label, **common)
            if ruling == "NOT_OOM":
                return _cal_result("STOP_REPORT", "MEMORY_LIKE_RULED_NOT_OOM", memory_like=label, **common)
            return _cal_result("STOP_REPORT_USER_RULING", "MEMORY_LIKE", memory_like=label, **common)
        return _cal_result("STOP_REPORT", _other_cause(failure["failure_kind"]), detail=failure["failure_kind"],
                           **common)
    _require(status2 == "COMPLETE_ACCEPTED", "unexpected stage-2 status", InternalError)
    gates = _calibration_gates(last["gate_inputs"])
    if gates["pass"] is True:
        return _cal_result("CAL_PASS", gates=gates, **common)
    return _cal_result("CAL_STOP_STABILITY", "GATES", gates=gates, **common)


def classify_calibration(plan_sha256, rows, histories, rulings=None):
    """v6.1 item 7 for the calibration roster. `rows` are the calibration plan's rows (re-checked against the six
    registered rows); `histories` = {run_id: history} for exactly those run ids (explicit empty history for a row not
    yet run). A row whose evidence is missing or malformed becomes STOP_REPORT with cause EVIDENCE_PROBLEM (never
    instability); a pinned-tool mismatch or a roster fault raises.

    Returns {schema, plan_sha256, runs: {run_id: {class, cause, instability, closeout, retries_used, gates, memory_like,
    last_attempt_id, detail}}, stability_stop (any CAL_STOP_STABILITY: no U), stops, pending, all_pass,
    u_inputs_ready}."""
    _require(isinstance(plan_sha256, str) and re.fullmatch(r"[0-9a-f]{64}", plan_sha256) is not None,
             "plan_sha256 is not 64 lowercase hex")
    index = roster.check_calibration_rows(rows)
    _require(isinstance(histories, dict) and set(histories) == set(index),
             "histories must name exactly the six calibration run ids", roster.RosterError)
    rulings = {} if rulings is None else rulings
    _require(isinstance(rulings, dict) and set(rulings) <= set(index),
             "tier-B rulings name a run outside the calibration roster", roster.RosterError)
    runs = {}
    for run_id in sorted(index):
        try:
            runs[run_id] = classify_calibration_row(plan_sha256, index[run_id], histories[run_id],
                                                    rulings.get(run_id))
        except (CalibrationEvidenceError, sch.AttemptSchemaError) as exc:
            runs[run_id] = _cal_result("STOP_REPORT", "EVIDENCE_PROBLEM", detail=str(exc)[:500])
    stops = {run_id: out["class"] for run_id, out in runs.items() if out["closeout"] == "STOP"}
    pending = {run_id: out["class"] for run_id, out in runs.items() if out["closeout"] == "PENDING"}
    all_pass = all(out["class"] == "CAL_PASS" for out in runs.values())
    return {"schema": SCHEMA_CALIBRATION, "plan_sha256": plan_sha256, "runs": runs,
            "stability_stop": any(out["class"] == "CAL_STOP_STABILITY" for out in runs.values()),
            "stops": stops, "pending": pending, "all_pass": all_pass, "u_inputs_ready": all_pass}


def _self_check():
    _require(RETRY_LIMIT == 1, "the registered retry limit parsed from the text is not 1")
    _require(set(CLASSES) == set(PENDING) | set(STOPS) | set(CONDITIONAL) | {"ACCEPTED_PASS"}
             and not (set(PENDING) & set(STOPS)), "E class partition broken")
    _require(set(CAL_CLASSES) == set(CAL_PENDING) | set(CAL_STOPS) | {"CAL_PASS"}
             and not (set(CAL_PENDING) & set(CAL_STOPS)), "calibration class partition broken")
    _require(set(NOT_STARTED_CAUSES) == set(NEVER_STARTED), "never-started enum drift")
    _require(CAL_HORIZON == 38400 and CAL_ALARM_AFTER == 7680, "calibration horizon/alarm constants differ")
    _require(OOM_KINDS is fk.OOM_KINDS, "OOM kinds are not the shared object")


_self_check()
