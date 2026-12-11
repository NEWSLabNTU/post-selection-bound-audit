"""SHA-pinned scale-out batch runner for the adopted rchar-v4 tool chain.

Version 1 remains unchanged.  This adapter reuses its control-upload path and
policy semantics, but the extraction action loads the exact reviewed driver
v12 bytes.  A mismatched driver or runner approval is refused before
``run_batch`` can be called.  The entry starts under ``python -I -B``.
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

RUNNER_V1_SHA256 = "8ef4cc3ac1dc127a236ea346d0335b6d29fd6e153fab027584bfc9f404d87226"
DRIVER_V12_SHA256 = "a3d924ad7c95a082730169ec3eada07edfc30ce7aef1fb256bafa194edd57812"


def _verified_bytes(path, expected):
    data = Path(path).read_bytes()
    if hashlib.sha256(data).hexdigest() != expected:
        raise RuntimeError("pinned batch-runner dependency SHA-256 mismatch: %s" % Path(path).name)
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


_v1 = _load_exact(
    "_skillformer_scaleout_batch_runner_v1_pinned",
    _HERE / "scaleout_batch_runner_v1.py", RUNNER_V1_SHA256)


def load_driver():
    try:
        return _load_exact(
            "_skillformer_formal_scaleout_driver_v12_pinned",
            _HERE / "formal_scaleout_driver_v12.py", DRIVER_V12_SHA256)
    except RuntimeError as exc:
        raise _v1.Refused(str(exc))


def batch_extract(batch_id):
    entry, attempt, policy_sha = _v1.require_policy(batch_id, "batch-extract")
    driver = load_driver()
    _v1.require(entry.get("approved_driver_sha256") == DRIVER_V12_SHA256,
                "approved driver is not the pinned v12 bytes")
    _v1.require(_v1.sha256_file(driver.__file__) == DRIVER_V12_SHA256,
                "driver bytes are not approved")
    batch_dir = _v1.BATCHES_ROOT / batch_id
    plan = batch_dir / "bundle" / "plan.json"
    summary = driver.run_batch(
        str(plan), entry["approved_plan_sha256"], str(_v1.POLICY), policy_sha,
        "scaleout_batch_" + batch_id,
        str(batch_dir / (_v1.RECORD_PREFIX["batch-extract"] + str(attempt))))
    print(json.dumps({"status": summary["status"],
                      "accepted": len(summary["accepted_parents"]),
                      "unclosed_running_parent": summary["unclosed_running_parent"],
                      "reason": summary["reason"]}, sort_keys=True))
    return 0 if summary["status"] == "COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED" else 2


# Functions defined in v1 read its module globals.  Point those globals at this
# entry so its existing runner-SHA gate and control-upload receipt bind v2.
_v1.__file__ = __file__
_v1.batch_extract = batch_extract


def __getattr__(name):
    return getattr(_v1, name)


def main(argv=None):
    return _v1.main(argv)


if __name__ == "__main__":
    raise SystemExit(main())
