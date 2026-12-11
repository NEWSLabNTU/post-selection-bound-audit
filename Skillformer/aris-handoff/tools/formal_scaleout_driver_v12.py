"""Scale-out driver v12 with the adopted max-record rchar term.

v11 is preserved.  This version changes only the deterministic hard-limit
derivation: the old baseline remains, then 12 MiB is added for every
pre-run-fixed ``max_records`` slot.  Physical-read and I/O gates are unchanged.
The exact sibling directory is added explicitly so this entry point also starts
under ``python -I -B``; it does not depend on ambient ``PYTHONPATH``.
"""
from __future__ import annotations

import hashlib
import json
import sys
import types
from pathlib import Path


_HERE = Path(__file__).resolve().parent
if str(_HERE) not in sys.path:
    sys.path.insert(0, str(_HERE))
RCHAR_FORMULA_V4_SHA256 = "ceb1e253648d410ae567c7c006541b7aa0b8c5733681c48d8cb0ea3d79c954a6"
DRIVER_V11_SHA256 = "49ea0bb4c962fb7adddb65622d07b545a3faa2fd8bcd91891900bbd6faf3d32d"


def _verified_bytes(path, expected):
    data = Path(path).read_bytes()
    if hashlib.sha256(data).hexdigest() != expected:
        raise RuntimeError("pinned scale-out driver dependency SHA-256 mismatch: %s" % Path(path).name)
    return data


def _load_exact(name, path, expected):
    data = _verified_bytes(path, expected)
    module = types.ModuleType(name)
    module.__file__ = str(path)
    module.__package__ = ""
    module.__loader__ = None
    sys.modules[name] = module
    try:
        exec(compile(data, str(path), "exec"), module.__dict__)
    except BaseException:
        if sys.modules.get(name) is module:
            del sys.modules[name]
        raise
    return module


_prior_formula = sys.modules.get("formal_rchar_formula_v4")
rchar_formula = _load_exact(
    "formal_rchar_formula_v4", _HERE / "formal_rchar_formula_v4.py",
    RCHAR_FORMULA_V4_SHA256)
try:
    _v11 = _load_exact(
        "_skillformer_formal_scaleout_driver_v11_pinned",
        _HERE / "formal_scaleout_driver_v11.py", DRIVER_V11_SHA256)
finally:
    if _prior_formula is None:
        sys.modules.pop("formal_rchar_formula_v4", None)
    else:
        sys.modules["formal_rchar_formula_v4"] = _prior_formula

# v11's functions resolve ``__file__`` in the loaded module's global mapping.
# Bind that identity to this reviewed wrapper before validate_policy compares the
# policy's approved driver SHA.  Without this assignment a real v12 batch can
# satisfy the runner's v12 gate or v11's policy gate, but never both.
_v11.__file__ = __file__

for _name in dir(_v11):
    if not _name.startswith("__"):
        globals().setdefault(_name, getattr(_v11, _name))

RCHAR_RECORD_TERM_BYTES = rchar_formula.RECORD_TERM_BYTES_PER_MAX_RECORD
RCHAR_FORMULA_VERSION = rchar_formula.FORMULA_VERSION


def derive_limits(role, grid_points, shard_bytes, map_bytes):
    """The accepted v11 limits plus the adopted record-count rchar term."""
    limits = dict(_ORIGINAL_DERIVE_LIMITS(role, grid_points, shard_bytes, map_bytes))
    limits["rchar_limit"] = rchar_formula.rchar_limit_bytes(
        shard_bytes, map_bytes, limits["max_records"])
    return limits


_ORIGINAL_DERIVE_LIMITS = _v11.derive_limits
_v11.derive_limits = derive_limits
run_batch = _v11.run_batch
load_plan = _v11.load_plan
validate_plan = _v11.validate_plan
build_worker_argv = _v11.build_worker_argv


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        require(len(argv) == 6,
                "usage: formal_scaleout_driver_v12.py PLAN PLAN_SHA POLICY POLICY_SHA ENTRY OUT")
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
