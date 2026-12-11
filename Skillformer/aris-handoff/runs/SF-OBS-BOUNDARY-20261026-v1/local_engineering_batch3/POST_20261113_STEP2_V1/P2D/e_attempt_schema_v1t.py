# -*- coding: utf-8 -*-
"""e_attempt_schema_v1t (package 2d, 2026-11-15; amendment v6.2 V2 in force, user-confirmed "确认 v6.2 1a44d42beb3d";
PACKAGE2D_TIMELIMIT_DESIGN_V2.md section 3.1, design PASS CODEX_REVIEW_ATTEMPT32). Derived from the frozen
e_attempt_schema_v1 (e4515a41...) by P2D_BUILD_PARTS/derive_schema_gates_ledger_v1t.py; calibration line only. Changes:
- a second record type in the `rulings` map: the time-limit extension (schema skillformer_timelimit_extension_v1),
  valid ONLY for the ORIGINAL batch-1 attempt of ucal_out_1001: plan, attempt id, request, stage-1 and stage-2 records
  and the failure record SHA (which fixes the whole failure file, phase "training" included) are code constants, and
  the failure projection must equal the eligible values; validate_ruling dispatches on the schema;
- disposition TIME_LIMIT_EXTENDED for that attempt with its record: it may be followed by another attempt (at most
  one per history), it is not a retry (retries count only INFRA_OOM_EVIDENCE) and requeue_eligible is true when it is
  the last attempt;
- every other rule, shape and the tier-B ruling are unchanged.

Predecessor text follows.

The frozen attempt-evidence record and per-row attempt history of step 2 (package 1 round 2, 2026-11-13;
ENGINEERING_DECISIONS_V1 decision 3; integration conflict C3).

Purpose
- One record shape for one attempt of one roster row, and one ordered history per row. eng_gates_v2 (classify_segment,
  validate_history/retries_used), lock_q_grid_v2 (row classes, lock building and verification), stage v19 (the
  continuation check) and the amendment v6.1 calibration consumer read ONLY this shape; C7 (package 2, the
  evidence readback) must emit exactly it. Pure: standard library, formal_data_boundary_v3 (decision 4),
  failure_kind_v1 and e_roster_v1. No I/O, no torch.
- This module validates structure, types, identity binding and the history's lifecycle. It does NOT compute D3 result
  classes (eng_gates_v2 does) and does not hold the registered retry limit (the caller passes it, from the
  preregistration text, as an explicit int).

What is new (no predecessor: three incompatible shapes existed in the designs) and what it closes
- Conflict C3: F1's lock attempt {class, kind}, F7's skillformer_infra_retry_history_v1 {prior_attempts [{attempt_id,
  class, failure_record_sha256}]} and F3's per-run states + evidence_rereads_used map are replaced by ONE attempt
  record and ONE history. No record stores a result-class label; consumers recompute classes from evidence (I-BIND).
- Finding 7 / general rule 5: once-only allowances need explicit counts. The evidence reread count is an explicit int
  inside each attempt's stage-2 record (never bool, never float, never absent, at most EVIDENCE_REREAD_LIMIT). The
  registered retry count is DERIVED from the history (prior attempts with verified OOM evidence); there is no stored
  infra_retries_used. An absent or None history is refused, never read as empty; an explicit empty history is valid.
- Finding 7: the failure projection {record_sha256, attempt_id, failure_class, failure_kind, error, failure_evidence}
  is re-verified with failure_kind_v1.verify_kind on every validation, so an OOM label resting on an OSError chain,
  or a NUMERIC failure labelled OTHER, is refused here already.
- Conflict C14: gate_inputs carry {step0_V0, validations, completed_updates, rescaled_count} only. No horizon (the
  horizon is the identity's updates, from the roster) and no zeroed_count (no producer field exists; consumers use a
  code constant 0) and no all_finite (accepted COMPLETE evidence implies the trainer's fail-stops did not fire).
- Invalid evidence is never instability: gate_inputs of a COMPLETE_ACCEPTED attempt must be the complete, ordered,
  finite, non-negative 20-point V0 grid of the identity's horizon with completed_updates equal to it; anything else is
  refused as malformed evidence (stop and report), never passed to the gates where it would read as a failure.
- Non-blocking note NB(a): the scheduler's NOT_STARTED_PAUSED is a stage-1 status, with NOT_STARTED_GPU and
  NOT_STARTED_DEADLINE; (stage1, stage2) pairs follow NB's STAGE2_ALLOWED table.
- Combined case 7 (retry identity collisions) and decision 7 (one Q lock per plan): the history identity is
  plan schema + plan SHA + segment + run_id + the role-qualified roster identity + attention; every attempt repeats it
  exactly and all attempts of a row carry the same q_lock_sha256 (required for lock-gated segments, null otherwise).
- Combined case 6 / C13: canonical bytes and a strict parser (duplicate keys, NaN/Infinity and overflowing numbers
  refused) for every serialized record and history.
- Amendment v6.1: the same shapes serve the pre-U calibration batch (plan schema skillformer_ucal_plan_v1, segment
  U_CALIBRATION_2H, role u_calibration_2h, no lock). A calibration identity never validates as an E identity and vice
  versa, so calibration evidence can never be read as E evidence.

Lifecycle rule (finding 1 rule 5; F1 row_class): every attempt that is followed by another attempt must be closed and
requeue-eligible, i.e. NEVER_STARTED (not a retry) or INFRA_OOM_EVIDENCE (a verified registered-OOM failure), and the
number of such prior OOM attempts may not exceed the caller's registered retry limit. OPEN states (transport failure,
UNKNOWN, stage 2 pending, evidence incomplete before its one reread) belong to the last attempt only; a CLOSED attempt
(accepted completion, numerical failure, any other OTHER failure, evidence still incomplete after its reread) ends
the history. Tier-B memory-like failures (failure_kind_v1.memory_like) are CLOSED: stop and report for a user ruling.
Two-tier OOM decision (user, 2026-11-13): a pinned ruling record (schema skillformer_oom_tier_b_ruling_v1, validated
against the attempt and its recomputed memory-like label) passed as `rulings={attempt_id: ruling}` turns a tier-B
failure ruled REGISTERED_OOM into INFRA_OOM_EVIDENCE, using the same single registered retry; NOT_OOM keeps it CLOSED.

Record shapes (exact key sets)
- attempt: {schema "skillformer_e_attempt_evidence_v1", identity, attempt_id, request_sha256, q_lock_sha256|null,
  transport_failed bool, stage1 {status, readback_entry, summary_sha256}|null, stage2 {status, evidence_entry,
  summary_sha256, evidence_rereads_used}|null, failure <projection>|null, gate_inputs {...}|null}
- identity: {plan_schema, plan_sha256, segment, run_id, q, head, learning_rate, seed, updates, role, attention}
- history: {schema "skillformer_e_attempt_history_v1", identity, attempts [attempt, ...] oldest first}
"""
from __future__ import annotations

