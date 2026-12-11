# -*- coding: utf-8 -*-
"""Lock the Q branch's grid after batch E's first segment, version 3 (package 2b, 2026-11-14).

Design: PACKAGE2B_DESIGN_ADDENDUM_V3.md sections 4.1-4.3 (design PASS CODEX_REVIEW_ATTEMPT20). Successor of the frozen
lock_q_grid_v2 (46c08464..., still the reviewed 2a-era record); imports eng_gates_v3, e_roster_v2, e_attempt_schema_v2.

User decisions (AMENDMENT_REQUEST.md, 2026-11-14):
- 10:13:32Z, Q-b protection, option text verbatim: "Auto Q-b only when both heads have accepted stability failures;
  one-head failure gives STOP_REPORT, and you choose common Q-b or per-head grids from V0-only evidence; the lock waits
  for all six runs."
- 11:33:47Z, reading confirmed: "等六条都有结果。" (the wait applies in every case).
HEAD_DISCORDANT_STOP is therefore a registered constant True, not a caller switch.

Row sets over the six Q1 rows (recomputed with eng_gates_v3.classify_segment from the plan, the U approval, the ledger
histories and the tier-B rulings; no label is accepted from a caller):
- F: class ACCEPTED_STABILITY_FAILURE.
- P: closeout PASS (class ACCEPTED_PASS).
- W: class OTHER_STOP_REPORT with stop_reason MEMORY_LIKE_USER_RULING (a tier-B failure awaiting the user's ruling).
  For Q1's main rows this is the only stop reason a later registered event can change.
- H: closeout STOP and not in F or W (closed stops; membership from closeout(), so EVIDENCE_INCOMPLETE counts only
  after its reread is used).
- O: closeout PENDING.
- U = O | W.
Decision (in order; every H row on either head is listed):
- U non-empty: UNRESOLVED.
- F on both main heads: Q-b, H rows under reported_stops.
- F on one head, H empty: STOP_REPORT, reasons exactly [head_discordant].
- F on one head, H non-empty: STOP_REPORT, head_discordant plus every H row.
- F empty, all six P: Q-a.
- F empty, H non-empty: STOP_REPORT with every H row.
Decided locks have schema skillformer_q_grid_lock_v3; UNRESOLVED and STOP_REPORT give skillformer_q_grid_lock_pending_v3,
which no gate admits. A user ruling (skillformer_q_lock_ruling_v1) can turn a pure head-discordant pending record
(reasons exactly [head_discordant], H and U empty, all recomputed) into a decided Q-b lock (COMMON_Q_B), bound by its
SHA; PER_HEAD_GRIDS_AMENDMENT builds no lock. A ruling never produces Q-a and never overrides an H row.
Pure: no I/O except reading this file's and eng_gates_v3's own bytes for the tool SHAs.
"""
from __future__ import annotations

import hashlib
import re
from pathlib import Path

import e_attempt_schema_v2 as sch
import e_roster_v2 as roster
import eng_gates_v3 as gates
from formal_data_boundary_v3 import BoundaryError, canonical, digest

SCHEMA_LOCK = "skillformer_q_grid_lock_v3"
SCHEMA_PENDING = "skillformer_q_grid_lock_pending_v3"
SCHEMA_RULING = "skillformer_q_lock_ruling_v1"
CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
Q1 = "Q1"
HEAD_DISCORDANT_STOP = True  # user decision 2026-11-14T10:13:32Z; reading confirmed 2026-11-14T11:33:47Z
RULING_MATTER = "q_head_discordant"
RULING_DECISIONS = ("COMMON_Q_B", "PER_HEAD_GRIDS_AMENDMENT")
RULING_KEYS = frozenset({"schema", "contract_id", "matter", "e_plan_sha256", "pending_lock_sha256", "decision",
                         "user_words_verbatim", "decided_at_utc"})
UTC_RE = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d{1,6})?Z")
COMMON_KEYS = frozenset({"contract_id", "branch", "e_plan_sha256", "U", "u_approval", "q1_roster_sha256",
                         "q1_results", "head_discordant_stop", "lock_tool_sha256", "eng_gates_sha256"})
LOCK_KEYS = COMMON_KEYS | {"schema", "decision", "grid", "fallback_step2", "stability_failures", "stage2_segments",
                           "stage2_roster_sha256", "reported_stops", "user_ruling_sha256"}
