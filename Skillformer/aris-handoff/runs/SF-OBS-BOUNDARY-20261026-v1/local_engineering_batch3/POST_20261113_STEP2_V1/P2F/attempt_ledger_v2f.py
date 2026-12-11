# -*- coding: utf-8 -*-
"""Attempt ledger v2f (package 2f, 2026-11-16; PACKAGE2F_LAUNCH_FIX_DESIGN_V3.md section 1.1, design PASS
CODEX_REVIEW_ATTEMPT42). Derived from the frozen attempt_ledger_v2 (925e045e...) by
P2F_BUILD_PARTS/derive_ledger_v2f.py. Additions, and nothing else:
- launch_withdrawn_on_proof: a second writer of the EXISTING event "launch_withdrawn". The frozen writer
  launch_withdrawn (kept unchanged) admits it only when the launch made no SSH call; this one admits it when an SSH
  call was made but non-start is proven, by either
  (a) the remote never-started proof accepted by accept v17f (schema skillformer_a4_detached_never_started_v1, phase
      PIDFD_PREFLIGHT, task root absent, no marker child); action_record_sha256 = the launch SUMMARY SHA that carries
      it (gate v26f and finish_proven_withdraw_v1, both through common v26f proven_withdraw); or
  (b) a pinned recovery record (schema skillformer_s2_nonstart_recovery_v1, written by recover_nonstart_v1);
      action_record_sha256 = the record's SHA.
  In both cases, as with the frozen writer, the attempt never entered the history: the history bytes are unchanged
  and pending_launch becomes null. The two writers are told apart only by what action_record_sha256 pins.
- last_transition: the row's current transition record, read after state() verified every version and the chain.
LEDGER_VERSION stays "attempt_ledger_v2" (it names the on-disk format, which is unchanged), so LEDGER_OWNER.json
stays valid and every module that imports the frozen attempt_ledger_v2 reads rows written here as ordinary
withdrawals. The frozen v2 text (including its own docstring's description of launch_withdrawn) follows unchanged.

Attempt ledger, version 2: the single producer of batch-E attempt histories (package 2b, 2026-11-14;
PACKAGE2B_DESIGN_ADDENDUM_V3.md sections 2, 4.4, 7; design PASS CODEX_REVIEW_ATTEMPT20). Derived from the frozen
attempt_ledger_v1 (dc298e92..., which keeps the pre-U calibration plan) by P2B_BUILD_PARTS/derive_attempt_ledger_v2.py.
Changes, and nothing else:
- imports e_attempt_schema_v2 and eng_gates_v3 (roster v2: plan schema skillformer_e_plan_v3, segment Q1c);
- E plans only: a calibration identity (plan schema skillformer_ucal_plan_v1) is refused, so the calibration plan keeps
  its single producer attempt_ledger_v1 (v1 in turn refuses v3 E identities through schema v1);
- plan-folder ownership: register_plan creates <root>/<plan8>/LEDGER_OWNER.json exclusively on the plan's first row
  (or requires it to name this ledger version and plan); every read and write requires it. A folder without it, or
  owned by another version, is refused;
- first-lock freeze (design 4.4): once <root>/<plan8>/QLOCK/lock.json exists (q_lock_registry_v1), every new event on a
  Q1 row is refused (stop and report). A lock exists only when no Q1 row is unresolved, so no lawful event is lost.
Transitions, storage, chain checks and event rules are v1's.

v1 text follows.

The single producer of step-2 attempt histories (package 2a; PACKAGE2_DESIGN_ADDENDUM_V2 section 3.7, design PASS
CODEX_REVIEW_ATTEMPT14; carry-forward P2_DESIGN_CARRY_FORWARD_V1 items 2, 6, 7).

Purpose
- Every skillformer_e_attempt_history_v1 that eng_gates_v2, compute_u_v4 (via build_u_inputs_v1) or a stage v19
  continuation record reads is written here and nowhere else. Callers: prepare_step2_v1 (register_plan), executor v15
  (register_launch right before the launch action's single SSH call; launch_withdrawn only when its action record
  proves zero launch SSH calls), accept v16 (stage1, stage1_transport), accept_evidence_v1 (stage2, stage2_transport).
  Ledger writes are serialized by the executor's single-occupancy rule; this module adds an exclusive lock file per row
  as a second guard and never waits for it.
- Pure apart from its own files: standard library, e_attempt_schema_v1, eng_gates_v2 (validate_history with the
  registered retry limit, requeue_eligible) and formal_data_boundary_v3 (canonical, digest). No network, no torch.

Storage (write-once; nothing is ever edited or removed)
- <root>/<plan8>/<run_id>/h<n>.json: canonical history version n, validated with eng_gates_v2.validate_history (with
  the row's registered tier-B rulings) before it is written.
- <root>/<plan8>/<run_id>/t<n>.json: canonical transition record (schema skillformer_attempt_ledger_transition_v1):
  {schema, plan_sha256, run_id, n, event, attempt_id|null, request_sha256|null, action_entry|null,
   action_record_sha256|null, previous_history_sha256|null, previous_transition_sha256|null, history_sha256,
   pending_launch {attempt_id, request_sha256, launch_entry, launch_record_sha256}|null}.
  n = 0 is register_plan (both previous SHAs null); every later t<n> names the exact bytes of h<n-1> and t<n-1>.
- Current state = the highest n; every version from 0 to n must be present as a pair and its chain intact. A missing
  pair member, an extra file, a gap, an edited byte or a broken chain refuses (stop and report). h<n> is written before
  t<n>; an h<n> without its t<n> (an interrupted write) also refuses, so no half-written event is ever read as state.

State = (history, pending_launch) (carry-forward item 2): history bytes do not change at register_launch, but the row
then reads as PENDING, never as an empty launchable row. Every admission check uses both.

Events (rows are the current last attempt A with attempt id a; anything else refuses):
- register_plan: no ledger for the row -> h0 = explicit empty history, pending null.
- register_launch(a, r): pending null, history requeue-eligible (eng_gates_v2.requeue_eligible with the rulings), a and r
  absent from the history -> history unchanged, pending {a, r, entry}.
- launch_withdrawn(a): pending.a == a and the launch action's own record counts zero launch SSH calls -> unchanged,
  pending null. A launch SSH call that was made (failed, timed out) is never withdrawn: it stays pending until a
  readback.
- stage1(a, S): pending.a == a -> append {a, r, stage1 S, stage2 null, transport false}, pending null; or, when the last
  attempt is a with stage1 null and transport true (an earlier stage-1 transport failure) -> replace it with stage1 S.
- stage1_transport(a): pending.a == a -> append {a, r, stage1 null, transport true}, pending null; or the last attempt is
  already that record -> keep it (a new version with the same history, the transition recorded).
- stage2(a, X, ...): pending null and the last attempt is a with stage1 COMPLETE/FAILED and stage2 null (transport true
  or false) -> replace: transport false, stage2 X with evidence_rereads_used 0; or the last attempt is a with stage2
  EVIDENCE_INCOMPLETE and rereads 0 (the reread) -> replace with stage2 X and rereads 1. failure / gate_inputs come
  from the caller's VERIFIED artifacts v8 result and are re-validated by the schema.
- stage2_transport(a): last attempt a with stage1 COMPLETE/FAILED and stage2 null -> replace with transport true; last
  attempt a with stage2 EVIDENCE_INCOMPLETE and rereads 0 -> history unchanged (a transport failure never overwrites a
  stage-2 result and never consumes the reread), the transition recorded.
Replacements keep attempt_id and request_sha256: a readback, reread or transport outcome never creates an attempt.
UNKNOWN and NEVER_STARTED keep stage2 null (the schema refuses anything else); nothing here resolves UNKNOWN or an
unevidenced pending launch (carry-forward item 6).
"""
from __future__ import annotations

