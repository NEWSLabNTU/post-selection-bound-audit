"""Bundle validator v3 for the V0-only rchar x1.1 tool chain."""
from __future__ import annotations

import hashlib
import json
import sys
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
VALIDATOR_V2_SHA256 = "dc9cc4b5aba1f24b1aea073262b3505fe77cb4745d0f70f3871d89fa712555ee"
DRIVER_V14_SHA256 = "9808aaceaf44e31c3807414dff903430b58085081133a7346287e75fb44f8ce8"
WORKER_V14_SHA256 = "37c3bef5e2554ee08c56b0c4b31ee6a578d6f5fbd7b1ede207f22a06929bf911"
FORMULA_V5_SHA256 = "8c18be8afb344862688731f3e31c6bae534c5168e0d960c8d32b97200e53a7cd"
PREPARER_V6_SHA256 = "12c36442884616a87515e43065f4de195d7fb0eb78f8dfe9bfc7c7779489d1be"


def load_exact(name, path, expected):
    raw = Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise RuntimeError("pinned bundle-v3 dependency differs: " + Path(path).name)
    module = types.ModuleType(name); module.__file__ = str(path); module.__package__ = ""
    sys.modules[name] = module
    exec(compile(raw, str(path), "exec"), module.__dict__)
    return module


_v2 = load_exact("_skillformer_bundle_validator_v2_for_v3",
                 HERE / "validate_scaleout_bundle_v2.py", VALIDATOR_V2_SHA256)
driver = load_exact("_skillformer_driver_v14_for_bundle_v3",
                    HERE / "formal_scaleout_driver_v14.py", DRIVER_V14_SHA256)
worker = load_exact("_skillformer_worker_v14_for_bundle_v3",
                    HERE / "formal_scaleout_remote_worker_v14.py", WORKER_V14_SHA256)
formula = load_exact("_skillformer_formula_v5_for_bundle_v3",
                     HERE / "formal_rchar_formula_v5.py", FORMULA_V5_SHA256)
preparer = load_exact("_skillformer_preparer_v6_for_bundle_v3",
                      HERE / "prepare_scaleout_batch_v6.py", PREPARER_V6_SHA256)
_v2.driver = driver; _v2.worker = worker; _v2.preparer = preparer
_v2.builder._v4.driver = driver; _v2.builder._v4.worker = worker
_v2.builder._v4._v2.driver = driver; _v2.builder._v4._v2.worker = worker
_v2.DRIVER_SHA256 = DRIVER_V14_SHA256; _v2.WORKER_SHA256 = WORKER_V14_SHA256
_v2.FORMULA_SHA256 = FORMULA_V5_SHA256; _v2.PREPARER_SHA256 = PREPARER_V6_SHA256


class FormulaProxy:
    role = None
    def rchar_limit_bytes(self, shard, map_bytes, records):
        return formula.rchar_limit_bytes(self.role, shard, map_bytes, records)


proxy = FormulaProxy()
_v2.formula = proxy


def validate(spec_path, spec_sha, output):
    spec = json.loads(Path(spec_path).read_bytes())
    plan = json.loads(Path(spec["plan"]["path"]).read_bytes())
    proxy.role = plan["role"]
    result = _v2.validate(spec_path, spec_sha, output)
    result["schema"] = "skillformer_scaleout_bundle_validation_v3"
    result["v0_rchar_multiplier"] = "11/10 ceiling" if plan["role"] == "V0" else "not_applied"
    Path(output).write_bytes(_v2.canonical(result))
    return result


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        _v2.require(len(argv) == 3, "usage: validate_scaleout_bundle_v3.py SPEC SPEC_SHA OUTPUT")
        result = validate(argv[0], argv[1], argv[2])
    except Exception as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2
    print(json.dumps({"status": result["status"], "parent_count": result["parent_count"]}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