PENDING_KEYS = COMMON_KEYS | {"schema", "decision", "reasons", "stability_failures", "unresolved"}


class LockError(BoundaryError):
    """A lock or ruling that cannot be built or does not verify."""


def _require(ok, message):
    if not ok:
        raise LockError(message)


def _file_sha(module_file):
    return hashlib.sha256(Path(module_file).resolve().read_bytes()).hexdigest()


def tool_shas():
    return {"lock_tool_sha256": _file_sha(__file__), "eng_gates_sha256": _file_sha(gates.__file__)}


def _approval_binding(approval):
    """The approval fields the lock binds (u_approval_check_v2 result)."""
    _require(isinstance(approval, dict), "the U approval is not an object")
    keys = ("selected_candidate", "U", "compute_u_sha256", "confirmation_sha256")
    _require(all(key in approval for key in keys), "the U approval lacks %s" % (keys,))
    return {key: approval[key] for key in keys}


def partition(runs, heads):
    """{F, P, W, H, O} over the six Q1 rows from classify_segment's per-run output. Every row lands in exactly one set;
    an unexpected combination raises (never guesses)."""
    _require(isinstance(runs, dict) and len(runs) == 6 and set(heads) == set(runs),
             "the first Q segment has exactly six runs")
    sets = {"F": [], "P": [], "W": [], "H": [], "O": []}
    for run_id in sorted(runs):
        out = runs[run_id]
        klass, close, reason = out.get("class"), out.get("closeout"), out.get("stop_reason")
        _require(klass in gates.CLASSES and close in ("PASS", "PENDING", "STOP"), "an unknown class or closeout")
        _require(out.get("role") == "main", "a Q1 row is not a main row")
        _require(heads[run_id] in roster.MAIN_HEADS, "a Q1 row's head is not a main head")
        if klass == "ACCEPTED_STABILITY_FAILURE":
            _require(close == "STOP", "a stability failure is not a stop")
            sets["F"].append(run_id)
        elif close == "PASS":
            _require(klass == "ACCEPTED_PASS", "a PASS closeout without ACCEPTED_PASS")
            sets["P"].append(run_id)
        elif close == "STOP" and klass == "OTHER_STOP_REPORT" and reason == "MEMORY_LIKE_USER_RULING":
            sets["W"].append(run_id)
        elif close == "STOP":
            _require(isinstance(reason, str) and reason in gates.STOP_REASONS, "a closed stop without a stop reason")
            sets["H"].append(run_id)
        else:
            sets["O"].append(run_id)
    return sets


def _h_reason(run_id, out, head):
    return {"reason": "closed_stop", "run_id": run_id, "head": head, "class": out["class"],
            "stop_reason": out["stop_reason"]}


def decide(runs, heads):
    """The protected rule over the six recomputed Q1 rows. Returns {decision, reasons, stability_failures,
    unresolved, h_rows}."""
    sets = partition(runs, heads)
    failures = sorted(sets["F"])
    h_reasons = [_h_reason(run_id, runs[run_id], heads[run_id]) for run_id in sorted(sets["H"])]
    unresolved = {run_id: ("AWAITING_TIER_B_RULING" if run_id in sets["W"] else runs[run_id]["class"])
                  for run_id in sorted(sets["O"] + sets["W"])}
    base = {"stability_failures": failures, "unresolved": unresolved, "h_rows": sorted(sets["H"])}
    if unresolved:
        return dict(base, decision="UNRESOLVED", reasons=h_reasons)
    failing_heads = sorted({heads[run_id] for run_id in failures})
    if len(failing_heads) == 2:
        return dict(base, decision="Q-b", reasons=h_reasons)
    if len(failing_heads) == 1:
        return dict(base, decision="STOP_REPORT",
                    reasons=[{"reason": "head_discordant", "failing_head": failing_heads[0]}] + h_reasons)
    if len(sets["P"]) == 6:
        return dict(base, decision="Q-a", reasons=[])
    _require(bool(h_reasons), "no rule applies (internal)")
    return dict(base, decision="STOP_REPORT", reasons=h_reasons)


def _classify_q1(plan_raw, plan_sha256, approval, histories, rulings):
    result = gates.classify_segment(plan_raw, plan_sha256, approval, Q1, histories, rulings)
    _require(result["branch"] == "Q", "the plan is not a Q-branch plan")
    plan = sch.strict_loads(bytes(plan_raw))
    heads = {row["run_id"]: row["head"] for row in plan["segments"][Q1]["rows"]}
    return result, plan, heads


