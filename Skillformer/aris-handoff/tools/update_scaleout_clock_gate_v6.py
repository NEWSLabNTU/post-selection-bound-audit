"""Short-root reusable clock gate for T8 file-bound coexistence evidence.

Gate v5 remains byte-pinned and unchanged.  This adapter changes only the
records base to ``CLOCK_GENERIC_V1`` and replaces v5's generic decision-copy
fields with the user-requested T8 job/user-file/reply-file SHA bindings.
Switches, one-shot state, active-hold checks and result recording remain those
of v5.
"""
from __future__ import annotations

import hashlib
import json
import sys
import types
from pathlib import Path


HERE = Path(__file__).resolve().parent
GATE_V5_SHA256 = "21cf4cfd08024ef903d71360a65b8589d8983beda264a5e805cafdb8a0c25b2c"
EVIDENCE_V2_SHA256 = "e1b6eb6358cef6c454729be5ad428a4aefb761a000aac4df870ba8ed48e0d215"
RECORDS_BASE = (HERE.parent / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
                "local_engineering_batch3" / "CLOCK_GENERIC_V1")
T8_PACKAGE = (HERE.parent / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
              "local_engineering_batch3" / "POST_20261102_T8_COEXISTENCE")
USER_DECISION = T8_PACKAGE / "USER_T8_COEXISTENCE_DECISION.md"
USER_DECISION_SHA256 = "cc26f2b66d0a7343d34a85b10e7d63d5b9ff1f0a4886b90b22477850848c4269"
OTHER_MAINLINE_REPLY = T8_PACKAGE / "REPLY_SKILLFORMER_DURING_T8.md"
OTHER_MAINLINE_REPLY_SHA256 = "4dc50e13b6bb3fca2ec121140a76d041a921e1fa1525dc8a7b56efda4321697f"
EXPECTED_JOB_NAME = "T8"
APPROVAL_SCHEMA = "skillformer_reusable_clock_measurement_user_approval_v3_t8_file_bindings"


def _load_exact(path, wanted_sha, name):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != wanted_sha:
        raise RuntimeError("pinned dependency SHA-256 mismatch: " + path.name)
    module = types.ModuleType(name)
    module.__file__ = str(path)
    module.__package__ = ""
    module.__loader__ = None
    sys.modules[module.__name__] = module
    try:
        exec(compile(raw, str(path), "exec"), module.__dict__)
    except BaseException:
        if sys.modules.get(module.__name__) is module:
            del sys.modules[module.__name__]
        raise
    return module


_v5 = _load_exact(HERE / "update_scaleout_clock_gate_v5.py",
                  GATE_V5_SHA256,
                  "_skillformer_clock_gate_v5_pinned_for_v6")
_evidence = _load_exact(HERE / "generic_coexistence_evidence_v2.py",
                        EVIDENCE_V2_SHA256,
                        "_skillformer_t8_coexistence_for_clock_gate_v6")
_base = _v5._base
Refused = _v5.Refused
require = _base.require
valid_sha = _base.valid_sha

APPROVAL_KEYS = frozenset(
    (set(_base.APPROVAL_KEYS) - set(_v5._evidence.APPROVAL_FIELDS))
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
        _evidence.validate_approval_fields(
            value,
            expected_job_name=EXPECTED_JOB_NAME,
            user_decision_path=USER_DECISION,
            expected_user_decision_sha256=USER_DECISION_SHA256,
            other_mainline_reply_path=OTHER_MAINLINE_REPLY,
            expected_other_mainline_reply_sha256=OTHER_MAINLINE_REPLY_SHA256)
    except _evidence.CoexistenceEvidenceError as exc:
        raise Refused(str(exc)) from exc
    require(all(valid_sha(value[key]) for key in (
        "request_document_sha256", "runner_sha256", "clock_tool_sha256",
        "driver_formula_source_sha256", "review_response_sha256"))
        and value["review_status"] == "PASS",
        "reusable clock approval bindings/review differ")
    return value, raw


_v5.RECORDS_BASE = RECORDS_BASE
_base.RECORDS_BASE = RECORDS_BASE
_base.APPROVAL_SCHEMA = APPROVAL_SCHEMA
_base.APPROVAL_KEYS = APPROVAL_KEYS
_base.read_approval = read_approval
_base.AUDIT_SCHEMA = "skillformer_reusable_clock_measurement_gate_audit_v3_t8_file_bindings"
_base.__file__ = __file__


def __getattr__(name):
    return getattr(_v5, name)


def configure(entry_name, record_root):
    return _v5.configure(entry_name, record_root)


def run(argv=None):
    return _v5.run(argv)


def main():
    try:
        return run()
    except (Refused, OSError, ValueError, KeyError, TypeError,
            UnicodeError, json.JSONDecodeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
