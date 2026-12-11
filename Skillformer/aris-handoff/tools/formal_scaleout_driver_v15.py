"""Driver v15: v14 limits plus one SHA-pinned FAILED_PRESERVED retry.

The ordinary path is byte-for-byte delegated to v14.  A retry is recognized
only when the planned worker request has a sibling ``retry_approval.json``.
That canonical record must satisfy the already-reviewed ledger-v2 retry
schema and bind the previous attempt, new attempt, request SHA and policy SHA.
No other ledger state is made runnable.
"""
from __future__ import annotations

import copy
import hashlib
import json
import os
import sys
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
DRIVER_V14_SHA256 = "9808aaceaf44e31c3807414dff903430b58085081133a7346287e75fb44f8ce8"


def load_exact(name, path, expected):
    raw = Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise RuntimeError("pinned driver-v15 dependency differs: " + Path(path).name)
    module = types.ModuleType(name)
    module.__file__ = str(path)
    module.__package__ = ""
    sys.modules[name] = module
    exec(compile(raw, str(path), "exec"), module.__dict__)
    return module


_v14 = load_exact("_skillformer_driver_v14_for_v15",
                  HERE / "formal_scaleout_driver_v14.py", DRIVER_V14_SHA256)
_core = _v14._v13._v12._v11
_v13 = _v14._v13
_v12 = _v13._v12
_v11 = _core
for _name in dir(_v14):
    if not _name.startswith("__"):
        globals().setdefault(_name, getattr(_v14, _name))
for _name in dir(_core):
    if not _name.startswith("__"):
        globals().setdefault(_name, getattr(_core, _name))

_original_validate_plan = _core.validate_plan
_original_make_transition = _core.make_transition
_original_validate_ledger_chain = _core.ledger_v2.validate_ledger_chain
_retry_pins = {}


def _retry_path(plan, job):
    ledger_dir = Path(plan["role_ledger"]["path"]).parent
    return ledger_dir / "retry_approvals" / (job["attempt_id"] + ".json")


def validate_plan(plan, plan_sha, policy_path, policy_sha, policy_entry, now):
    """Validate the real ledger, then delegate through a validation-only shadow.

    The shadow changes only an explicitly approved FAILED_PRESERVED state to
    NOT_STARTED so the unchanged v14 structural validator can run.  The real
    ledger file and SHA are retained and are used by the actual transition.
    """
    ledger_pin = plan.get("role_ledger", {}) if isinstance(plan, dict) else {}
    real = _original_validate_ledger_chain(ledger_pin.get("path"), ledger_pin.get("sha256"))
    entries = {row["parent_log"]: row for row in real["entries"]}
    found_retry_pins = {}
    shadow = copy.deepcopy(real)
    shadow_entries = {row["parent_log"]: row for row in shadow["entries"]}
    for job in plan.get("jobs", []):
        parent = job.get("parent_log")
        entry = entries.get(parent)
        require(entry is not None, "planned parent is absent from the role ledger")
        sidecar = _retry_path(plan, job)
        if entry["state"] == "NOT_STARTED":
            require(not sidecar.exists(), "first attempt must not carry retry approval")
            continue
        require(entry["state"] == "FAILED_PRESERVED",
                "planned parent is neither NOT_STARTED nor an approved preserved failure")
        require(plan["role"] == "V0" and not found_retry_pins,
                "only one explicit V0 preserved failure may be retried per plan")
        retry_dir = sidecar.parent
        require(retry_dir.is_absolute() and retry_dir.is_dir() and not retry_dir.is_symlink()
                and os.path.commonpath((str(retry_dir), str(Path(plan["work_root"]))))
                    == str(Path(plan["work_root"]))
                and os.path.realpath(str(retry_dir)) == str(retry_dir),
                "retry approval directory escapes the approved work root or uses a symlink")
        require(sidecar.is_absolute() and sidecar.is_file() and not sidecar.is_symlink(),
                "preserved failure lacks a plain retry approval sidecar")
        pin = {"path": str(sidecar), "sha256": sha256_file(sidecar)}
        change = _original_make_transition(plan["role"], parent,
                                           "FAILED_PRESERVED", "RUNNING", job,
                                           now.isoformat())
        change["retry_approval"] = pin
        _core.ledger_v2.validate_retry_approval(pin, real, entry, change)
        found_retry_pins[parent] = pin
        shadow_entries[parent]["state"] = "NOT_STARTED"

    def shadow_loader(path, sha):
        require(path == ledger_pin["path"] and sha == ledger_pin["sha256"],
                "shadow ledger request differs")
        return copy.deepcopy(shadow)

    old = _core.ledger_v2.validate_ledger_chain
    _core.ledger_v2.validate_ledger_chain = shadow_loader
    try:
        validated = _original_validate_plan(
            plan, plan_sha, policy_path, policy_sha, policy_entry, now)
    finally:
        _core.ledger_v2.validate_ledger_chain = old
    global _retry_pins
    _retry_pins = found_retry_pins
    return validated


def make_transition(role, parent, from_state, to_state, job, when, record=None):
    if to_state == "RUNNING" and parent in _retry_pins:
        value = _original_make_transition(
            role, parent, "FAILED_PRESERVED", to_state, job, when, record)
        value["retry_approval"] = _retry_pins[parent]
        return value
    return _original_make_transition(role, parent, from_state, to_state, job, when, record)


_core.validate_plan = validate_plan
_core.make_transition = make_transition
_core.__file__ = __file__
run_batch = _core.run_batch


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        require(len(argv) == 6,
                "usage: formal_scaleout_driver_v15.py PLAN PLAN_SHA POLICY POLICY_SHA ENTRY OUT")
        summary = run_batch(argv[0], argv[1], argv[2], argv[3], argv[4], argv[5])
        print(json.dumps({"status": summary["status"],
                          "accepted": len(summary["accepted_parents"])}, sort_keys=True))
        return 0 if summary["status"] == "COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED" else 2
    except (Refused, OSError, ValueError, KeyError, TypeError, UnicodeError,
            json.JSONDecodeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