import copy
import json
import math
import re

import e_roster_v1 as roster
import failure_kind_v1 as fk
from formal_data_boundary_v3 import BoundaryError, canonical, digest

SCHEMA_ATTEMPT = "skillformer_e_attempt_evidence_v1"
SCHEMA_HISTORY = "skillformer_e_attempt_history_v1"
PLAN_SCHEMAS = (roster.PLAN_SCHEMA_E, roster.PLAN_SCHEMA_UCAL)

NEVER_STARTED = ("NOT_STARTED_GPU", "NOT_STARTED_DEADLINE", "NOT_STARTED_PAUSED")
STAGE1 = ("COMPLETE", "FAILED", "UNKNOWN") + NEVER_STARTED
STAGE2 = ("COMPLETE_ACCEPTED", "FAILED_ACCEPTED", "EVIDENCE_INCOMPLETE")
STAGE2_ALLOWED = dict({"COMPLETE": (None, "COMPLETE_ACCEPTED", "EVIDENCE_INCOMPLETE"),
                       "FAILED": (None, "FAILED_ACCEPTED", "EVIDENCE_INCOMPLETE"),
                       "UNKNOWN": (None,)}, **{status: (None,) for status in NEVER_STARTED})
EVIDENCE_REREAD_LIMIT = 1  # DD5 D3 rule 5: one more evidence readback is allowed; training is never rerun for it
MAX_ATTEMPTS = 32  # sanity bound on a row's history; every attempt is a separately approved action
V0_POINTS = 20

DISPOSITIONS = ("NEVER_STARTED", "INFRA_OOM_EVIDENCE", "OPEN", "CLOSED", "TIME_LIMIT_EXTENDED")  # v1t

ATTEMPT_KEYS = frozenset({"schema", "identity", "attempt_id", "request_sha256", "q_lock_sha256", "transport_failed",
                          "stage1", "stage2", "failure", "gate_inputs"})
IDENTITY_KEYS = frozenset({"plan_schema", "plan_sha256", "segment", "run_id", "q", "head", "learning_rate", "seed",
                           "updates", "role", "attention"})
STAGE1_KEYS = frozenset({"status", "readback_entry", "summary_sha256"})
STAGE2_KEYS = frozenset({"status", "evidence_entry", "summary_sha256", "evidence_rereads_used"})
FAILURE_KEYS = frozenset({"record_sha256", "attempt_id", "failure_class", "failure_kind", "error",
                          "failure_evidence"})
