"""First-D0 metadata runner paired with generic-coexistence gate v3.

Runner v3 remains byte-pinned.  The remote program, four-threshold waiting
gate, read/write scope, receipt inputs and timeouts are unchanged.  This
adapter moves request/entry/record bindings to the generic package, changes
the gate binding, and rechecks the gate's SHA-bound coexistence decision
immediately before transport.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
import types
from pathlib import Path


HERE = Path(__file__).resolve().parent
RUNNER_V3_SHA256 = "16e781e354a5c9bc041a8f569038caff43d178ff0d60c2a580cb7c20cb2e6079"
EVIDENCE_SHA256 = "c51cd450bf5b1386b23bb060ef62d7f42a248addcd10a1c43615d5a25fee1d75"
GATE = HERE / "update_first_d0_metadata_receipt_gate_v3.py"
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


_v3 = _load_exact(HERE / "first_d0_metadata_receipt_runner_v3.py",
                  RUNNER_V3_SHA256,
                  "_skillformer_metadata_runner_v3_pinned_for_v4")
_evidence = _load_exact(HERE / "generic_coexistence_evidence_v1.py",
                        EVIDENCE_SHA256,
                        "_skillformer_generic_coexistence_for_metadata_runner_v4")
_base = _v3._v2._v1
Refused = _base.Refused
require = _base.require


def validate_policy():
    raw = _base.POLICY.read_bytes()
    entry = json.loads(raw.decode("utf-8")).get(_base.ENTRY)
    require(isinstance(entry, dict) and entry.get("schema") == _base.ENTRY_SCHEMA,
            "first-D0 metadata-receipt policy entry differs")
    true_auth = {key for key, value in entry.items()
                 if key.endswith("_authorized") and value is True}
    require(true_auth == set(_base.ALLOWED_TRUE)
            and entry.get("execution_forbidden") is False
            and entry.get("active_action") == "metadata-receipt"
            and entry.get("attempts_started") == 1
            and entry.get("status") == "GATE_OPEN_SINGLE_EXECUTION",
            "first-D0 metadata-receipt gate is not exactly open")
    require(entry.get("approved_gate_sha256") == _base.sha256_file(GATE)
            and entry.get("approved_runner_sha256") == _base.sha256_file(__file__)
            and entry.get("approved_receipt_tool_sha256") == _base.RECEIPT_TOOL_SHA256
            and entry.get("approved_receipt_spec_sha256") == _base.RECEIPT_SPEC_SHA256
            and entry.get("approved_acceptance_decision_sha256")
                == _base.ACCEPTANCE_DECISION_SHA256
            and entry.get("approved_request_document_sha256")
                == _base.sha256_file(_base.REQUEST),
            "first-D0 metadata-receipt approved bytes differ")
    approval = entry.get("active_approval")
    require(isinstance(approval, dict)
            and isinstance(approval.get("user_approval_verbatim"), str)
            and approval["user_approval_verbatim"].strip()
            and isinstance(approval.get("occupancy_window_id"), str)
            and approval["occupancy_window_id"].strip()
            and approval.get("occupancy_hold_user_guaranteed") is True
            and approval.get("occupancy_released_user_confirmed") is False
            and type(approval.get(
                "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed")) is int
            and approval[
                "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed"] >= 20
            and approval.get("vpn_connected_user_confirmed") is True
            and approval.get("local_awake_user_confirmed") is True
            and approval.get("review_status") == "PASS",
            "first-D0 metadata-receipt approval/hold facts differ")
    try:
        _evidence.validate_approval_fields(approval)
    except _evidence.CoexistenceEvidenceError as exc:
        raise Refused(str(exc)) from exc
    require(not os.path.lexists(_base.RECORD),
            "first-D0 metadata-receipt record already exists")
    return entry, _base.digest(raw)


_base.GATE = GATE
_base.PACKAGE = PACKAGE
_base.REQUEST = REQUEST
_base.RECORD_ROOT = RECORD_ROOT
_base.RECORD = RECORD
_base.ENTRY = ENTRY
_base.validate_policy = validate_policy
_base.__file__ = __file__
_v3._v2.__file__ = __file__


def __getattr__(name):
    return getattr(_v3, name)


def run():
    return _v3.run()


def main():
    return _v3.main()


if __name__ == "__main__":
    raise SystemExit(main())

