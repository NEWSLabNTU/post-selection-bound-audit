"""Remote worker v12 with the adopted max-record rchar formula.

v11 is preserved.  v12 reuses its gates, fixed wrapper, handshake, cleanup,
stderr whitelist and A/D0/V0 boundaries.  It adds ``--max-records`` to the
supervisor command, validates the adopted rchar formula, and emits a receipt-v4
spec.  The exact sibling is loaded explicitly, so ``python -I -B`` startup is
also testable without ambient import paths.
"""
from __future__ import annotations

import copy
import hashlib
import json
import sys
import types
from pathlib import Path


_HERE = Path(__file__).resolve().parent
if str(_HERE) not in sys.path:
    sys.path.insert(0, str(_HERE))
RCHAR_FORMULA_V4_SHA256 = "ceb1e253648d410ae567c7c006541b7aa0b8c5733681c48d8cb0ea3d79c954a6"
WORKER_V11_SHA256 = "f59a2208c586e68da498761d1990c493df3e0a595ed746b8aa5b7aadf242cef4"


def _verified_bytes(path, expected):
    data = Path(path).read_bytes()
    if hashlib.sha256(data).hexdigest() != expected:
        raise RuntimeError("pinned scale-out worker dependency SHA-256 mismatch: %s" % Path(path).name)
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
        "_skillformer_formal_scaleout_remote_worker_v11_pinned",
        _HERE / "formal_scaleout_remote_worker_v11.py", WORKER_V11_SHA256)
finally:
    if _prior_formula is None:
        sys.modules.pop("formal_rchar_formula_v4", None)
    else:
        sys.modules["formal_rchar_formula_v4"] = _prior_formula
for _name in dir(_v11):
    if not _name.startswith("__"):
        globals().setdefault(_name, getattr(_v11, _name))

RCHAR_RECORD_TERM_BYTES = rchar_formula.RECORD_TERM_BYTES_PER_MAX_RECORD
RCHAR_FORMULA_VERSION = rchar_formula.FORMULA_VERSION
_OLD_EXPECTED_ARGV = _v11.expected_extraction_argv
_OLD_VALIDATE_REQUEST = _v11.validate_request
_OLD_NEW_FILE = _v11.new_file


def expected_extraction_argv(value, limits, work, attempt, role_dir, evidence):
    argv = list(_OLD_EXPECTED_ARGV(value, limits, work, attempt, role_dir, evidence))
    index = argv.index("--output-bytes-limit")
    argv[index:index] = ["--max-records", str(limits["max_records"])]
    return argv


def validate_request(value, supplied, expected_cutoff, expected_stat_sha,
                     expected_map_sha, expected_clock_binding):
    require(isinstance(supplied, dict) and set(supplied) == LIMIT_KEYS,
            "driver-supplied limit fields differ")
    expected_rchar = rchar_formula.rchar_limit_bytes(
        supplied["shard_bytes"], supplied["map_bytes"], supplied["max_records"])
    require(supplied["rchar_limit"] == expected_rchar,
            "adopted rchar limit formula differs")
    shadow_value = copy.deepcopy(value)
    shadow_supplied = dict(supplied)
    old_rchar = 4 * (supplied["shard_bytes"] + supplied["map_bytes"]) + (512 << 20)
    shadow_value["expected_limits"]["rchar_limit"] = old_rchar
    shadow_supplied["rchar_limit"] = old_rchar
    return _OLD_VALIDATE_REQUEST(shadow_value, shadow_supplied, expected_cutoff,
                                 expected_stat_sha, expected_map_sha,
                                 expected_clock_binding)


def new_file(path, raw, what):
    path = Path(path)
    if path.name == "parent_receipt_spec.json":
        value = json.loads(raw)
        require(value.get("schema") == "skillformer_parent_receipt_spec_v3",
                "legacy receipt spec schema differs before v12 upgrade")
        request = json.loads((path.parent / "remote_worker_request.json").read_bytes())
        max_records = request["expected_limits"]["max_records"]
        value["schema"] = "skillformer_parent_receipt_spec_v4"
        value["expected_limits"]["max_records"] = max_records
        raw = canonical(value)
    return _OLD_NEW_FILE(path, raw, what)


_v11.expected_extraction_argv = expected_extraction_argv
_v11.validate_request = validate_request
_v11.new_file = new_file
_v11.__file__ = __file__
run = _v11.run


def main(argv=None):
    return _v11.main(argv)


if __name__ == "__main__":
    raise SystemExit(main())