GATE_INPUT_KEYS = frozenset({"step0_V0", "validations", "completed_updates", "rescaled_count"})
VALIDATION_KEYS = frozenset({"update", "V0_ADE"})
HISTORY_KEYS = frozenset({"schema", "identity", "attempts"})

SHA_RE = re.compile(r"[0-9a-f]{64}")
ENTRY_RE = re.compile(r"[A-Za-z0-9_.-]{1,128}")
ATTEMPT_ID_MAX = 256


class AttemptSchemaError(BoundaryError):
    """An attempt record or history that differs from the frozen schema: malformed evidence, stop and report."""


def _require(ok, message):
    if not ok:
        raise AttemptSchemaError(message)


def _is_sha(value):
    return isinstance(value, str) and SHA_RE.fullmatch(value) is not None


def _is_entry(value):
    return isinstance(value, str) and ENTRY_RE.fullmatch(value) is not None


def _is_int(value):
    return type(value) is int


def _is_ade(value):
    return type(value) is float and math.isfinite(value) and value >= 0.0


def _check_limit(retry_limit):
    _require(_is_int(retry_limit) and retry_limit >= 0, "retry_limit must be an explicit non-negative int")
    return retry_limit


# ---------------------------------------------------------------------------------------------------------------
# Identity

def validate_identity(identity):
    """Exact key set, strict types, and membership in the registered roster: an E identity must be a D3 row of its
    segment with the branch's attention; a calibration identity must be one of the six v6.1 rows. Returns a copy."""
    _require(isinstance(identity, dict) and set(identity) == IDENTITY_KEYS,
             "attempt identity keys differ from %s" % sorted(IDENTITY_KEYS))
    plan_schema = identity["plan_schema"]
    _require(isinstance(plan_schema, str) and plan_schema in PLAN_SCHEMAS, "identity plan_schema is not registered")
    _require(_is_sha(identity["plan_sha256"]), "identity plan_sha256 is not 64 lowercase hex")
    run_id = identity["run_id"]
    _require(isinstance(run_id, str) and roster.RUN_ID_RE.fullmatch(run_id) is not None,
             "identity run_id must match ^[a-z0-9_]{1,24}$")
    segment, attention = identity["segment"], identity["attention"]
    _require(isinstance(segment, str) and isinstance(attention, str), "identity segment/attention are not strings")
    fields = {key: identity[key] for key in ("q", "head", "learning_rate", "seed", "updates", "role")}
    try:
        if plan_schema == roster.PLAN_SCHEMA_E:
            _require(segment in roster.SEGMENT_BRANCH, "identity segment is not an E segment")
            _require(attention == roster.ATTENTION[roster.SEGMENT_BRANCH[segment]],
                     "identity attention is not the branch's")
            roster.match_identity(segment, fields)
        else:
            _require(segment == roster.CALIBRATION_SEGMENT, "a calibration identity names another segment")
            _require(attention == roster.CALIBRATION_ATTENTION, "calibration attention is not qk_rms")
            roster.calibration_identity_key(fields)
    except roster.RosterError as exc:
        raise AttemptSchemaError("identity is not a registered roster row: %s" % exc) from exc
    return dict(identity)


def history_identity(plan_schema, plan_sha256, segment, row, attention):
    """Build and validate the history identity of one plan row (E plan row or calibration plan row)."""
    try:
        identity = {"plan_schema": plan_schema, "plan_sha256": plan_sha256, "segment": segment,
                    "run_id": row["run_id"], "q": row["q"], "head": row["head"], "learning_rate": row["learning_rate"],
                    "seed": row["seed"], "updates": row["updates"], "role": row["role"], "attention": attention}
    except (KeyError, TypeError) as exc:
        raise AttemptSchemaError("the plan row cannot form an identity: %s" % exc) from exc
    return validate_identity(identity)


def identity_sha256(identity):
    """A stable key for registries: sha256 of the canonical validated identity."""
    return digest(canonical(validate_identity(identity)))


# ---------------------------------------------------------------------------------------------------------------
# Attempt record

def _stage1(stage1):
    _require(isinstance(stage1, dict) and set(stage1) == STAGE1_KEYS,
             "stage1 keys differ from %s" % sorted(STAGE1_KEYS))
    _require(isinstance(stage1["status"], str) and stage1["status"] in STAGE1, "stage1 status is not registered")
    _require(_is_entry(stage1["readback_entry"]), "stage1 readback_entry malformed")
    _require(_is_sha(stage1["summary_sha256"]), "stage1 summary_sha256 is not 64 lowercase hex")


