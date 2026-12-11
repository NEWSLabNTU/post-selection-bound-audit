"""Full-batch acceptance validator v3.

v2 is preserved.  v3 has an isolated-start bootstrap and additionally requires
the adopted rchar formula in every pinned hard-limit record.  All v2 runtime,
ledger, grid, ratio and non-release checks remain active.
"""
from __future__ import annotations

import hashlib
import importlib
import json
import sys
import types
from pathlib import Path


_HERE = Path(__file__).resolve().parent
_TOOLS = Path(__file__).resolve().parents[4] / "tools"
for _path in (str(_HERE), str(_TOOLS)):
    if _path not in sys.path:
        sys.path.insert(0, _path)
v2 = importlib.import_module("validate_full_batch_acceptance_v2")

RCHAR_FORMULA_V4_SHA256 = "ceb1e253648d410ae567c7c006541b7aa0b8c5733681c48d8cb0ea3d79c954a6"


def _verified_bytes(path, expected):
    data = Path(path).read_bytes()
    if hashlib.sha256(data).hexdigest() != expected:
        raise RuntimeError("pinned acceptance-validator dependency SHA-256 mismatch: %s" %
                           Path(path).name)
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
    "_skillformer_acceptance_rchar_formula_v4_pinned",
    _TOOLS / "formal_rchar_formula_v4.py", RCHAR_FORMULA_V4_SHA256)
if _prior_formula is not None:
    sys.modules["formal_rchar_formula_v4"] = _prior_formula

for _name in dir(v2):
    if not _name.startswith("__"):
        globals().setdefault(_name, getattr(v2, _name))

_OLD_VALIDATE_LIMITS = v2.validate_limits_and_receipt


def validate_limits_and_receipt(row, receipt, role, parent):
    limits, checked, wall = _OLD_VALIDATE_LIMITS(row, receipt, role, parent)
    require(limits["rchar_limit"] == rchar_formula.rchar_limit_bytes(
        limits["shard_bytes"], limits["map_bytes"], limits["max_records"]),
        "hard-limit rchar formula differs from adopted v4")
    formula = receipt.get("rchar_formula")
    require(isinstance(formula, dict)
            and formula.get("version") == rchar_formula.FORMULA_VERSION
            and formula.get("max_records") == limits["max_records"]
            and formula.get("record_term_bytes_per_max_record")
                == rchar_formula.RECORD_TERM_BYTES_PER_MAX_RECORD,
            "receipt rchar formula provenance differs")
    return limits, checked, wall


v2.validate_limits_and_receipt = validate_limits_and_receipt
validate = v2.validate


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        require(len(argv) == 3,
                "usage: validate_full_batch_acceptance_v3.py SPEC SHA OUTPUT")
        result = validate(argv[0], argv[1], argv[2])
    except (Refused, OSError, ValueError, KeyError, TypeError, UnicodeError,
            json.JSONDecodeError, binascii.Error) as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        return 2
    print(json.dumps({"status": result["status"], "batch_id": result["batch_id"],
                      "accepted_parent_count": len(result["accepted_parents"])},
                     sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
