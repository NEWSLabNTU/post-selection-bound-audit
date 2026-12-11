"""Parent receipt v5: validate the role-aware supervisor-v11 rchar formula."""
from __future__ import annotations

import hashlib
import sys
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
RECEIPT_V4_SHA256 = "4c226983129fc221c22fd6dc8e882aef47a007ec2ab2455d9a2f379edf70d863"
FORMULA_V5_SHA256 = "8c18be8afb344862688731f3e31c6bae534c5168e0d960c8d32b97200e53a7cd"


def load_exact(name, path, expected):
    raw = Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise RuntimeError("pinned receipt-v5 dependency differs: " + Path(path).name)
    module = types.ModuleType(name); module.__file__ = str(path); module.__package__ = ""
    sys.modules[name] = module
    exec(compile(raw, str(path), "exec"), module.__dict__)
    return module


formula = load_exact("_skillformer_formula_v5_for_receipt_v5",
                     HERE / "formal_rchar_formula_v5.py", FORMULA_V5_SHA256)
_v4 = load_exact("_skillformer_receipt_v4_for_v5",
                 HERE / "formal_parent_receipt_v4.py", RECEIPT_V4_SHA256)
_old_spec = _v4.validate_spec
_old_supervisor = _v4.validate_supervisor


def validate_spec(spec):
    role = spec.get("role")
    limits = spec.get("expected_limits", {})
    expected = formula.rchar_limit_bytes(
        role, limits["shard_bytes"], limits["map_bytes"], limits["max_records"])
    _v4.require(limits.get("rchar") == expected, "receipt role-aware rchar differs")
    shadow = __import__("copy").deepcopy(spec)
    shadow["expected_limits"]["rchar"] = _v4.rchar_formula.rchar_limit_bytes(
        limits["shard_bytes"], limits["map_bytes"], limits["max_records"])
    return _old_spec(shadow)


def validate_supervisor(value, limits):
    role = value.get("rchar_limit_role")
    _v4.require(role in {"D0", "V0", "A"}, "supervisor rchar role differs")
    _v4.require(value.get("rchar_formula_version") == formula.FORMULA_VERSION,
                "supervisor role-aware formula version differs")
    _v4.require(value.get("limit_derivation", {}).get("rchar") == formula.derivation_text(role),
                "supervisor role-aware derivation differs")
    shadow = dict(value)
    shadow.pop("rchar_limit_role", None)
    shadow["rchar_formula_version"] = _v4.RCHAR_FORMULA_VERSION
    shadow["limit_derivation"] = dict(value["limit_derivation"])
    shadow["limit_derivation"]["rchar"] = (
        "4 * (shard_bytes + map_bytes) + fixed 512 MiB environment allowance "
        "+ 12 MiB * pre-run-fixed max_records")
    return _old_supervisor(shadow, limits)


_v4.validate_spec = validate_spec
_v4.validate_supervisor = validate_supervisor
_v4._v3.validate_spec = validate_spec
_v4._v3.validate_supervisor = validate_supervisor
_v4.__file__ = __file__


def main(argv=None):
    return _v4.main(argv)


if __name__ == "__main__":
    raise SystemExit(main())