import copy
import json
import os
import re
from pathlib import Path

import e_attempt_schema_v2 as sch
import eng_gates_v3 as gates
from formal_data_boundary_v3 import BoundaryError, canonical, digest

SCHEMA_TRANSITION = "skillformer_attempt_ledger_transition_v1"
TRANSITION_KEYS = frozenset({"schema", "plan_sha256", "run_id", "n", "event", "attempt_id", "request_sha256",
                             "action_entry", "action_record_sha256", "previous_history_sha256",
                             "previous_transition_sha256", "history_sha256", "pending_launch"})
PENDING_KEYS = frozenset({"attempt_id", "request_sha256", "launch_entry", "launch_record_sha256"})
EVENTS = ("register_plan", "register_launch", "launch_withdrawn", "stage1", "stage1_transport", "stage2",
          "stage2_transport")
FILE_RE = re.compile(r"([ht])(0|[1-9][0-9]{0,5})\.json")
MAX_VERSIONS = 4096
MAX_FILE_BYTES = 8 << 20
LOCK_NAME = ".lock"
OWNER_NAME = "LEDGER_OWNER.json"
OWNER_SCHEMA = "skillformer_attempt_ledger_owner_v1"
LEDGER_VERSION = "attempt_ledger_v2"
QLOCK_FILE = ("QLOCK", "lock.json")
FROZEN_AFTER_LOCK = "Q1"
NEVER_STARTED_PROOF_SCHEMA = "skillformer_a4_detached_never_started_v1"  # v2f
RECOVERY_SCHEMA = "skillformer_s2_nonstart_recovery_v1"  # v2f
RECOVERY_KEYS = frozenset({"schema", "launch_entry", "launch_plan_sha256", "e_plan_sha256", "summary_sha256",
                           "stdout_sha256", "remote_error", "remote_v18_sha256", "readbacks", "probe", "rows",
                           "tool_sha256", "user_decision", "created_at_utc"})  # v2f


