"""Generic-coexistence gate for the fixed v0b04 failure-evidence readback."""
from __future__ import annotations

import hashlib
import json
import sys
import types
from pathlib import Path


HERE = Path(__file__).resolve().parent
GATE_V1_SHA256 = "a80465cd735718929452c2ec23deed8672b4572db8766c562d53b5bd1223811b"
EVIDENCE_SHA256 = "c51cd450bf5b1386b23bb060ef62d7f42a248addcd10a1c43615d5a25fee1d75"
APPROVAL_SCHEMA = "skillformer_v0b04_failure_evidence_readback_user_approval_v2_generic_coexistence"
REPLY_BASENAME = "OTHER_MAINLINE_REPLY_V1.md"


def _load_exact(path, wanted_sha, name):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != wanted_sha:
        raise RuntimeError("pinned dependency SHA-256 mismatch: " + path.name)
    module = types.ModuleType(name)
    module.__file__ = str(path)
    module.__package__ = ""
    module.__loader__ = None
    sys.modules[name] = module
    try:
        exec(compile(raw, str(path), "exec"), module.__dict__)
    except BaseException:
        if sys.modules.get(name) is module:
            del sys.modules[name]
        raise
    return module


_v1 = _load_exact(HERE / "update_v0b04_failure_evidence_readback_gate_v1.py",
                  GATE_V1_SHA256, "_skillformer_v0b04_readback_gate_v1_for_v2")
_evidence = _load_exact(HERE / "generic_coexistence_evidence_v1.py",
                        EVIDENCE_SHA256, "_skillformer_v0b04_readback_evidence_v1")
Refused = _v1.Refused
require = _v1.require
valid_sha = _v1.valid_sha
base = _v1.base

APPROVAL_KEYS = frozenset(set(_v1.APPROVAL_KEYS) | set(_evidence.APPROVAL_FIELDS))


def validate_coexistence(value):
    try:
        decision = _evidence.validate_approval_fields(value)
        if decision is not None:
            path = Path(value["coexistence_decision_path"])
            reply = path.with_name(REPLY_BASENAME)
            require(reply.is_file() and not reply.is_symlink()
                    and 0 < reply.stat().st_size <= 1 << 20,
                    "coexistence reply file missing/non-plain/over cap")
            raw = reply.read_bytes()
            require(hashlib.sha256(raw).hexdigest()
                    == decision["other_mainline_reply_sha256"],
                    "actual coexistence reply file SHA differs")
        return decision
    except _evidence.CoexistenceEvidenceError as exc:
        raise Refused(str(exc)) from exc


def read_approval(path):
    value, raw = _v1.read_json(path, "failure-evidence approval")
    require(set(value) == set(APPROVAL_KEYS) and value["schema"] == APPROVAL_SCHEMA,
            "failure-evidence approval fields differ")
    require(value["attempt_number"] == 1
            and isinstance(value["user_approval_verbatim"], str)
            and value["user_approval_verbatim"].strip()
            and isinstance(value["occupancy_window_id"], str)
            and _v1.WINDOW_ID.fullmatch(value["occupancy_window_id"]) is not None
            and value["occupancy_hold_user_guaranteed"] is True
            and value["occupancy_released_user_confirmed"] is False
            and type(value[
                "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed"]) is int
            and value[
                "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed"] >= 20,
            "failure-evidence approval/active-hold facts differ")
    validate_coexistence(value)
    require(all(valid_sha(value[key]) for key in (
        "request_document_sha256", "runner_sha256", "script_sha256",
        "review_response_sha256")) and value["review_status"] == "PASS",
        "failure-evidence approval bindings/review differ")
    return value, raw


_v1.APPROVAL_SCHEMA = APPROVAL_SCHEMA
_v1.APPROVAL_KEYS = APPROVAL_KEYS
_v1.read_approval = read_approval
_v1.__file__ = __file__
_configure_base_v1 = _v1.configure_base


def configure_base():
    _configure_base_v1()
    base.AUDIT_SCHEMA = "skillformer_v0b04_failure_evidence_readback_gate_audit_v2_generic_coexistence"
    base.__file__ = __file__


_v1.configure_base = configure_base


def __getattr__(name):
    return getattr(_v1, name)


def run(argv=None):
    return _v1.run(argv)


def main():
    try:
        return run()
    except (Refused, OSError, ValueError, KeyError, TypeError,
            UnicodeError, json.JSONDecodeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
