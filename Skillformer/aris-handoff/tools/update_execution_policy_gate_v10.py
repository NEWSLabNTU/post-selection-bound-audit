"""Generic-coexistence keyed gate for one scale-out extraction batch.

Version 9 remains byte-pinned.  The batch state machine, switch sets, quiet
windows, retry rules, result recording, and byte-preserving policy updates are
unchanged.  This adapter replaces the T7-specific approval pair with a
SHA-bound coexistence decision file and three exact repeated values.
"""
from __future__ import annotations

import hashlib
import json
import sys
import types
from pathlib import Path


HERE = Path(__file__).resolve().parent
GATE_V9_SHA256 = "79ec1f7b9cba5387e760796b029852617069b9e138bf0ebc4940c29e7dbc71ae"
EVIDENCE_SHA256 = "c51cd450bf5b1386b23bb060ef62d7f42a248addcd10a1c43615d5a25fee1d75"
APPROVAL_SCHEMA = "skillformer_scaleout_batch_user_approval_v3_generic_coexistence"


def _load_exact(path, wanted_sha, name):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != wanted_sha:
        raise RuntimeError("pinned %s SHA-256 mismatch" % name)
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


_v9 = _load_exact(HERE / "update_execution_policy_gate_v9.py",
                  GATE_V9_SHA256,
                  "_skillformer_batch_gate_v9_pinned_for_v10")
_evidence = _load_exact(HERE / "generic_coexistence_evidence_v1.py",
                        EVIDENCE_SHA256,
                        "_skillformer_generic_coexistence_for_batch_v10")
_base = _v9._v8
Refused = _base.Refused
require = _base.require
valid_sha = _base.valid_sha

APPROVAL_KEYS = frozenset(
    (set(_base.APPROVAL_KEYS)
     - {"t7_coexistence_user_verbatim", "t7_coexistence_reply_sha256"})
    | set(_evidence.APPROVAL_FIELDS))


def read_approval(path):
    value, raw = _base.read_json(path, "approval record")
    require(set(value) == set(APPROVAL_KEYS),
            "approval record keys differ; switch names are forbidden")
    require(value["schema"] == APPROVAL_SCHEMA, "approval schema differs")
    require(value["action"] in _base.ACTION_ORDER,
            "approval action is unknown")
    require(type(value["attempt_number"]) is int
            and value["attempt_number"] > 0,
            "attempt number differs")
    require(isinstance(value["user_approval_verbatim"], str)
            and value["user_approval_verbatim"].strip(),
            "user approval verbatim is empty")
    require(isinstance(value["other_mainline_hold_until_release_verbatim"], str)
            and value["other_mainline_hold_until_release_verbatim"].strip(),
            "the other mainline's hold confirmation is empty")
    try:
        _evidence.validate_approval_fields(value)
    except _evidence.CoexistenceEvidenceError as exc:
        raise Refused(str(exc)) from exc
    minutes = value[
        "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed"]
    require(type(minutes) is int
            and minutes >= _base.QUIET_WINDOW_MINUTES[value["action"]],
            "other-mainline quiet-window confirmation is too short")
    require(valid_sha(value["request_document_sha256"])
            and valid_sha(value["runner_sha256"])
            and valid_sha(value["plan_sha256"])
            and valid_sha(value["review_response_sha256"])
            and value["review_status"] == "PASS",
            "approval bindings/review PASS differ")
    return value, raw


_base.APPROVAL_SCHEMA = APPROVAL_SCHEMA
_base.APPROVAL_KEYS = APPROVAL_KEYS
_base.read_approval = read_approval
_base.AUDIT_SCHEMA = "skillformer_policy_batch_gate_audit_v3_generic_coexistence"
_base.__file__ = __file__


def __getattr__(name):
    return getattr(_base, name)


def run(argv=None):
    return _base.run(argv)


def main():
    try:
        return run()
    except (Refused, OSError, ValueError, KeyError, TypeError,
            UnicodeError, json.JSONDecodeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