class LedgerError(BoundaryError):
    """A ledger fault or a refused event: stop and report. Never a training decision."""


def _require(ok, message):
    if not ok:
        raise LedgerError(message)


def _is_sha(value):
    return isinstance(value, str) and sch.SHA_RE.fullmatch(value) is not None


def _pending(value):
    if value is None:
        return None
    _require(isinstance(value, dict) and set(value) == PENDING_KEYS, "pending_launch keys differ")
    _require(isinstance(value["attempt_id"], str) and _is_sha(value["request_sha256"])
             and sch._is_entry(value["launch_entry"]) and _is_sha(value["launch_record_sha256"]),
             "pending_launch fields malformed")
    return dict(value)


def _rulings_present(history, rulings):
    """The row's rulings restricted to those whose exact accepted failure record is present in this (possibly older)
    version. A ruling is given for an accepted tier-B failure; an earlier version may not yet contain the attempt, or
    may hold it before its failure was accepted (stage 1 only, transport, incomplete evidence). Such a version cannot
    have a later attempt after it (OPEN is last-only), so it needs no ruling. The full set is still validated against
    the current version by state(), which refuses any ruling that does not match it."""
    if rulings is None:
        return None
    _require(isinstance(rulings, dict), "tier-B rulings are not an object")
    failures = {}
    if isinstance(history, dict) and isinstance(history.get("attempts"), list):
        for attempt in history["attempts"]:
            if isinstance(attempt, dict) and isinstance(attempt.get("failure"), dict):
                failures[attempt.get("attempt_id")] = attempt["failure"].get("record_sha256")
    return {key: value for key, value in rulings.items()
            if key in failures and isinstance(value, dict) and value.get("failure_record_sha256") == failures[key]}