def _common(plan, plan_sha256, approval, result, histories, rulings):
    rulings = rulings or {}
    q1_results = {run: {"class": out["class"], "stop_reason": out["stop_reason"],
                        "history_sha256": digest(canonical(histories[run])),
                        "rulings_sha256": (None if run not in rulings else digest(canonical(rulings[run])))}
                  for run, out in sorted(result["runs"].items())}
    return {"contract_id": CONTRACT, "branch": "Q", "e_plan_sha256": plan_sha256, "U": plan["U"],
            "u_approval": _approval_binding(approval), "q1_roster_sha256": roster.roster_sha256(plan, Q1),
            "q1_results": q1_results, "head_discordant_stop": HEAD_DISCORDANT_STOP, **tool_shas()}


def _decided(common, plan, decision, failures, reported, ruling_sha):
    entry = roster.LOCK_DECISIONS[decision]
    record = dict(common, schema=SCHEMA_LOCK, decision=decision, grid=list(entry["grid"]),
                  fallback_step2=list(entry["fallback_step2"]), stability_failures=failures,
                  stage2_segments=list(entry["stage2_segments"]),
                  stage2_roster_sha256={seg: roster.roster_sha256(plan, seg) for seg in entry["stage2_segments"]},
                  reported_stops=reported, user_ruling_sha256=ruling_sha)
    _require(set(record) == LOCK_KEYS, "lock keys drifted")
    return record


def _check_ruling(ruling_raw, plan_sha256, pending_raw, decided):
    _require(isinstance(ruling_raw, (bytes, bytearray)), "the ruling is not bytes")
    ruling = sch.strict_loads(bytes(ruling_raw))
    _require(isinstance(ruling, dict) and set(ruling) == RULING_KEYS and ruling["schema"] == SCHEMA_RULING,
             "not a Q lock ruling record")
    _require(canonical(ruling) == bytes(ruling_raw), "the ruling is not canonical bytes")
    _require(ruling["contract_id"] == CONTRACT and ruling["matter"] == RULING_MATTER
             and ruling["e_plan_sha256"] == plan_sha256, "the ruling belongs to another contract, matter or plan")
    _require(ruling["pending_lock_sha256"] == digest(pending_raw),
             "the ruling names another pending record (the Q1 inputs changed since)")
    _require(ruling["decision"] in RULING_DECISIONS, "the ruling decision is not COMMON_Q_B or PER_HEAD_GRIDS_AMENDMENT")
    _require(isinstance(ruling["user_words_verbatim"], str) and ruling["user_words_verbatim"].strip(),
             "the ruling lacks the user's words")
    _require(isinstance(ruling["decided_at_utc"], str) and UTC_RE.fullmatch(ruling["decided_at_utc"]) is not None,
             "the ruling time is not a UTC timestamp")
    pure = (decided["decision"] == "STOP_REPORT" and not decided["unresolved"] and not decided["h_rows"]
            and len(decided["reasons"]) == 1 and decided["reasons"][0]["reason"] == "head_discordant")
    _require(pure, "a ruling applies only to a pure head-discordant stop (no closed stop, nothing unresolved)")
    _require(ruling["decision"] == "COMMON_Q_B",
             "PER_HEAD_GRIDS_AMENDMENT builds no lock: per-head grids need an amendment and a new roster")
    return digest(bytes(ruling_raw))


def build_lock(plan_raw, plan_sha256, approval, histories, rulings=None, ruling_raw=None):
    """Recompute the Q1 rows and return (canonical bytes, record): a decided lock (Q-a/Q-b) or a pending record
    (UNRESOLVED/STOP_REPORT). With `ruling_raw`, the pending record is rebuilt first and the ruling must name it."""
    result, plan, heads = _classify_q1(plan_raw, plan_sha256, approval, histories, rulings)
    decided = decide(result["runs"], heads)
    common = _common(plan, plan_sha256, approval, result, histories, rulings)
    if decided["decision"] in roster.LOCK_DECISIONS:
        _require(ruling_raw is None, "a ruling is given for a decision that needs none")
        record = _decided(common, plan, decided["decision"], decided["stability_failures"], decided["reasons"], None)
        return canonical(record), record
    pending = dict(common, schema=SCHEMA_PENDING, decision=decided["decision"], reasons=decided["reasons"],
                   stability_failures=decided["stability_failures"], unresolved=decided["unresolved"])
    _require(set(pending) == PENDING_KEYS, "pending keys drifted")
    pending_raw = canonical(pending)
    if ruling_raw is None:
        return pending_raw, pending
    ruling_sha = _check_ruling(ruling_raw, plan_sha256, pending_raw, decided)
    record = _decided(common, plan, "Q-b", decided["stability_failures"], [], ruling_sha)
    return canonical(record), record


