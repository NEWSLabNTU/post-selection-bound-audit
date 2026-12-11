"""Reusable clock gate with generic cross-mainline coexistence evidence.

Version 4 remains byte-pinned.  Entry-name bounds, one-shot state, switch
sets, active-hold requirements, and result recording are unchanged; future
generic instances use a new records root so old evidence remains untouched.
"""
from __future__ import annotations

import hashlib
import json
import sys
import types
from pathlib import Path


HERE = Path(__file__).resolve().parent
GATE_V4_SHA256 = "ae1ab23726b11b15d44d7bba7ca2d2c1a9a817d4f7bdf511bb927d77cc1a623b"
EVIDENCE_SHA256 = "c51cd450bf5b1386b23bb060ef62d7f42a248addcd10a1c43615d5a25fee1d75"
APPROVAL_SCHEMA = "skillformer_reusable_clock_measurement_user_approval_v2_generic_coexistence"
PACKAGE = (HERE.parent / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" /
           "POST_20261102_CLOCK_METADATA_NEXT44_AND_GENERIC_COEXISTENCE_V1")
RECORDS_BASE = PACKAGE / "REUSABLE_CLOCK_RECORDS_GENERIC_V1"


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


_v4 = _load_exact(HERE / "update_scaleout_clock_gate_v4.py",
                  GATE_V4_SHA256,
                  "_skillformer_clock_gate_v4_pinned_for_v5")
_evidence = _load_exact(HERE / "generic_coexistence_evidence_v1.py",
                        EVIDENCE_SHA256,
                        "_skillformer_generic_coexistence_for_clock_gate_v5")
_base = _v4._v3
Refused = _base.Refused
require = _base.require
valid_sha = _base.valid_sha

APPROVAL_KEYS = frozenset(
    (set(_base.APPROVAL_KEYS)
     - {"t7_coexistence_user_verbatim", "t7_coexistence_reply_sha256"})
    | set(_evidence.APPROVAL_FIELDS))


def read_approval(path, entry_name, record_root):
    value, raw = _base.read_json(path, "reusable clock approval")
    require(set(value) == set(APPROVAL_KEYS)
            and value["schema"] == APPROVAL_SCHEMA,
            "reusable clock approval fields differ")
    require(value["entry_name"] == entry_name
            and Path(value["record_root"]).resolve(strict=False)
                == record_root.resolve(strict=False)
            and value["attempt_number"] == 1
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
            "reusable clock approval/active-hold facts differ")
    try:
        _evidence.validate_approval_fields(value)
    except _evidence.CoexistenceEvidenceError as exc:
        raise Refused(str(exc)) from exc
    require(all(valid_sha(value[key]) for key in (
        "request_document_sha256", "runner_sha256", "clock_tool_sha256",
        "driver_formula_source_sha256", "review_response_sha256"))
        and value["review_status"] == "PASS",
        "reusable clock approval bindings/review differ")
    return value, raw


_base.APPROVAL_SCHEMA = APPROVAL_SCHEMA
_base.APPROVAL_KEYS = APPROVAL_KEYS
_base.read_approval = read_approval
_base.AUDIT_SCHEMA = "skillformer_reusable_clock_measurement_gate_audit_v2_generic_coexistence"
_base.RECORDS_BASE = RECORDS_BASE
_base.__file__ = __file__


def __getattr__(name):
    return getattr(_v4, name)


def configure(entry_name, record_root):
    return _v4.configure(entry_name, record_root)


def run(argv=None):
    return _v4.run(argv)


def main():
    try:
        return run()
    except (Refused, OSError, ValueError, KeyError, TypeError,
            UnicodeError, json.JSONDecodeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