def _check_proof(proof, entry, record_sha256, e_plan_sha256, run_id, attempt_id):
    """v2f: proof (a) the exact accepted remote never-started proof, or (b) a pin {path, sha256} of a recovery record
    whose canonical bytes hash to record_sha256 and that names this launch entry, this E plan and this row's attempt."""
    _require(isinstance(proof, dict), "the non-start proof is not an object")
    if proof.get("schema") == NEVER_STARTED_PROOF_SCHEMA:
        _require(set(proof) == {"schema", "phase", "task_root_absent", "marker_child_spawned"}
                 and proof["phase"] == "PIDFD_PREFLIGHT" and proof["task_root_absent"] is True
                 and proof["marker_child_spawned"] is False, "the remote never-started proof differs")
        return "remote_proof"
    _require(set(proof) == {"path", "sha256"} and _is_sha(proof["sha256"]) and proof["sha256"] == record_sha256,
             "the proof is neither the remote never-started proof nor a pin of this recovery record")
    path = Path(proof["path"])
    _require(path.is_file() and not path.is_symlink(), "the recovery record is missing or not a plain file")
    raw = path.read_bytes()
    _require(len(raw) <= MAX_FILE_BYTES and digest(raw) == record_sha256, "the recovery record bytes differ")
    try:
        record = sch.strict_loads(raw)
    except sch.AttemptSchemaError as exc:
        raise LedgerError("the recovery record is not strict JSON: %s" % exc) from exc
    _require(isinstance(record, dict) and raw == canonical(record) and set(record) == RECOVERY_KEYS
             and record["schema"] == RECOVERY_SCHEMA, "the recovery record keys, schema or form differ")
    _require(record["launch_entry"] == entry and record["e_plan_sha256"] == e_plan_sha256,
             "the recovery record names another launch or plan")
    _require(isinstance(record["rows"], dict) and record["rows"].get(run_id) == attempt_id,
             "the recovery record does not name this row's attempt")
    return "recovery_record"