def _stage2(stage2):
    _require(isinstance(stage2, dict) and set(stage2) == STAGE2_KEYS,
             "stage2 keys differ from %s" % sorted(STAGE2_KEYS))
    _require(isinstance(stage2["status"], str) and stage2["status"] in STAGE2, "stage2 status is not registered")
    _require(_is_entry(stage2["evidence_entry"]), "stage2 evidence_entry malformed")
    _require(_is_sha(stage2["summary_sha256"]), "stage2 summary_sha256 is not 64 lowercase hex")
    count = stage2["evidence_rereads_used"]
    _require(_is_int(count) and 0 <= count <= EVIDENCE_REREAD_LIMIT,
             "evidence_rereads_used must be an explicit int in 0..%d (never bool, float or absent)"
             % EVIDENCE_REREAD_LIMIT)


def _failure(failure, attempt_id):
    _require(isinstance(failure, dict) and set(failure) == FAILURE_KEYS,
             "failure projection keys differ from %s" % sorted(FAILURE_KEYS))
    _require(_is_sha(failure["record_sha256"]), "failure record_sha256 is not 64 lowercase hex")
    _require(failure["attempt_id"] == attempt_id, "the failure projection belongs to another attempt")
    _require(isinstance(failure["failure_class"], str) and failure["failure_class"] in ("NUMERIC", "OTHER"),
             "failure_class is neither NUMERIC nor OTHER")
    _require(isinstance(failure["failure_kind"], str), "failure_kind is not a string")
    try:
        verified = fk.verify_kind(failure["failure_class"], failure["failure_kind"], failure["error"],
                                  failure["failure_evidence"])
    except (fk.KindEvidenceError, fk.KindInputError, KeyError, TypeError, AttributeError) as exc:
        raise AttemptSchemaError("failure evidence does not reproduce its class and kind: %s" % exc) from exc
    _require(verified == failure["failure_class"], "failure class differs from its verification")


def _gate_inputs(gate, updates):
    _require(isinstance(gate, dict) and set(gate) == GATE_INPUT_KEYS,
             "gate_inputs keys differ from %s (no horizon, no zeroed_count)" % sorted(GATE_INPUT_KEYS))
    _require(_is_int(updates) and updates > 0 and updates % V0_POINTS == 0, "identity horizon is not a multiple of 20")
    _require(_is_ade(gate["step0_V0"]), "step0_V0 is not a finite non-negative float: malformed evidence")
    validations = gate["validations"]
    _require(isinstance(validations, list) and len(validations) == V0_POINTS,
             "validations are not the 20 scheduled V0 points: malformed evidence")
    step = updates // V0_POINTS
    for k, row in enumerate(validations, 1):
        _require(isinstance(row, dict) and set(row) == VALIDATION_KEYS, "validation row keys differ")
        _require(_is_int(row["update"]) and row["update"] == step * k,
                 "validation updates are not the ordered grid of the horizon: malformed evidence")
        _require(_is_ade(row["V0_ADE"]), "a V0 value is not a finite non-negative float: malformed evidence")
    _require(_is_int(gate["completed_updates"]) and gate["completed_updates"] == updates,
             "completed_updates of an accepted completion differs from the horizon: malformed evidence")
    rescaled = gate["rescaled_count"]
    _require(_is_int(rescaled) and 0 <= rescaled <= updates, "rescaled_count is not an explicit int in range")