def verify_lock(plan_raw, plan_sha256, approval, lock_raw, histories, rulings=None, ruling_raw=None):
    """The lock bytes must equal a lock rebuilt now from the same bound inputs (and ruling, if the lock names one)."""
    _require(isinstance(lock_raw, (bytes, bytearray)), "the lock is not bytes")
    record = sch.strict_loads(bytes(lock_raw))
    _require(isinstance(record, dict) and record.get("schema") == SCHEMA_LOCK,
             "not a decided Q grid lock (pending records are never admitted)")
    _require(canonical(record) == bytes(lock_raw), "the lock is not canonical bytes")
    named = record.get("user_ruling_sha256")
    _require((named is None) == (ruling_raw is None)
             and (ruling_raw is None or digest(bytes(ruling_raw)) == named), "the lock's ruling binding differs")
    rebuilt, _ = build_lock(plan_raw, plan_sha256, approval, histories, rulings, ruling_raw)
    _require(rebuilt == bytes(lock_raw), "the lock does not equal the decision recomputed from its inputs")
    return dict(record, lock_sha256=digest(bytes(lock_raw)))


def check_lock_binding(plan, plan_sha256, lock_raw, approval, segment):
    """Server-side gate check (no ledger histories on the server): the pinned lock is a decided, canonical v3 lock of
    this tool version for exactly this plan and U approval, and it unlocks `segment` with the preapproved roster. The
    full recomputation (verify_lock) and the first-lock registration happen locally before the stage-2 approval."""
    _require(isinstance(lock_raw, (bytes, bytearray)), "the lock is not bytes")
    record = sch.strict_loads(bytes(lock_raw))
    _require(isinstance(record, dict) and record.get("schema") == SCHEMA_LOCK and set(record) == LOCK_KEYS,
             "not a decided Q grid lock (pending records are never admitted)")
    _require(canonical(record) == bytes(lock_raw), "the lock is not canonical bytes")
    _require(record["contract_id"] == CONTRACT and record["branch"] == "Q" and record["e_plan_sha256"] == plan_sha256
             and record["U"] == plan.get("U") and record["u_approval"] == _approval_binding(approval),
             "the lock belongs to another plan, U or approval")
    _require(record["q1_roster_sha256"] == roster.roster_sha256(plan, Q1), "the lock's Q1 roster differs")
    entry = roster.LOCK_DECISIONS.get(record["decision"])
    _require(entry is not None and record["grid"] == list(entry["grid"])
             and record["fallback_step2"] == list(entry["fallback_step2"])
             and record["stage2_segments"] == list(entry["stage2_segments"]), "the lock's decision fields differ")
    _require(record["user_ruling_sha256"] is None or record["decision"] == "Q-b", "a ruling lock that is not Q-b")
    _require(record["head_discordant_stop"] is HEAD_DISCORDANT_STOP and record["lock_tool_sha256"] ==
             tool_shas()["lock_tool_sha256"] and record["eng_gates_sha256"] == tool_shas()["eng_gates_sha256"],
             "the lock was built by another tool version or setting")
    admits(record, plan, segment)
    return dict(record, lock_sha256=digest(bytes(lock_raw)))


def admits(lock_record, plan, segment):
    """Whether a verified lock admits rows of `segment`: one of the lock's stage-2 segments with the preapproved
    roster."""
    _require(isinstance(segment, str) and roster.SEGMENT_LOCK.get(segment) == lock_record.get("decision"),
             "the segment is not unlocked by this decision")
    _require(segment in lock_record["stage2_segments"]
             and lock_record["stage2_roster_sha256"].get(segment) == roster.roster_sha256(plan, segment),
             "the stage-2 roster differs from the one the lock preapproved")
    return True
