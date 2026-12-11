"""Driver v16: v15 retry semantics plus a policy-pinned approval digest."""
from __future__ import annotations

import hashlib
import json
import sys
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
DRIVER_V15_SHA256 = "a405af20b62c2595b06a57c53cb6a808643d8ac0cc3590058388c66e9cce5e51"


def load_exact(name, path, expected):
    raw = Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise RuntimeError("pinned driver-v16 dependency differs: " + Path(path).name)
    module = types.ModuleType(name)
    module.__file__ = str(path)
    module.__package__ = ""
    sys.modules[name] = module
    exec(compile(raw, str(path), "exec"), module.__dict__)
    return module


_v15 = load_exact("_skillformer_driver_v15_for_v16",
                  HERE / "formal_scaleout_driver_v15.py", DRIVER_V15_SHA256)
_core = _v15._core
_v13 = _v15._v13
_v12 = _v15._v12
_v11 = _v15._v11
for _name in dir(_v15):
    if not _name.startswith("__"):
        globals().setdefault(_name, getattr(_v15, _name))
for _name in dir(_core):
    if not _name.startswith("__"):
        globals().setdefault(_name, getattr(_core, _name))

_original_validate_plan_v15 = _v15.validate_plan
_original_validate_policy = _core.validate_policy
_expected_retry_approval_sha256 = None
_validated_retry_approval_sha256 = None


def validate_policy(policy_path, policy_sha, entry_name, plan_sha, role):
    entry = _original_validate_policy(policy_path, policy_sha, entry_name, plan_sha, role)
    expected = (_expected_retry_approval_sha256
                if _expected_retry_approval_sha256 is not None
                else _validated_retry_approval_sha256)
    require(expected is not None
            and entry.get("approved_retry_approval_sha256")
                == expected,
            "policy does not bind the exact retry approval record")
    return entry


def validate_plan(plan, plan_sha, policy_path, policy_sha, policy_entry, now):
    require(isinstance(plan, dict) and plan.get("role") == "V0"
            and len(plan.get("jobs", [])) == 1,
            "driver v16 requires exactly one V0 retry job")
    job = plan["jobs"][0]
    sidecar = _v15._retry_path(plan, job)
    require(sidecar.is_file() and not sidecar.is_symlink(),
            "retry approval sidecar is absent")
    expected = sha256_file(sidecar)
    global _expected_retry_approval_sha256, _validated_retry_approval_sha256
    require(_expected_retry_approval_sha256 is None,
            "retry approval validation context is already active")
    _expected_retry_approval_sha256 = expected
    try:
        validated = _original_validate_plan_v15(
            plan, plan_sha, policy_path, policy_sha, policy_entry, now)
        _validated_retry_approval_sha256 = expected
        return validated
    finally:
        _expected_retry_approval_sha256 = None


_core.validate_policy = validate_policy
_core.validate_plan = validate_plan
_core.__file__ = __file__


def run_batch(*args, **kwargs):
    global _expected_retry_approval_sha256, _validated_retry_approval_sha256
    require(_expected_retry_approval_sha256 is None
            and _validated_retry_approval_sha256 is None,
            "retry approval run context is already active")
    try:
        return _core.run_batch(*args, **kwargs)
    finally:
        _expected_retry_approval_sha256 = None
        _validated_retry_approval_sha256 = None


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        require(len(argv) == 6,
                "usage: formal_scaleout_driver_v16.py PLAN PLAN_SHA POLICY POLICY_SHA ENTRY OUT")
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
