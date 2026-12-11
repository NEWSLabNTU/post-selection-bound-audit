"""Parent receipt v4 for supervisor v6 and the adopted rchar formula.

v3 remains untouched.  This adapter validates the new max-record binding and
supervisor-v6 receipt, then reuses every v3 evidence, manifest and no-array
check.  The emitted engineering receipt keeps the established five resource
limits and separately records the formula provenance, preserving downstream
compatibility while binding max_records through the spec and supervisor SHA.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
import types
from pathlib import Path


_HERE = Path(__file__).resolve().parent
if str(_HERE) not in sys.path:
    sys.path.insert(0, str(_HERE))
RCHAR_FORMULA_V4_SHA256 = "ceb1e253648d410ae567c7c006541b7aa0b8c5733681c48d8cb0ea3d79c954a6"
RECEIPT_V3_SHA256 = "8fe86a592f8b5eb5d4ab68d8192c5ef8b6cfc6b20d33114fc4d6cbbf6b95beab"


def _verified_bytes(path, expected):
    data = Path(path).read_bytes()
    if hashlib.sha256(data).hexdigest() != expected:
        raise RuntimeError("pinned parent-receipt dependency SHA-256 mismatch: %s" % Path(path).name)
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
    _v3 = _load_exact(
        "_skillformer_formal_parent_receipt_v3_pinned",
        _HERE / "formal_parent_receipt_v3.py", RECEIPT_V3_SHA256)
finally:
    if _prior_formula is None:
        sys.modules.pop("formal_rchar_formula_v4", None)
    else:
        sys.modules["formal_rchar_formula_v4"] = _prior_formula
for _name in dir(_v3):
    if not _name.startswith("__"):
        globals().setdefault(_name, getattr(_v3, _name))

RCHAR_RECORD_TERM_BYTES = rchar_formula.RECORD_TERM_BYTES_PER_MAX_RECORD
RCHAR_FORMULA_VERSION = rchar_formula.FORMULA_VERSION
_OLD_VALIDATE_SPEC = _v3.validate_spec
_OLD_VALIDATE_SUPERVISOR = _v3.validate_supervisor


def validate_spec(spec):
    require(isinstance(spec, dict) and spec.get("schema") == "skillformer_parent_receipt_spec_v4",
            "spec schema differs from v4")
    limits = spec.get("expected_limits")
    require(isinstance(limits, dict) and set(limits) == (LIMIT_KEYS | {"max_records"})
            and type(limits["max_records"]) is int and limits["max_records"] > 0,
            "v4 max-record limit binding differs")
    expected_rchar = rchar_formula.rchar_limit_bytes(
        limits["shard_bytes"], limits["map_bytes"], limits["max_records"])
    require(limits["rchar"] == expected_rchar, "v4 rchar limit formula differs")
    shadow = json.loads(json.dumps(spec))
    shadow["schema"] = "skillformer_parent_receipt_spec_v3"
    shadow["expected_limits"].pop("max_records")
    shadow["expected_limits"]["rchar"] = (
        4 * (limits["shard_bytes"] + limits["map_bytes"]) + (512 << 20))
    return _OLD_VALIDATE_SPEC(shadow)


def validate_supervisor(value, limits):
    require(isinstance(value, dict)
            and value.get("schema") == "skillformer_proc_io_supervisor_receipt_v6",
            "supervisor receipt schema differs from v6")
    require(value.get("max_records") == limits["max_records"],
            "supervisor max_records differs from the v4 spec")
    require(value.get("rchar_formula_version") == RCHAR_FORMULA_VERSION,
            "supervisor rchar formula version differs")
    derivation = value.get("limit_derivation", {}).get("rchar")
    require(derivation == (
        "4 * (shard_bytes + map_bytes) + fixed 512 MiB environment allowance "
        "+ 12 MiB * pre-run-fixed max_records"),
        "supervisor rchar derivation text differs")
    shadow = json.loads(json.dumps(value))
    shadow["schema"] = "skillformer_proc_io_supervisor_receipt_v5"
    shadow.pop("max_records", None)
    shadow.pop("rchar_formula_version", None)
    return _OLD_VALIDATE_SUPERVISOR(shadow, limits)


_v3.validate_spec = validate_spec
_v3.validate_supervisor = validate_supervisor


def run(spec_path, spec_sha, output):
    receipt = _v3.run(spec_path, spec_sha, output)
    max_records = receipt["limits"].pop("max_records")
    receipt["rchar_formula"] = {
        "version": RCHAR_FORMULA_VERSION,
        "max_records": max_records,
        "record_term_bytes_per_max_record": RCHAR_RECORD_TERM_BYTES,
    }
    path = Path(output)
    pending = path.with_name(path.name + ".v4.pending")
    require(not os.path.lexists(pending), "v4 receipt pending path already exists")
    with open(pending, "xb") as handle:
        handle.write(canonical(receipt))
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(pending, path)
    return receipt


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        require(len(argv) == 3, "usage: formal_parent_receipt_v4.py SPEC SPEC_SHA256 OUTPUT")
        receipt = run(argv[0], argv[1], argv[2])
    except (Refused, OSError, ValueError, KeyError, TypeError, UnicodeError,
            json.JSONDecodeError) as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        return 2
    print(json.dumps({"status": receipt["status"], "role": receipt["role"],
                      "parent_log": receipt["parent_log"],
                      "records": receipt["records"]}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