class Ledger:
    """One plan's ledger. `plan_schema`, `plan_sha256`, `segment`, `attention` and `q_lock_sha256` (null outside
    lock-gated E segments) bind every identity and record; rows are plan row dicts (e_roster_v1 shape)."""

    def __init__(self, root, plan_schema, plan_sha256, segment, attention, q_lock_sha256=None):
        _require(_is_sha(plan_sha256), "plan_sha256 malformed")
        _require(q_lock_sha256 is None or _is_sha(q_lock_sha256), "q_lock_sha256 malformed")
        self.root = Path(root)
        self.plan_schema, self.plan_sha256 = plan_schema, plan_sha256
        self.segment, self.attention, self.q_lock_sha256 = segment, attention, q_lock_sha256
        self.base = self.root / plan_sha256[:8]
        _require(plan_schema == sch.roster.PLAN_SCHEMA_E, "attempt_ledger_v2 keeps batch-E plans only (v3)")

    # -- ownership (v2) ---------------------------------------------------------------------------------------------
    def _owner_record(self):
        return {"schema": OWNER_SCHEMA, "ledger": LEDGER_VERSION, "plan_sha256": self.plan_sha256}

    def _check_owner(self, create=False):
        path = self.base / OWNER_NAME
        if create and not path.exists():
            self.base.mkdir(parents=True, exist_ok=True)
            try:
                with path.open("xb") as handle:
                    handle.write(canonical(self._owner_record()))
            except FileExistsError:
                pass
        _require(path.is_file() and not path.is_symlink(), "the plan folder has no attempt_ledger_v2 owner record")
        _require(path.read_bytes() == canonical(self._owner_record()),
                 "the plan folder is owned by another ledger version or plan")

    def _check_not_frozen(self):
        if self.segment == FROZEN_AFTER_LOCK:
            _require(not self.base.joinpath(*QLOCK_FILE).exists(),
                     "a Q lock is registered for this plan: Q1 rows take no new event (stop and report)")

    # -- identity and paths ---------------------------------------------------------------------------------------
    def identity(self, row):
        try:
            return sch.history_identity(self.plan_schema, self.plan_sha256, self.segment, row, self.attention)
        except sch.AttemptSchemaError as exc:
            raise LedgerError("the row has no registered identity: %s" % exc) from exc

    def _dir(self, row):
        return self.base / self.identity(row)["run_id"]

    # -- reading ----------------------------------------------------------------------------------------------------
    def _read(self, path):
        _require(path.is_file() and not path.is_symlink(), "ledger file missing or not a plain file: %s" % path.name)
        raw = path.read_bytes()
        _require(len(raw) <= MAX_FILE_BYTES, "ledger file too large: %s" % path.name)
        try:
            return raw, sch.strict_loads(raw)
        except sch.AttemptSchemaError as exc:
            raise LedgerError("ledger file is not canonical strict JSON (%s): %s" % (path.name, exc)) from exc

    def _check_transition(self, record, run_id, n):
        _require(isinstance(record, dict) and set(record) == TRANSITION_KEYS
                 and record["schema"] == SCHEMA_TRANSITION, "transition record keys or schema differ (t%d)" % n)
        _require(record["plan_sha256"] == self.plan_sha256 and record["run_id"] == run_id
                 and type(record["n"]) is int and record["n"] == n, "transition record names another plan/row/n")
        _require(record["event"] in EVENTS, "transition event is not registered")
        _require((n == 0) == (record["event"] == "register_plan"), "register_plan is exactly version 0")
        for key in ("request_sha256", "action_record_sha256"):
            _require(record[key] is None or _is_sha(record[key]), "transition %s malformed" % key)
        _require(record["action_entry"] is None or sch._is_entry(record["action_entry"]), "action_entry malformed")
        _require(record["attempt_id"] is None or isinstance(record["attempt_id"], str), "attempt_id malformed")
        _require(_is_sha(record["history_sha256"]), "history_sha256 malformed")
        _pending(record["pending_launch"])

    def state(self, row, rulings=None):
        """(history, pending_launch | None, n) of the row's current version, every version and the chain verified.
        `rulings` = the row's registered tier-B rulings {attempt_id: ruling} or None."""
        identity = self.identity(row)
        self._check_owner()
        folder = self._dir(row)
        _require(folder.is_dir(), "no ledger for row %s (register_plan first; never read as empty)" % identity["run_id"])
        names = {}
        for path in folder.iterdir():
            if path.name == LOCK_NAME:
                continue
            match = FILE_RE.fullmatch(path.name)
            _require(match is not None, "unexpected file in the ledger: %s" % path.name)
            names.setdefault(int(match.group(2)), set()).add(match.group(1))
        _require(names and len(names) <= MAX_VERSIONS, "ledger has no version")
        top = max(names)
        _require(sorted(names) == list(range(top + 1)), "ledger versions have a gap")
        _require(all(kinds == {"h", "t"} for kinds in names.values()),
                 "a ledger version lacks its history or transition (interrupted write): stop and report")
        prev_h = prev_t = None
        history = pending = None
        for n in range(top + 1):
            h_raw, history = self._read(folder / ("h%d.json" % n))
            t_raw, record = self._read(folder / ("t%d.json" % n))
            self._check_transition(record, identity["run_id"], n)
            _require(record["history_sha256"] == digest(h_raw), "t%d does not name h%d's bytes" % (n, n))
            _require(record["previous_history_sha256"] == prev_h and record["previous_transition_sha256"] == prev_t,
                     "ledger chain broken at version %d" % n)
            try:
                history = gates.validate_history(history, identity, _rulings_present(history, rulings))
            except BoundaryError as exc:
                raise LedgerError("h%d is not a valid history: %s" % (n, exc)) from exc
            if n == 0:
                _require(history["attempts"] == [], "version 0 is not the explicit empty history")
            pending = _pending(record["pending_launch"])
            prev_h, prev_t = digest(h_raw), digest(t_raw)
        try:  # the full ruling set must name attempts of the current version only
            history = gates.validate_history(history, identity, rulings)
        except BoundaryError as exc:
            raise LedgerError("the current version refuses the given rulings: %s" % exc) from exc
        return history, pending, top

    def launchable(self, row, rulings=None):
        """True only when no launch is pending and the history is requeue-eligible (carry-forward item 2)."""
        history, pending, _ = self.state(row, rulings)
        if pending is not None:
            return False
        return gates.requeue_eligible(history, self.identity(row), rulings) is True

    # -- writing ----------------------------------------------------------------------------------------------------
    def _write(self, row, history, event, rulings, *, attempt_id=None, request_sha256=None, action_entry=None,
               action_record_sha256=None, pending=None, first=False):
        identity = self.identity(row)
        self._check_owner(create=first)
        self._check_not_frozen()
        folder = self._dir(row)
        try:
            checked = gates.validate_history(history, identity, rulings)
        except BoundaryError as exc:
            raise LedgerError("the new history version is invalid: %s" % exc) from exc
        if first:
            _require(not folder.exists(), "the row already has a ledger (register_plan is once only)")
            folder.mkdir(parents=True)
            n, prev_h, prev_t = 0, None, None
        else:
            _, _, top = self.state(row, rulings)
            n = top + 1
            prev_h = digest((folder / ("h%d.json" % top)).read_bytes())
            prev_t = digest((folder / ("t%d.json" % top)).read_bytes())
        h_raw = canonical(checked)
        record = {"schema": SCHEMA_TRANSITION, "plan_sha256": self.plan_sha256, "run_id": identity["run_id"],
                  "n": n, "event": event, "attempt_id": attempt_id, "request_sha256": request_sha256,
                  "action_entry": action_entry, "action_record_sha256": action_record_sha256,
                  "previous_history_sha256": prev_h, "previous_transition_sha256": prev_t,
                  "history_sha256": digest(h_raw), "pending_launch": _pending(pending)}
        self._check_transition(record, identity["run_id"], n)
        lock = folder / LOCK_NAME
        try:
            fd = os.open(str(lock), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        except FileExistsError as exc:
            raise LedgerError("ledger row is locked by another writer (stop and report)") from exc
        try:
            with (folder / ("h%d.json" % n)).open("xb") as handle:
                handle.write(h_raw)
                handle.flush()
                os.fsync(handle.fileno())
            with (folder / ("t%d.json" % n)).open("xb") as handle:
                handle.write(canonical(record))
                handle.flush()
                os.fsync(handle.fileno())
        finally:
            os.close(fd)
            lock.unlink()
        return copy.deepcopy(checked), _pending(pending), n

    def _attempt(self, row, attempt_id, request_sha256, stage1, transport):
        return {"schema": sch.SCHEMA_ATTEMPT, "identity": self.identity(row), "attempt_id": attempt_id,
                "request_sha256": request_sha256, "q_lock_sha256": self.q_lock_sha256, "transport_failed": transport,
                "stage1": stage1, "stage2": None, "failure": None, "gate_inputs": None}

    @staticmethod
    def _action(entry, record_sha256):
        _require(sch._is_entry(entry), "action entry malformed")
        _require(_is_sha(record_sha256), "action record SHA malformed")

    # -- events -----------------------------------------------------------------------------------------------------
    def register_plan(self, row):
        history = sch.make_history(self.identity(row), [])
        return self._write(row, history, "register_plan", None, first=True)

    def register_launch(self, row, attempt_id, request_sha256, launch_entry, launch_record_sha256, rulings=None):
        self._action(launch_entry, launch_record_sha256)
        history, pending, _ = self.state(row, rulings)
        _require(pending is None, "a launch is already pending for this row")
        _require(gates.requeue_eligible(history, self.identity(row), rulings) is True,
                 "the row is not requeue-eligible (a decided or open row is never launched)")
        _require(isinstance(attempt_id, str) and attempt_id.endswith(self.identity(row)["run_id"])
                 and _is_sha(request_sha256), "attempt id or request SHA malformed")
        _require(all(a["attempt_id"] != attempt_id and a["request_sha256"] != request_sha256
                     for a in history["attempts"]), "the attempt id or request SHA repeats an earlier attempt")
        pend = {"attempt_id": attempt_id, "request_sha256": request_sha256, "launch_entry": launch_entry,
                "launch_record_sha256": launch_record_sha256}
        return self._write(row, history, "register_launch", rulings, attempt_id=attempt_id,
                           request_sha256=request_sha256, action_entry=launch_entry,
                           action_record_sha256=launch_record_sha256, pending=pend)

    def launch_withdrawn(self, row, attempt_id, action_entry, action_record_sha256, launch_ssh_calls, rulings=None):
        self._action(action_entry, action_record_sha256)
        history, pending, _ = self.state(row, rulings)
        _require(pending is not None and pending["attempt_id"] == attempt_id, "no pending launch of this attempt")
        _require(type(launch_ssh_calls) is int and launch_ssh_calls == 0,
                 "a launch whose SSH call was made is never withdrawn (it stays pending until a readback)")
        return self._write(row, history, "launch_withdrawn", rulings, attempt_id=attempt_id,
                           request_sha256=pending["request_sha256"], action_entry=action_entry,
                           action_record_sha256=action_record_sha256, pending=None)

    def _last(self, history, attempt_id):
        _require(history["attempts"], "the row has no attempt")
        last = history["attempts"][-1]
        _require(last["attempt_id"] == attempt_id, "the event names another attempt than the row's last")
        return last

    def stage1(self, row, attempt_id, stage1, action_entry, action_record_sha256, rulings=None):
        self._action(action_entry, action_record_sha256)
        _require(isinstance(stage1, dict) and stage1.get("readback_entry") == action_entry,
                 "stage1 must name this readback entry")
        history, pending, _ = self.state(row, rulings)
        new = copy.deepcopy(history)
        if pending is not None:
            _require(pending["attempt_id"] == attempt_id, "stage 1 of another attempt than the pending launch")
            request = pending["request_sha256"]
            new["attempts"].append(self._attempt(row, attempt_id, request, dict(stage1), False))
        else:
            last = self._last(history, attempt_id)
            _require(last["transport_failed"] and last["stage1"] is None,
                     "stage 1 is already recorded for this attempt")
            request = last["request_sha256"]
            new["attempts"][-1] = self._attempt(row, attempt_id, request, dict(stage1), False)
        return self._write(row, new, "stage1", rulings, attempt_id=attempt_id, request_sha256=request,
                           action_entry=action_entry, action_record_sha256=action_record_sha256)

    def stage1_transport(self, row, attempt_id, action_entry, action_record_sha256, rulings=None):
        self._action(action_entry, action_record_sha256)
        history, pending, _ = self.state(row, rulings)
        new = copy.deepcopy(history)
        if pending is not None:
            _require(pending["attempt_id"] == attempt_id, "stage-1 transport of another attempt than the pending launch")
            request = pending["request_sha256"]
            new["attempts"].append(self._attempt(row, attempt_id, request, None, True))
        else:
            last = self._last(history, attempt_id)
            _require(last["transport_failed"] and last["stage1"] is None,
                     "a stage-1 transport failure after stage 1 was recorded is refused")
            request = last["request_sha256"]
        return self._write(row, new, "stage1_transport", rulings, attempt_id=attempt_id, request_sha256=request,
                           action_entry=action_entry, action_record_sha256=action_record_sha256)

    def stage2(self, row, attempt_id, status, action_entry, summary_sha256, action_record_sha256, *, failure=None,
               gate_inputs=None, rulings=None):
        """`failure` / `gate_inputs` are artifacts v8's verified failure projection / gate projection (never a claim);
        the schema re-validates them for the given status."""
        self._action(action_entry, action_record_sha256)
        history, pending, _ = self.state(row, rulings)
        _require(pending is None, "a launch is pending; stage 2 is refused")
        last = self._last(history, attempt_id)
        stage1 = last["stage1"]
        _require(stage1 is not None and stage1["status"] in ("COMPLETE", "FAILED"),
                 "stage 2 needs a stage-1 COMPLETE or FAILED")
        if last["stage2"] is None:
            rereads = 0
        else:
            _require(last["stage2"]["status"] == "EVIDENCE_INCOMPLETE"
                     and last["stage2"]["evidence_rereads_used"] == 0,
                     "stage 2 is decided for this attempt (no further evidence readback)")
            rereads = 1
        record = copy.deepcopy(last)
        record["transport_failed"] = False
        record["stage2"] = {"status": status, "evidence_entry": action_entry, "summary_sha256": summary_sha256,
                            "evidence_rereads_used": rereads}
        record["failure"] = copy.deepcopy(failure)
        record["gate_inputs"] = copy.deepcopy(gate_inputs)
        try:
            sch.validate_attempt(record)
        except sch.AttemptSchemaError as exc:
            raise LedgerError("the stage-2 record is invalid: %s" % exc) from exc
        new = copy.deepcopy(history)
        new["attempts"][-1] = record
        return self._write(row, new, "stage2", rulings, attempt_id=attempt_id, request_sha256=last["request_sha256"],
                           action_entry=action_entry, action_record_sha256=action_record_sha256)

    def stage2_transport(self, row, attempt_id, action_entry, action_record_sha256, rulings=None):
        self._action(action_entry, action_record_sha256)
        history, pending, _ = self.state(row, rulings)
        _require(pending is None, "a launch is pending; stage-2 transport is refused")
        last = self._last(history, attempt_id)
        stage1 = last["stage1"]
        _require(stage1 is not None and stage1["status"] in ("COMPLETE", "FAILED"),
                 "a stage-2 transport failure needs a stage-1 COMPLETE or FAILED")
        new = copy.deepcopy(history)
        if last["stage2"] is None:
            new["attempts"][-1]["transport_failed"] = True
        else:
            _require(last["stage2"]["status"] == "EVIDENCE_INCOMPLETE"
                     and last["stage2"]["evidence_rereads_used"] == 0,
                     "stage 2 is decided for this attempt (no further evidence readback)")
            # history unchanged: a transport failure never overwrites a stage-2 result nor consumes the reread
        return self._write(row, new, "stage2_transport", rulings, attempt_id=attempt_id,
                           request_sha256=last["request_sha256"], action_entry=action_entry,
                           action_record_sha256=action_record_sha256)

    # -- v2f: withdrawal on proof of non-start (package 2f, design V3 section 1.1) --------------------------------
    def last_transition(self, row, rulings=None):
        """The row's current transition record; state() verifies every version and the chain first."""
        _, _, top = self.state(row, rulings)
        _, record = self._read(self._dir(row) / ("t%d.json" % top))
        return record

    def launch_withdrawn_on_proof(self, row, attempt_id, action_entry, action_record_sha256, proof, rulings=None):
        """Writes the existing event launch_withdrawn for a launch whose SSH call was made but whose non-start is
        proven (module docstring). Only the launch's own entry withdraws its own pending launch."""
        self._action(action_entry, action_record_sha256)
        history, pending, _ = self.state(row, rulings)
        _require(pending is not None and pending["attempt_id"] == attempt_id, "no pending launch of this attempt")
        _require(pending["launch_entry"] == action_entry, "only the launch's own entry withdraws its pending launch")
        _require(all(a["attempt_id"] != attempt_id for a in history["attempts"]),
                 "the pending attempt id is already in the history")
        _check_proof(proof, action_entry, action_record_sha256, self.plan_sha256, self.identity(row)["run_id"],
                     attempt_id)
        return self._write(row, history, "launch_withdrawn", rulings, attempt_id=attempt_id,
                           request_sha256=pending["request_sha256"], action_entry=action_entry,
                           action_record_sha256=action_record_sha256, pending=None)


def current_history_bytes(ledger, row, rulings=None):
    """(canonical bytes, sha256) of the row's current history version, for continuation records and the U bundle."""
    history, pending, _ = ledger.state(row, rulings)
    raw = canonical(history)
    return raw, digest(raw), pending


def _self_check():
    return json.dumps({"events": EVENTS, "schema": SCHEMA_TRANSITION})


if __name__ == "__main__":
    print(_self_check())
