# -*- coding: utf-8 -*-
"""One Q lock per plan: write-once registry (package 2b; PACKAGE2B_DESIGN_ADDENDUM_V3.md section 4.4, design PASS
CODEX_REVIEW_ATTEMPT20; ENGINEERING_DECISIONS_V1 decision 7).

Storage: <ledger root>/<plan8>/QLOCK/ (beside the plan's ledger rows, owned by attempt_ledger_v2's plan folder).
- lock.json: the decided lock bytes (lock_q_grid_v3, schema skillformer_q_grid_lock_v3), created exclusively;
- ruling.json: the user's ruling bytes when the lock names one (created exclusively, before lock.json);
- lock_registration.json: {schema, plan_sha256, lock_sha256, lock_tool_sha256, user_ruling_sha256, registered_at_utc},
  created exclusively after lock.json;
- p<n>.json: pending records (skillformer_q_grid_lock_pending_v3), write-once, never registered as a lock.
Rules: an identical re-registration returns the same SHA; a byte-different lock, a lock for another plan, a pending
record offered as a lock, a lock whose ruling binding differs, or an incomplete registration (lock.json without its
registration record, or the reverse) refuses (stop and report). attempt_ledger_v2 refuses every new event on a Q1 row
once lock.json exists. Pure apart from its own files.
"""
from __future__ import annotations

import re
from datetime import datetime, timezone
from pathlib import Path

import e_attempt_schema_v2 as sch
import lock_q_grid_v3 as qlock
from formal_data_boundary_v3 import BoundaryError, canonical, digest

SCHEMA_REGISTRATION = "skillformer_q_lock_registration_v1"
REG_KEYS = frozenset({"schema", "plan_sha256", "lock_sha256", "lock_tool_sha256", "user_ruling_sha256",
                      "registered_at_utc"})
DIR_NAME = "QLOCK"
PENDING_RE = re.compile(r"p(0|[1-9][0-9]{0,4})\.json")
ALLOWED = frozenset({"lock.json", "ruling.json", "lock_registration.json"})
MAX_BYTES = 4 << 20


class RegistryError(BoundaryError):
    """A registration that is refused."""


def _require(ok, message):
    if not ok:
        raise RegistryError(message)


def folder(ledger_root, plan_sha256):
    _require(isinstance(plan_sha256, str) and re.fullmatch(r"[0-9a-f]{64}", plan_sha256) is not None,
             "plan_sha256 malformed")
    return Path(ledger_root) / plan_sha256[:8] / DIR_NAME


def _read(path):
    _require(path.is_file() and not path.is_symlink(), "registry file missing or not a plain file: %s" % path.name)
    raw = path.read_bytes()
    _require(len(raw) <= MAX_BYTES, "registry file too large: %s" % path.name)
    return raw


def _scan(base):
    names = {path.name for path in base.iterdir()} if base.is_dir() else set()
    for name in names:
        _require(name in ALLOWED or PENDING_RE.fullmatch(name) is not None, "unexpected file in the registry: " + name)
    return names


def registered(ledger_root, plan_sha256):
    """(lock bytes, lock SHA, ruling bytes | None) of the registered lock, or None when there is none. An incomplete
    or inconsistent registration refuses."""
    base = folder(ledger_root, plan_sha256)
    names = _scan(base)
    has_lock, has_reg = "lock.json" in names, "lock_registration.json" in names
    _require(has_lock == has_reg, "incomplete lock registration (interrupted write): stop and report")
    if not has_lock:
        _require("ruling.json" not in names, "a ruling file without a registered lock (interrupted write): stop and report")
        return None
    lock_raw = _read(base / "lock.json")
    reg_raw = _read(base / "lock_registration.json")
    lock = sch.strict_loads(lock_raw)
    reg = sch.strict_loads(reg_raw)
    _require(canonical(lock) == lock_raw and canonical(reg) == reg_raw, "registry files are not canonical bytes")
    _require(isinstance(reg, dict) and set(reg) == REG_KEYS and reg["schema"] == SCHEMA_REGISTRATION
             and reg["plan_sha256"] == plan_sha256 and reg["lock_sha256"] == digest(lock_raw),
             "the registration record does not name this plan and lock")
    _require(isinstance(lock, dict) and lock.get("schema") == qlock.SCHEMA_LOCK and lock.get("e_plan_sha256") ==
             plan_sha256 and lock.get("lock_tool_sha256") == reg["lock_tool_sha256"]
             and lock.get("user_ruling_sha256") == reg["user_ruling_sha256"], "the registered lock differs from its record")
    ruling_raw = None
    if reg["user_ruling_sha256"] is not None:
        ruling_raw = _read(base / "ruling.json")
        _require(digest(ruling_raw) == reg["user_ruling_sha256"], "the registered ruling differs from its record")
    return lock_raw, reg["lock_sha256"], ruling_raw


