"""Static checker v2: v1 checks plus exact role-aware rchar limits."""
from __future__ import annotations

import hashlib
import json
import os
import sys
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
STATIC_V1_SHA256 = "07d24146230a2c30b6ae06659c0784e7032e82f629b54e3e3192d03d326a0ce8"
DRIVER_V14_SHA256 = "9808aaceaf44e31c3807414dff903430b58085081133a7346287e75fb44f8ce8"
FORMULA_V5_SHA256 = "8c18be8afb344862688731f3e31c6bae534c5168e0d960c8d32b97200e53a7cd"
BATCH_SOURCES_V4_SHA256 = "212446f0e990987a78f70ebbf51874b2bc9c32ddc1c3c3a360d779b875b356b9"


def load_exact(name, path, expected):
    raw = Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise RuntimeError("pinned static-v2 dependency differs: " + Path(path).name)
    module = types.ModuleType(name); module.__file__ = str(path); module.__package__ = ""
    sys.modules[name] = module
    exec(compile(raw, str(path), "exec"), module.__dict__)
    return module


_v1 = load_exact("_skillformer_static_v1_for_v2",
                 HERE / "validate_scaleout_batch_static_v1.py", STATIC_V1_SHA256)
driver = load_exact("_skillformer_driver_v14_for_static_v2",
                    HERE / "formal_scaleout_driver_v14.py", DRIVER_V14_SHA256)
formula = load_exact("_skillformer_formula_v5_for_static_v2",
                     HERE / "formal_rchar_formula_v5.py", FORMULA_V5_SHA256)
_v1.driver = driver
_v1.BATCH_SOURCES_V3_SHA256 = BATCH_SOURCES_V4_SHA256


def validate(spec_path, expected_spec_sha256, output_path):
    result = _v1.validate(spec_path, expected_spec_sha256, output_path)
    spec = json.loads(Path(spec_path).read_bytes())
    plan = json.loads(Path(spec["plan"]["path"]).read_bytes())
    role = plan["role"]
    bundle_root = Path(spec["bundle_root"])
    checks = []
    for job in plan["jobs"]:
        request_path = bundle_root / job["parent_log"] / "worker_request.json"
        _v1.require(request_path.is_file() and not request_path.is_symlink(),
                    "worker request is absent: " + job["parent_log"])
        _v1.require(hashlib.sha256(request_path.read_bytes()).hexdigest()
                    == job["worker_request"]["sha256"],
                    "worker request SHA differs: " + job["parent_log"])
        limits = json.loads(request_path.read_bytes())["expected_limits"]
        expected = formula.rchar_limit_bytes(
            role, limits["shard_bytes"], limits["map_bytes"], limits["max_records"])
        _v1.require(limits["rchar_limit"] == expected,
                    "role-aware rchar limit differs: " + job["parent_log"])
        checks.append({"parent_log": job["parent_log"], "rchar_limit": expected})
    result["schema"] = "skillformer_scaleout_batch_static_validation_v2"
    result["role_aware_rchar_checks"] = checks
    Path(output_path).write_bytes(_v1.canonical(result))
    return result


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        _v1.require(len(argv) == 3, "usage: validate_scaleout_batch_static_v2.py SPEC SPEC_SHA OUTPUT")
        result = validate(argv[0], argv[1], argv[2])
    except Exception as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2
    print(json.dumps({"status": result["status"], "batch_id": result["batch_id"]}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
