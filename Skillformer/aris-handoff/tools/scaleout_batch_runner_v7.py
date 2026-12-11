"""Runner v7: v5 transport with policy-pinned retry driver v16."""
from __future__ import annotations

import hashlib
import json
import re
import sys
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNNER_V5_SHA256 = "a5ea0feb08d777d238444cae920f343eee6741ddaa652d9d797b957fe72e1576"
DRIVER_V16_SHA256 = "4b948272d89ba6ececd6b0f3f126f74118909ed14f9e2e9a1f19bd1630ffba3b"
SHA256 = re.compile(r"[0-9a-f]{64}")


def load_exact(name, path, expected):
    raw = Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise RuntimeError("pinned runner-v7 dependency differs: " + Path(path).name)
    module = types.ModuleType(name)
    module.__file__ = str(path)
    module.__package__ = ""
    sys.modules[name] = module
    exec(compile(raw, str(path), "exec"), module.__dict__)
    return module


_v5 = load_exact("_skillformer_runner_v5_for_v7",
                 HERE / "scaleout_batch_runner_v5.py", RUNNER_V5_SHA256)


def load_driver():
    return load_exact("_skillformer_driver_v16_for_runner_v7",
                      HERE / "formal_scaleout_driver_v16.py", DRIVER_V16_SHA256)


def batch_extract(batch_id):
    entry, attempt, policy_sha = _v5._v4._v3._v1.require_policy(batch_id, "batch-extract")
    driver = load_driver()
    _v5._v4._v3._v1.require(entry.get("approved_driver_sha256") == DRIVER_V16_SHA256,
                            "approved driver is not pinned v16")
    _v5._v4._v3._v1.require(
        isinstance(entry.get("approved_retry_approval_sha256"), str)
        and SHA256.fullmatch(entry["approved_retry_approval_sha256"]) is not None,
        "approved retry record is not SHA-pinned")
    batch_dir = _v5._v4._v3._v1.BATCHES_ROOT / batch_id
    summary = driver.run_batch(
        str(batch_dir / "bundle" / "plan.json"), entry["approved_plan_sha256"],
        str(_v5._v4._v3._v1.POLICY), policy_sha, "scaleout_batch_" + batch_id,
        str(batch_dir / (_v5._v4._v3._v1.RECORD_PREFIX["batch-extract"] + str(attempt))))
    print(json.dumps({"status": summary["status"],
                      "accepted": len(summary["accepted_parents"]),
                      "reason": summary["reason"]}, sort_keys=True))
    return 0 if summary["status"] == "COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED" else 2


_v5._v4._v3._v1.batch_extract = batch_extract
_v5._v4._v3._v1.__file__ = __file__


def main(argv=None):
    return _v5._v4._v3._v1.main(argv)


if __name__ == "__main__":
    raise SystemExit(main())