def _create(path, raw):
    with path.open("xb") as handle:
        handle.write(raw)


def register_lock(ledger_root, plan_sha256, lock_raw, ruling_raw=None, now=None):
    """Register the first decided lock of the plan; return its SHA. The caller has verified the lock with
    lock_q_grid_v3.verify_lock immediately before (q1_results_collect_v1 does)."""
    _require(isinstance(lock_raw, (bytes, bytearray)), "the lock is not bytes")
    lock_raw = bytes(lock_raw)
    lock = sch.strict_loads(lock_raw)
    _require(isinstance(lock, dict) and lock.get("schema") == qlock.SCHEMA_LOCK and canonical(lock) == lock_raw,
             "only a decided, canonical v3 lock is registered (pending records never are)")
    _require(lock.get("e_plan_sha256") == plan_sha256, "the lock belongs to another plan")
    named = lock.get("user_ruling_sha256")
    _require((named is None) == (ruling_raw is None) and (ruling_raw is None or digest(bytes(ruling_raw)) == named),
             "the lock's ruling binding differs from the ruling given")
    existing = registered(ledger_root, plan_sha256)
    if existing is not None:
        _require(existing[0] == lock_raw, "a byte-different lock is already registered for this plan (one lock per "
                                          "plan): stop and report")
        return existing[1]
    base = folder(ledger_root, plan_sha256)
    _require(base.parent.is_dir(), "the plan has no ledger folder (register the plan first)")
    base.mkdir(exist_ok=True)
    if ruling_raw is not None:
        _create(base / "ruling.json", bytes(ruling_raw))
    _create(base / "lock.json", lock_raw)
    stamp = (now or datetime.now(timezone.utc)).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
    reg = {"schema": SCHEMA_REGISTRATION, "plan_sha256": plan_sha256, "lock_sha256": digest(lock_raw),
           "lock_tool_sha256": lock["lock_tool_sha256"], "user_ruling_sha256": named, "registered_at_utc": stamp}
    _create(base / "lock_registration.json", canonical(reg))
    return digest(lock_raw)


def record_pending(ledger_root, plan_sha256, pending_raw):
    """Keep a pending record write-once as the next p<n>.json (a byte-identical latest record is not repeated).
    Returns (name, SHA)."""
    _require(isinstance(pending_raw, (bytes, bytearray)), "the pending record is not bytes")
    pending_raw = bytes(pending_raw)
    record = sch.strict_loads(pending_raw)
    _require(isinstance(record, dict) and record.get("schema") == qlock.SCHEMA_PENDING
             and canonical(record) == pending_raw and record.get("e_plan_sha256") == plan_sha256,
             "not a canonical v3 pending record of this plan")
    base = folder(ledger_root, plan_sha256)
    _require(base.parent.is_dir(), "the plan has no ledger folder (register the plan first)")
    base.mkdir(exist_ok=True)
    numbers = sorted(int(PENDING_RE.fullmatch(name).group(1)) for name in _scan(base) if PENDING_RE.fullmatch(name))
    _require(numbers == list(range(len(numbers))), "pending records have a gap")
    if numbers and _read(base / ("p%d.json" % numbers[-1])) == pending_raw:
        return "p%d.json" % numbers[-1], digest(pending_raw)
    name = "p%d.json" % len(numbers)
    _create(base / name, pending_raw)
    return name, digest(pending_raw)
