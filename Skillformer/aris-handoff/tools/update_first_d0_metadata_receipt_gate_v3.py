"""First-D0 metadata gate with generic cross-mainline coexistence evidence.

Version 2 remains byte-pinned.  The one-shot state, authorization switches,
and result recording remain unchanged; request, entry and record paths move
to a new generic-coexistence package so old evidence remains untouched.
"""
from __future__ import annotations

import hashlib
import json
import sys
import types
from pathlib import Path


HERE = Path(__file__).resolve().parent
GATE_V2_SHA256 = "4d2342faa3ccfcf6e1d51c34d506b7e477bc8da0ebb7c861cba31531d511b1b2"
EVIDENCE_SHA256 = "c51cd450bf5b1386b23bb060ef62d7f42a248addcd10a1c43615d5a25fee1d75"
APPROVAL_SCHEMA = "skillformer_first_d0_metadata_receipt_user_approval_v2_generic_coexistence"
PACKAGE = (HERE.parent / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" /
           "POST_20261102_CLOCK_METADATA_NEXT44_AND_GENERIC_COEXISTENCE_V1")
REQUEST = PACKAGE / "FIRST_D0_METADATA_RECEIPT_READONLY_REQUEST_V5_DRAFT.md"
RECORD_ROOT = PACKAGE
RECORD = RECORD_ROOT / "FIRST_D0_METADATA_RECEIPT_GENERIC_V4_ATTEMPT1"
ENTRY = "first_d0_metadata_receipt_v3_generic_20261102"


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


_v2 = _load_exact(HERE / "update_first_d0_metadata_receipt_gate_v2.py",
                  GATE_V2_SHA256,
                  "_skillformer_metadata_gate_v2_pinned_for_v3")
_evidence = _load_exact(HERE / "generic_coexistence_evidence_v1.py",
                        EVIDENCE_SHA256,
                        "_skillformer_generic_coexistence_for_metadata_gate_v3")
_base = _v2._v1
Refused = _base.Refused
require = _base.require
valid_sha = _base.valid_sha

APPROVAL_KEYS = frozenset(
    set(_base.APPROVAL_KEYS) | set(_evidence.APPROVAL_FIELDS))


def read_approval(path):
    value, raw = _base.read_json(path, "metadata-receipt approval")
    require(set(value) == set(APPROVAL_KEYS)
            and value["schema"] == APPROVAL_SCHEMA,
            "metadata-receipt approval fields differ")
    require(value["attempt_number"] == 1
            and isinstance(value["user_approval_verbatim"], str)
            and value["user_approval_verbatim"].strip()
            and isinstance(value["occupancy_window_id"], str)
            and _base.WINDOW_ID.fullmatch(value["occupancy_window_id"]) is not None
            and value["occupancy_hold_user_guaranteed"] is True
            and value["occupancy_released_user_confirmed"] is False
            and type(value[
                "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed"]) is int
            and value[
                "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed"] >= 20
            and value["vpn_connected_user_confirmed"] is True
            and value["local_awake_user_confirmed"] is True,
            "metadata-receipt approval/active-hold facts differ")
    try:
        _evidence.validate_approval_fields(value)
    except _evidence.CoexistenceEvidenceError as exc:
        raise Refused(str(exc)) from exc
    require(all(valid_sha(value[key]) for key in (
        "request_document_sha256", "runner_sha256", "receipt_tool_sha256",
        "receipt_spec_sha256", "acceptance_decision_sha256",
        "review_response_sha256")) and value["review_status"] == "PASS",
        "metadata-receipt approval bindings/review differ")
    return value, raw


_base.APPROVAL_SCHEMA = APPROVAL_SCHEMA
_base.APPROVAL_KEYS = APPROVAL_KEYS
_base.read_approval = read_approval
_base.AUDIT_SCHEMA = "skillformer_first_d0_metadata_receipt_gate_audit_v2_generic_coexistence"
_base.PACKAGE = PACKAGE
_base.REQUEST = REQUEST
_base.RECORD_ROOT = RECORD_ROOT
_base.RECORD = RECORD
_base.ENTRY = ENTRY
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

