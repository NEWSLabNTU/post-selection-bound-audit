"""Validate one explicit V0 preserved-failure retry bundle."""
from __future__ import annotations

import hashlib
import json
import sys
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
VALIDATOR_V3_SHA256 = "fb34a42ed1acda6bd04a948dd2c1355be0a2b2332acd5cef278b64eb9150c8f3"
DRIVER_V15_SHA256 = "a405af20b62c2595b06a57c53cb6a808643d8ac0cc3590058388c66e9cce5e51"
PREPARER_RETRY_SHA256 = "9ea6f55e74158d69a5b1ccf46143b75ff21057e7f4d90f0bcb1424f11e70ffb2"


def load_exact(name, path, expected):
    raw = Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise RuntimeError("pinned retry-validator dependency differs: " + Path(path).name)
    module = types.ModuleType(name)
    module.__file__ = str(path)
    module.__package__ = ""
    sys.modules[name] = module
    exec(compile(raw, str(path), "exec"), module.__dict__)
    return module


base = load_exact("_skillformer_bundle_validator_v3_for_retry",
                  HERE / "validate_scaleout_bundle_v3.py", VALIDATOR_V3_SHA256)
driver = load_exact("_skillformer_driver_v15_for_retry_validator",
                    HERE / "formal_scaleout_driver_v15.py", DRIVER_V15_SHA256)
retry_preparer = load_exact("_skillformer_retry_preparer_for_validator",
                            HERE / "prepare_v0_retry_batch_v1.py", PREPARER_RETRY_SHA256)
base._v2.driver = driver
base.driver = driver


def validate(spec_path, spec_sha, output):
    spec = json.loads(Path(spec_path).read_bytes())
    plan = json.loads(Path(spec["plan"]["path"]).read_bytes())
    base.proxy.role = plan["role"]
    result = base._v2.validate(spec_path, spec_sha, output)
    base._v2.require(plan["role"] == "V0" and len(plan["jobs"]) == 1,
                     "retry bundle must contain exactly one V0 job")
    job = plan["jobs"][0]
    sidecar = (Path(plan["role_ledger"]["path"]).parent / "retry_approvals"
               / (job["attempt_id"] + ".json"))
    base._v2.require(sidecar.is_file() and not sidecar.is_symlink(),
                     "retry approval sidecar is absent")
    approval = json.loads(sidecar.read_bytes())
    base._v2.require(retry_preparer.canonical(approval) == sidecar.read_bytes()
                     and approval.get("schema") == "skillformer_parent_retry_approval_v1"
                     and approval.get("parent_log") == job["parent_log"]
                     and approval.get("new_attempt_id") == job["attempt_id"]
                     and approval.get("request_sha256") == job["request_sha256"]
                     and approval.get("policy_sha256") == job["policy_sha256"],
                     "retry approval identity/binding differs")
    result["schema"] = "skillformer_v0_retry_bundle_validation_v1"
    result["retry_parent"] = job["parent_log"]
    result["retry_approval_sha256"] = hashlib.sha256(sidecar.read_bytes()).hexdigest()
    Path(output).write_bytes(base._v2.canonical(result))
    return result


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        base._v2.require(len(argv) == 3,
                         "usage: validate_v0_retry_bundle_v1.py SPEC SPEC_SHA OUTPUT")
        result = validate(argv[0], argv[1], argv[2])
    except Exception as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2
    print(json.dumps({"status": result["status"],
                      "retry_parent": result["retry_parent"]}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
