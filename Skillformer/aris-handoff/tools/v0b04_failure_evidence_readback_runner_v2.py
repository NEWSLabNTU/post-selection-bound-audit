"""Generic-coexistence runner adapter for fixed v0b04 failure evidence."""
from __future__ import annotations

import hashlib
import json
import sys
import types
from pathlib import Path


HERE = Path(__file__).resolve().parent
RUNNER_V1_SHA256 = "8dec336578e635c5b3bf89ff8472ce539f8d619ef2aa10cbe2f2fb8cad37d591"
EVIDENCE_SHA256 = "c51cd450bf5b1386b23bb060ef62d7f42a248addcd10a1c43615d5a25fee1d75"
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


_v1 = _load_exact(HERE / "v0b04_failure_evidence_readback_runner_v1.py",
                  RUNNER_V1_SHA256, "_skillformer_v0b04_readback_runner_v1_for_v2")
_evidence = _load_exact(HERE / "generic_coexistence_evidence_v1.py",
                        EVIDENCE_SHA256, "_skillformer_v0b04_runner_evidence_v1")
Refused = _v1.Refused
PACKAGE = _v1.PACKAGE
GATE = HERE / "update_v0b04_failure_evidence_readback_gate_v2.py"
REQUEST = PACKAGE / "V0B04_FAILURE_EVIDENCE_READBACK_EXECUTION_REQUEST_V2.md"
POLICY = _v1.POLICY
RECORD = PACKAGE / "READBACK_V2_ATTEMPT1"


def validate_coexistence(approval):
    try:
        decision = _evidence.validate_approval_fields(approval)
        if decision is not None:
            reply = Path(approval["coexistence_decision_path"]).with_name(REPLY_BASENAME)
            _v1.require(reply.is_file() and not reply.is_symlink()
                        and 0 < reply.stat().st_size <= 1 << 20,
                        "coexistence reply file missing/non-plain/over cap")
            raw = reply.read_bytes()
            _v1.require(hashlib.sha256(raw).hexdigest()
                        == decision["other_mainline_reply_sha256"],
                        "actual coexistence reply file SHA differs")
        return decision
    except _evidence.CoexistenceEvidenceError as exc:
        raise Refused(str(exc)) from exc


def validate_policy():
    raw = POLICY.read_bytes()
    entry = json.loads(raw.decode("utf-8")).get(_v1.ENTRY)
    _v1.require(isinstance(entry, dict) and entry.get("schema") == _v1.ENTRY_SCHEMA,
                "failure-evidence policy entry differs")
    true_auth = {key for key, value in entry.items()
                 if key.endswith("_authorized") and value is True}
    _v1.require(true_auth == _v1.ALLOWED_TRUE
                and entry.get("execution_forbidden") is False
                and entry.get("active_action") == "failure-evidence-readback",
                "failure-evidence policy gate is not exactly open")
    _v1.require(entry.get("attempts_started") == 1
                and entry.get("status") == "GATE_OPEN_SINGLE_EXECUTION",
                "failure-evidence attempt state differs")
    _v1.require(entry.get("approved_gate_sha256") == _v1.sha256_file(GATE)
                and entry.get("approved_runner_sha256") == _v1.sha256_file(__file__)
                and entry.get("approved_script_sha256") == _v1.SCRIPT_SHA256
                and entry.get("approved_request_document_sha256")
                    == _v1.sha256_file(REQUEST),
                "failure-evidence approved bytes differ")
    approval = entry.get("active_approval")
    _v1.require(isinstance(approval, dict)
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
                and approval.get("review_status") == "PASS",
                "failure-evidence approval/active-hold facts differ")
    validate_coexistence(approval)
    _v1.require(not _v1.os.path.lexists(RECORD),
                "failure-evidence attempt record already exists")
    return entry, _v1.digest(raw)


_v1.GATE = GATE
_v1.REQUEST = REQUEST
_v1.POLICY = POLICY
_v1.RECORD = RECORD
_v1.validate_policy = validate_policy
_v1.__file__ = __file__


def __getattr__(name):
    return getattr(_v1, name)


def run():
    return _v1.run()


def main():
    return _v1.main()


if __name__ == "__main__":
    raise SystemExit(main())
