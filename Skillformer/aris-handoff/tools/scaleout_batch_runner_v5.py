"""Runner v5: v4 transport and 1 MiB upload ceiling with driver v14."""
from __future__ import annotations

import hashlib
import json
import sys
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNNER_V4_SHA256 = "a608442b8590b2a21a5d22d595ae0f62795ed5b3acee1ef117d415eec0fe646d"
DRIVER_V14_SHA256 = "9808aaceaf44e31c3807414dff903430b58085081133a7346287e75fb44f8ce8"


def load_exact(name, path, expected):
    raw = Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise RuntimeError("pinned runner-v5 dependency differs: " + Path(path).name)
    module = types.ModuleType(name); module.__file__ = str(path); module.__package__ = ""
    sys.modules[name] = module
    exec(compile(raw, str(path), "exec"), module.__dict__)
    return module


_v4 = load_exact("_skillformer_runner_v4_for_v5",
                 HERE / "scaleout_batch_runner_v4.py", RUNNER_V4_SHA256)


def load_driver():
    return load_exact("_skillformer_driver_v14_for_runner_v5",
                      HERE / "formal_scaleout_driver_v14.py", DRIVER_V14_SHA256)


def batch_extract(batch_id):
    entry, attempt, policy_sha = _v4._v3._v1.require_policy(batch_id, "batch-extract")
    driver = load_driver()
    _v4._v3._v1.require(entry.get("approved_driver_sha256") == DRIVER_V14_SHA256,
                        "approved driver is not pinned v14")
    batch_dir = _v4._v3._v1.BATCHES_ROOT / batch_id
    summary = driver.run_batch(
        str(batch_dir / "bundle" / "plan.json"), entry["approved_plan_sha256"],
        str(_v4._v3._v1.POLICY), policy_sha, "scaleout_batch_" + batch_id,
        str(batch_dir / (_v4._v3._v1.RECORD_PREFIX["batch-extract"] + str(attempt))))
    print(json.dumps({"status": summary["status"],
                      "accepted": len(summary["accepted_parents"]),
                      "reason": summary["reason"]}, sort_keys=True))
    return 0 if summary["status"] == "COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED" else 2


_v4._v3._v1.batch_extract = batch_extract
_v4._v3._v1.__file__ = __file__


def main(argv=None):
    return _v4._v3._v1.main(argv)


if __name__ == "__main__":
    raise SystemExit(main())
