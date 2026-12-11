"""Worker v14: role-aware verification for the V0-only rchar x1.1 limit."""
from __future__ import annotations

import copy
import hashlib
import sys
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORKER_V13_SHA256 = "0d3bed79c2d58ac18e9ccecdee8c457c1ed31122330538a210f07c8b23013ab0"
FORMULA_V5_SHA256 = "8c18be8afb344862688731f3e31c6bae534c5168e0d960c8d32b97200e53a7cd"


def load_exact(name, path, expected):
    raw = Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise RuntimeError("pinned worker-v14 dependency differs: " + Path(path).name)
    module = types.ModuleType(name)
    module.__file__ = str(path)
    module.__package__ = ""
    sys.modules[name] = module
    exec(compile(raw, str(path), "exec"), module.__dict__)
    return module


formula = load_exact("_skillformer_rchar_formula_v5_for_worker_v14",
                     HERE / "formal_rchar_formula_v5.py", FORMULA_V5_SHA256)
_v13 = load_exact("_skillformer_worker_v13_for_v14",
                  HERE / "formal_scaleout_remote_worker_v13.py", WORKER_V13_SHA256)
_base = _v13._v12._v11
_old_validate = _v13._v12.validate_request
_old_expected = _v13._v12.expected_extraction_argv


def expected_extraction_argv(value, limits, work, attempt, role_dir, evidence):
    argv = list(_old_expected(value, limits, work, attempt, role_dir, evidence))
    index = argv.index("--max-records")
    argv[index:index] = ["--role", value["role"]]
    return argv


def validate_request(value, supplied, expected_cutoff, expected_stat_sha,
                     expected_map_sha, expected_clock_binding):
    role = value.get("role")
    expected = formula.rchar_limit_bytes(
        role, supplied["shard_bytes"], supplied["map_bytes"], supplied["max_records"])
    _base.require(supplied.get("rchar_limit") == expected,
                  "role-aware rchar limit formula differs")
    shadow_value = copy.deepcopy(value)
    shadow_supplied = dict(supplied)
    old = _v13._v12.rchar_formula.rchar_limit_bytes(
        supplied["shard_bytes"], supplied["map_bytes"], supplied["max_records"])
    shadow_value["expected_limits"]["rchar_limit"] = old
    shadow_supplied["rchar_limit"] = old
    return _old_validate(shadow_value, shadow_supplied, expected_cutoff,
                         expected_stat_sha, expected_map_sha, expected_clock_binding)


_v13._v12.expected_extraction_argv = expected_extraction_argv
_v13._v12.validate_request = validate_request
_base.expected_extraction_argv = expected_extraction_argv
_base.validate_request = validate_request
_base.__file__ = __file__
run = _base.run


def __getattr__(name):
    return getattr(_base, name)


def main(argv=None):
    return _base.main(argv)


if __name__ == "__main__":
    raise SystemExit(main())