def validate_attempt(record):
    """Validate one attempt-evidence record; returns a deep copy. Raises AttemptSchemaError."""
    _require(isinstance(record, dict) and set(record) == ATTEMPT_KEYS,
             "attempt keys differ from %s" % sorted(ATTEMPT_KEYS))
    _require(record["schema"] == SCHEMA_ATTEMPT, "attempt schema is not %s" % SCHEMA_ATTEMPT)
    identity = validate_identity(record["identity"])
    attempt_id = record["attempt_id"]
    _require(isinstance(attempt_id, str) and 1 <= len(attempt_id) <= ATTEMPT_ID_MAX and attempt_id.isascii()
             and attempt_id.isprintable() and attempt_id == attempt_id.strip()
             and attempt_id.endswith(identity["run_id"]), "attempt_id malformed or not ending with the run_id")
    _require(_is_sha(record["request_sha256"]), "request_sha256 is not 64 lowercase hex")
    lock = record["q_lock_sha256"]
    if identity["plan_schema"] == roster.PLAN_SCHEMA_E and identity["segment"] in roster.SEGMENT_LOCK:
        _require(_is_sha(lock), "a lock-gated segment's attempt names no q_lock_sha256")
    else:
        _require(lock is None, "only a lock-gated E segment's attempt carries a q_lock_sha256")
    transport = record["transport_failed"]
    _require(type(transport) is bool, "transport_failed is not a bool")
    stage1, stage2 = record["stage1"], record["stage2"]
    if stage1 is not None:
        _stage1(stage1)
    if stage2 is not None:
        _stage2(stage2)
    if transport:
        _require(stage2 is None, "a failed readback transport leaves stage 2 empty")
        _require(stage1 is None or stage1["status"] in ("COMPLETE", "FAILED"),
                 "a stage-2 transport failure needs a stage-1 COMPLETE or FAILED")
    else:
        _require(stage1 is not None, "stage 1 is empty without a transport failure")
    status2 = None if stage2 is None else stage2["status"]
    if stage1 is not None:
        _require(status2 in STAGE2_ALLOWED[stage1["status"]],
                 "stage pair (%s, %s) is not allowed" % (stage1["status"], status2))
    if status2 == "FAILED_ACCEPTED":
        _failure(record["failure"], attempt_id)
    else:
        _require(record["failure"] is None, "a failure projection belongs only to a FAILED_ACCEPTED attempt")
    if status2 == "COMPLETE_ACCEPTED":
        _gate_inputs(record["gate_inputs"], identity["updates"])
    else:
        _require(record["gate_inputs"] is None, "gate_inputs belong only to a COMPLETE_ACCEPTED attempt")
    return copy.deepcopy(record)


SCHEMA_RULING = "skillformer_oom_tier_b_ruling_v1"
RULING_KEYS = frozenset({"schema", "attempt_id", "failure_record_sha256", "memory_like", "ruling",
                         "user_reply_verbatim", "replied_at_utc"})
RULINGS = ("REGISTERED_OOM", "NOT_OOM")

# v1t: the amendment v6.2 time-limit extension, bound to the ORIGINAL attempt (design V2 section 3.1, round 1 B2)
SCHEMA_EXTENSION = "skillformer_timelimit_extension_v1"
EXTENSION_KEYS = frozenset({"schema", "attempt_id", "failure_record_sha256", "amendment_excerpt_sha256",
                            "user_decision_verbatim", "decided_at_utc"})
EXTENSION_VALUE = "TIME_LIMIT_EXTENSION"
V62_EXCERPT_SHA256 = "1a44d42beb3de0dd05ef0f408085d9b1f5eb77f99f782bad6002fd3d79c8a4e4"
V62_DECISION_VERBATIM = "确认 v6.2 1a44d42beb3d"
ORIGINAL = {
    "plan_schema": "skillformer_ucal_plan_v1",
    "plan_sha256": "ce286e9e0736f684f5e6c3a8886abeab97a8dde6c52fb4862713ae868e03e2f2",
    "run_id": "ucal_out_1001", "head": "output_only_frozen_D",
    "attempt_id": "s2_k1_ucal_out_1001",
    "request_sha256": "b56d29e57041be556a03a330118973a317855e938a710b95bdeadd3aa87d5079",
    "stage1": {"status": "FAILED", "readback_entry": "a4_s2u_ce286e9e_b1_r1",
               "summary_sha256": "bae60c3bb9a1b354cf9a49e2cfb21583c4afe3e0d0e5bbb478773e82ab97da18"},
    "stage2": {"status": "FAILED_ACCEPTED", "evidence_entry": "a4_s2u_ce286e9e_b1_e1",
               "summary_sha256": "af62aa9dbabc4a5739a06647e9b95b989facb9f951cea2b10aa83d57925d6a33",
               "evidence_rereads_used": 0},
    "failure_record_sha256": "159522360dab05a05201224b64c3f7adfc918be02f8483a918fbaf70e962b5dd",
    "failure_class": "OTHER", "failure_kind": "time_or_authorization_limit",
    "error": "training time budget exceeded",
    "failure_evidence": {"check": "BoundaryError", "phase": "pre_step_check", "raised_by_check": True,
                         "update": 30321},
    "failure_file_phase": "training",  # a fact of the failure record file (fixed by its SHA); prepare v1t re-reads it
}


