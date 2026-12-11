"""Short-root, job-agnostic clock gate using exact-SHA evidence v1.

Only coexistence binding and explicit local test routing change. The pinned
v5 state machine, date-only action and all operational gates are preserved.
"""
from __future__ import annotations

import hashlib
import json
import sys
import types
from pathlib import Path


HERE = Path(__file__).resolve().parent
GATE_V5_SHA256 = "21cf4cfd08024ef903d71360a65b8589d8983beda264a5e805cafdb8a0c25b2c"
EVIDENCE_SHA256 = "c51cd450bf5b1386b23bb060ef62d7f42a248addcd10a1c43615d5a25fee1d75"
RECORDS_BASE = (HERE.parent / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
                "local_engineering_batch3" / "CLOCK_GENERIC_V1")
APPROVAL_SCHEMA = "skillformer_reusable_clock_measurement_user_approval_v4_generic_evidence_v1"
REAL_POLICY = HERE.parent / "config" / "execution_policy.json"
REPLY_BASENAME = "OTHER_MAINLINE_REPLY_V1.md"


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
                  "_skillformer_clock_gate_v5_pinned_for_v7")
_evidence = _load_exact(HERE / "generic_coexistence_evidence_v1.py",
                        EVIDENCE_SHA256,
                        "_skillformer_generic_coexistence_for_clock_gate_v7")
_base = _v5._base
Refused = _v5.Refused
require = _base.require
valid_sha = _base.valid_sha

APPROVAL_KEYS = frozenset(
    (set(_base.APPROVAL_KEYS) - set(_v5._evidence.APPROVAL_FIELDS))
    | set(_evidence.APPROVAL_FIELDS))


def validate_coexistence(value):
    # v1 checks JSON+repeated reply SHA; the actual reply file is verified here.
    try:
        if (value.get("other_mainline_server_action_running_user_confirmed") is True
                and isinstance(value.get("coexistence_decision_path"), str)
                and value["coexistence_decision_path"]):
            p = Path(value["coexistence_decision_path"])
            require(p.is_file() and not p.is_symlink() and p.stat().st_size <= 1 << 20,
                    "coexistence decision file exceeds cap or is not plain")
        decision = _evidence.validate_approval_fields(value)
        if decision is not None:
            reply = Path(value["coexistence_decision_path"]).with_name(REPLY_BASENAME)
            require(reply.is_file() and not reply.is_symlink()
                    and 0 < reply.stat().st_size <= 1 << 20,
                    "coexistence reply file missing/non-plain/over cap")
            raw = reply.read_bytes()
            require(len(raw) <= 1 << 20 and hashlib.sha256(raw).hexdigest()
                    == decision["other_mainline_reply_sha256"], "actual coexistence reply file SHA differs")
        return decision
    except _evidence.CoexistenceEvidenceError as exc:
        raise Refused(str(exc)) from exc


def select_records_base(test_base=None, policy_path=None):
    if test_base is None:
        return RECORDS_BASE
    selected = Path(test_base)
    require(selected.is_absolute() and selected.is_dir() and not selected.is_symlink()
            and selected.name == "CLOCK_GENERIC_V1", "test records base differs")
    project = HERE.parents[1]
    allowed = [project / "test-evidence", RECORDS_BASE.parent / "test-evidence"]
    require(any(selected.resolve().is_relative_to(p.resolve()) for p in allowed),
            "test records base must remain in workspace test-evidence")
    if policy_path is not None:
        require(Path(policy_path).resolve() != REAL_POLICY.resolve(), "test mode forbids real policy")
    return selected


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
    validate_coexistence(value)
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
_base.AUDIT_SCHEMA = "skillformer_reusable_clock_measurement_gate_audit_v4_generic_evidence_v1"
_base.__file__ = __file__


def __getattr__(name):
    return getattr(_v5, name)


def configure(entry_name, record_root):
    return _v5.configure(entry_name, record_root)


def run(argv=None):
    import argparse
    supplied = list(sys.argv[1:] if argv is None else argv)
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--test-records-base", type=Path)
    opts, forwarded = parser.parse_known_args(supplied)
    if opts.test_records_base is not None:
        require("--policy" in forwarded, "test mode needs explicit policy copy")
        policy = forwarded[forwarded.index("--policy")+1]
    else:
        policy = None
    selected = select_records_base(opts.test_records_base, policy)
    _v5.RECORDS_BASE = selected
    _base.RECORDS_BASE = selected
    return _v5.run(forwarded)


def main():
    try:
        return run()
    except (Refused, OSError, ValueError, KeyError, TypeError,
            UnicodeError, json.JSONDecodeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
