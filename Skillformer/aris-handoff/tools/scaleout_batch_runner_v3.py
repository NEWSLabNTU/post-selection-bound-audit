"""SHA-pinned runner for v13 gate-wait scale-out batches.

Version 2 remains unchanged.  This adapter preserves the reviewed v1 runner's
policy semantics and shell-free SSH transport, loads exact driver-v13 bytes,
and fixes control-upload timeouts to cover the bounded 1,800-second pre-write
wait plus explicit remote/local margins.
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
DRIVER_V13_SHA256 = "630d26c4579c48c8ddb9b6179bd125eabb2ec7d4b9bda11de2a6185e1137fad9"
CONTROL_GATE_V2_SHA256 = "16cb9a0b03a0cc9249dff9fefbf9fd59f34882560bf3a14cb9816d6495416211"


def _load_exact(name, path, expected):
    raw = Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise RuntimeError("pinned batch-runner dependency SHA-256 mismatch: %s" % Path(path).name)
    module = types.ModuleType(name)
    module.__file__ = str(path)
    module.__package__ = ""
    module.__loader__ = None
    sys.modules[name] = module
    try:
        exec(compile(raw, str(path), "exec"), module.__dict__)
    except BaseException:
        if sys.modules.get(name) is module:
            del sys.modules[name]
        raise
    return module


control_gate = _load_exact("_skillformer_control_upload_gate_v2_for_runner_v3",
                           _HERE / "formal_control_upload_gate_v2.py",
                           CONTROL_GATE_V2_SHA256)
_v1 = _load_exact("_skillformer_scaleout_batch_runner_v1_pinned_for_v3",
                  _HERE / "scaleout_batch_runner_v1.py", RUNNER_V1_SHA256)
CONTROL_REMOTE_SCRIPT_TIMEOUT_SECONDS = control_gate.CONTROL_REMOTE_SCRIPT_TIMEOUT_SECONDS
CONTROL_SSH_LIMIT_SECONDS = control_gate.CONTROL_LOCAL_SSH_TIMEOUT_SECONDS
_v1.REMOTE_SCRIPT_TIMEOUT_SECONDS = CONTROL_REMOTE_SCRIPT_TIMEOUT_SECONDS
_v1.CONTROL_SSH_LIMIT_SECONDS = CONTROL_SSH_LIMIT_SECONDS


def load_driver():
    try:
        return _load_exact("_skillformer_formal_scaleout_driver_v13_pinned",
                           _HERE / "formal_scaleout_driver_v13.py", DRIVER_V13_SHA256)
    except RuntimeError as exc:
        raise _v1.Refused(str(exc))


def batch_extract(batch_id):
    entry, attempt, policy_sha = _v1.require_policy(batch_id, "batch-extract")
    driver = load_driver()
    _v1.require(entry.get("approved_driver_sha256") == DRIVER_V13_SHA256,
                "approved driver is not the pinned v13 bytes")
    _v1.require(_v1.sha256_file(driver.__file__) == DRIVER_V13_SHA256,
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


_v1.__file__ = __file__
_v1.batch_extract = batch_extract


def __getattr__(name):
    return getattr(_v1, name)


def main(argv=None):
    return _v1.main(argv)


if __name__ == "__main__":
    raise SystemExit(main())