def _validate_extension(extension, record):
    """v1t: the time-limit extension record for one validated attempt. Valid only for the ORIGINAL attempt (every
    identifying field equal to the constants); returns EXTENSION_VALUE, otherwise refuses."""
    o = ORIGINAL
    _require(isinstance(extension, dict) and set(extension) == EXTENSION_KEYS
             and extension["schema"] == SCHEMA_EXTENSION, "time-limit extension keys or schema differ")
    identity = record["identity"]
    _require(identity["plan_schema"] == o["plan_schema"] and identity["plan_sha256"] == o["plan_sha256"]
             and identity["run_id"] == o["run_id"] and identity["head"] == o["head"],
             "a time-limit extension is valid only for the original batch-1 attempt of ucal_out_1001 (v6.2)")
    _require(record["attempt_id"] == o["attempt_id"] and record["request_sha256"] == o["request_sha256"]
             and record["transport_failed"] is False and record["stage1"] == o["stage1"]
             and record["stage2"] == o["stage2"], "the time-limit extension names an attempt other than the original")
    failure = record["failure"]
    _require(failure is not None and failure["record_sha256"] == o["failure_record_sha256"]
             and failure["failure_class"] == o["failure_class"] and failure["failure_kind"] == o["failure_kind"]
             and failure["error"] == o["error"]
             and all(failure["failure_evidence"].get(k) == v for k, v in o["failure_evidence"].items())
             and type(failure["failure_evidence"].get("raised_by_check")) is bool,
             "the attempt's failure is not the original eligible time-limit failure")
    _require(extension["attempt_id"] == o["attempt_id"]
             and extension["failure_record_sha256"] == o["failure_record_sha256"]
             and extension["amendment_excerpt_sha256"] == V62_EXCERPT_SHA256
             and extension["user_decision_verbatim"] == V62_DECISION_VERBATIM
             and isinstance(extension["decided_at_utc"], str) and re.fullmatch(
                 r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(\.\d+)?(Z|\+00:00)", extension["decided_at_utc"]) is not None,
             "the time-limit extension record differs from the amendment v6.2 constants")
    return EXTENSION_VALUE


def is_extension(item):
    """v1t: True when a rulings value is a time-limit extension record (by schema; validity is checked separately)."""
    return isinstance(item, dict) and item.get("schema") == SCHEMA_EXTENSION


def validate_ruling(ruling, record):
    """A user's tier-B ruling (AMENDMENT_REQUEST.md, two-tier OOM decision 2026-11-13) for one validated attempt: it
    must name this attempt and its failure record, the memory-like label must be the one failure_kind_v1 recomputes
    from the recorded evidence, and it must carry the user's verbatim reply and its time. Returns the ruling value.
    v1t: a time-limit extension record (schema SCHEMA_EXTENSION) is dispatched to _validate_extension."""
    if is_extension(ruling):
        return _validate_extension(ruling, record)
    _require(isinstance(ruling, dict) and set(ruling) == RULING_KEYS,
             "tier-B ruling keys differ from %s" % sorted(RULING_KEYS))
    _require(ruling["schema"] == SCHEMA_RULING, "tier-B ruling schema is not %s" % SCHEMA_RULING)
    failure = record["failure"]
    _require(failure is not None and failure["failure_class"] == "OTHER",
             "a tier-B ruling names an attempt without an accepted OTHER failure")
    _require(ruling["attempt_id"] == record["attempt_id"]
             and ruling["failure_record_sha256"] == failure["record_sha256"],
             "a tier-B ruling names another attempt or failure record")
    types = failure["failure_evidence"].get("exception_types")
    label = None if types is None else fk.memory_like(types, failure["error"])
    _require(label is not None and ruling["memory_like"] == label,
             "a tier-B ruling is valid only for a recomputed memory-like (tier-B) failure with the same label")
    _require(failure["failure_kind"] not in fk.OOM_KINDS, "a tier-A failure needs no ruling")
    _require(isinstance(ruling["ruling"], str) and ruling["ruling"] in RULINGS, "tier-B ruling value differs")
    _require(isinstance(ruling["user_reply_verbatim"], str) and ruling["user_reply_verbatim"].strip(),
             "a tier-B ruling carries no verbatim user reply")
    _require(isinstance(ruling["replied_at_utc"], str) and re.fullmatch(
        r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(\.\d+)?(Z|\+00:00)", ruling["replied_at_utc"]) is not None,
        "a tier-B ruling carries no UTC reply time")
    return ruling["ruling"]


def _rulings_for(checked_attempts, rulings):
    """{attempt_id: ruling value} for a validated attempt list; None means no rulings. Every ruling must name an attempt
    of this history and validate against it."""
    if rulings is None:
        return {}
    _require(isinstance(rulings, dict), "tier-B rulings are not an object")
    by_id = {item["attempt_id"]: item for item in checked_attempts}
    out = {}
    for attempt_id, ruling in rulings.items():
        _require(attempt_id in by_id, "a tier-B ruling names an attempt outside this history")
        out[attempt_id] = validate_ruling(ruling, by_id[attempt_id])
    return out


def _disposition(record, ruling=None):
    """Disposition of a validated record (structural, NOT a D3 result class). `ruling` is the validated tier-B ruling
    value for this attempt, if any: REGISTERED_OOM makes a tier-B failure count as the registered OOM (it uses the
    same single retry); NOT_OOM or no ruling leaves it CLOSED (stop and report).
    v1t: the validated extension value gives TIME_LIMIT_EXTENDED (only the original attempt can carry it)."""
    if ruling == EXTENSION_VALUE:
        return "TIME_LIMIT_EXTENDED"
    if record["transport_failed"]:
        return "OPEN"
    status1 = record["stage1"]["status"]
    stage2 = record["stage2"]
    if status1 in NEVER_STARTED:
        return "NEVER_STARTED"
    if status1 == "UNKNOWN" or stage2 is None:
        return "OPEN"
    if stage2["status"] == "EVIDENCE_INCOMPLETE":
        return "OPEN" if stage2["evidence_rereads_used"] < EVIDENCE_REREAD_LIMIT else "CLOSED"
    if stage2["status"] == "FAILED_ACCEPTED":
        failure = record["failure"]
        if failure["failure_class"] == "OTHER" and failure["failure_kind"] in fk.OOM_KINDS:
            return "INFRA_OOM_EVIDENCE"
        if ruling == "REGISTERED_OOM":
            return "INFRA_OOM_EVIDENCE"
        return "CLOSED"
    return "CLOSED"


def attempt_disposition(record, ruling=None):
    """NEVER_STARTED | INFRA_OOM_EVIDENCE (tier A, or tier B ruled REGISTERED_OOM by the user; retry-eligible subject
    to the registered count) | OPEN (needs a readback or confirmation, never a rerun) | CLOSED (decided; ends the
    history). `ruling` is a tier-B ruling record (validated here) or None."""
    checked = validate_attempt(record)
    value = None if ruling is None else validate_ruling(ruling, checked)
    return _disposition(checked, value)


def memory_like_label(record):
    """failure_kind_v1.memory_like label (tier B: stop and report for a user ruling) of an accepted OTHER failure, or
    None. A label changes no kind and never makes a failure retry-eligible."""
    checked = validate_attempt(record)
    failure = checked["failure"]
    if failure is None or failure["failure_class"] != "OTHER":
        return None
    types = failure["failure_evidence"].get("exception_types")
    if types is None:
        return None
    return fk.memory_like(types, failure["error"])


# ---------------------------------------------------------------------------------------------------------------
# History

def make_history(identity, attempts):
    """Assemble (and validate structurally, with no retry limit applied) a history; producers then write canonical()."""
    return {"schema": SCHEMA_HISTORY, "identity": validate_identity(identity),
            "attempts": [validate_attempt(record) for record in attempts]}


def validate_history(history, expected_identity, *, retry_limit, rulings=None):
    """Validate one row's attempt history against the identity the caller derived from the approved plan.

    Refused: an absent or None history (never read as empty), a wrong schema or key set, an identity other than
    `expected_identity`, an attempt with another identity, duplicate attempt ids or request SHAs, differing
    q_lock_sha256 across attempts, a non-last attempt that is not NEVER_STARTED or INFRA_OOM_EVIDENCE, and more prior
    OOM attempts than `retry_limit` (an explicit int the caller binds to the registered retry text). Returns a
    validated deep copy."""
    _require(history is not None, "attempt history missing: refused, never read as empty")
    _check_limit(retry_limit)
    _require(isinstance(history, dict) and set(history) == HISTORY_KEYS,
             "history keys differ from %s" % sorted(HISTORY_KEYS))
    _require(history["schema"] == SCHEMA_HISTORY, "history schema is not %s" % SCHEMA_HISTORY)
    _require(expected_identity is not None, "no expected identity to bind the history to")
    identity = validate_identity(history["identity"])
    _require(identity == validate_identity(expected_identity), "the history belongs to another identity")
    attempts = history["attempts"]
    _require(isinstance(attempts, list) and len(attempts) <= MAX_ATTEMPTS, "history attempts are not a bounded list")
    checked, attempt_ids, requests, locks = [], set(), set(), set()
    for record in attempts:
        item = validate_attempt(record)
        _require(item["identity"] == identity, "an attempt belongs to another identity")
        _require(item["attempt_id"] not in attempt_ids, "duplicate attempt_id in the history")
        _require(item["request_sha256"] not in requests, "duplicate request_sha256 in the history")
        attempt_ids.add(item["attempt_id"])
        requests.add(item["request_sha256"])
        locks.add(item["q_lock_sha256"])
        checked.append(item)
    _require(len(locks) <= 1, "attempts of one row carry different Q locks (one lock per plan)")
    values = _rulings_for(checked, rulings)
    dispositions = [_disposition(item, values.get(item["attempt_id"])) for item in checked]
    for position, disposition in enumerate(dispositions[:-1]):
        _require(disposition in ("NEVER_STARTED", "INFRA_OOM_EVIDENCE", "TIME_LIMIT_EXTENDED"),
                 "attempt %d is %s but is followed by another attempt" % (position, disposition))
    _require(dispositions.count("TIME_LIMIT_EXTENDED") <= 1, "more than one time-limit extension in one history")
    _require(sum(1 for d in dispositions[:-1] if d == "INFRA_OOM_EVIDENCE") <= retry_limit,
             "more prior OOM retries than the registered limit")
    return {"schema": SCHEMA_HISTORY, "identity": identity, "attempts": checked}


def dispositions_of(history, expected_identity, *, retry_limit, rulings=None):
    """The dispositions of a validated history's attempts, oldest first, with the user's tier-B rulings applied."""
    checked = validate_history(history, expected_identity, retry_limit=retry_limit, rulings=rulings)
    values = _rulings_for(checked["attempts"], rulings)
    return [_disposition(item, values.get(item["attempt_id"])) for item in checked["attempts"]]


def retries_before_last(history, expected_identity, *, retry_limit, rulings=None):
    """Registered retries already used before the last attempt (prior INFRA_OOM_EVIDENCE attempts, tier A or tier B
    ruled REGISTERED_OOM). NEVER_STARTED attempts are not retries. Derived, never read from a field."""
    dispositions = dispositions_of(history, expected_identity, retry_limit=retry_limit, rulings=rulings)
    return sum(1 for d in dispositions[:-1] if d == "INFRA_OOM_EVIDENCE")


def last_attempt(history, expected_identity, *, retry_limit, rulings=None):
    """The validated last attempt, or None for an explicit empty history."""
    checked = validate_history(history, expected_identity, retry_limit=retry_limit, rulings=rulings)
    return checked["attempts"][-1] if checked["attempts"] else None


def requeue_eligible(history, expected_identity, *, retry_limit, rulings=None):
    """True when one more attempt of this row may be scheduled under a new approved action: no attempt yet, the last
    attempt never started (not a retry), or the last attempt is a verified OOM (tier A, or tier B ruled REGISTERED_OOM)
    and fewer than `retry_limit` retries were used before it. OPEN and CLOSED last attempts are never requeued."""
    checked = validate_history(history, expected_identity, retry_limit=retry_limit, rulings=rulings)
    if not checked["attempts"]:
        return True
    dispositions = dispositions_of(history, expected_identity, retry_limit=retry_limit, rulings=rulings)
    if dispositions[-1] in ("NEVER_STARTED", "TIME_LIMIT_EXTENDED"):  # v1t: the extended original is requeued once
        return True
    if dispositions[-1] == "INFRA_OOM_EVIDENCE":
        return sum(1 for d in dispositions[:-1] if d == "INFRA_OOM_EVIDENCE") < retry_limit
    return False


# ---------------------------------------------------------------------------------------------------------------
# Strict serialized form (C13): canonical bytes, no duplicate keys, no NaN/Infinity, no overflowing numbers.

def _pairs(pairs):
    keys = [key for key, _ in pairs]
    if len(set(keys)) != len(keys):
        raise AttemptSchemaError("duplicate JSON key")
    return dict(pairs)


def _constant(name):
    raise AttemptSchemaError("non-finite JSON token " + name)


def strict_loads(raw):
    """Parse canonical JSON bytes strictly; refuses duplicate keys, NaN/Infinity tokens, overflowing numbers and any
    byte sequence other than canonical(value)."""
    _require(isinstance(raw, (bytes, bytearray)), "serialized evidence is not bytes")
    data = bytes(raw)
    try:
        value = json.loads(data.decode("utf-8"), object_pairs_hook=_pairs, parse_constant=_constant)
        again = canonical(value)
    except AttemptSchemaError:
        raise
    except (UnicodeDecodeError, ValueError, TypeError, RecursionError) as exc:
        raise AttemptSchemaError("not strict JSON: %s" % exc) from exc
    _require(again == data, "serialized evidence is not canonical bytes")
    return value


def dumps(value):
    """Canonical bytes of a record or history (formal_data_boundary_v3.canonical)."""
    return canonical(value)


def load_attempt(raw):
    return validate_attempt(strict_loads(raw))


def load_history(raw, expected_identity, *, retry_limit, rulings=None):
    return validate_history(strict_loads(raw), expected_identity, retry_limit=retry_limit, rulings=rulings)
