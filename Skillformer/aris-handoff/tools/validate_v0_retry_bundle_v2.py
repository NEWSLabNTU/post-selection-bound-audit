"""Validate one V0 retry bundle against an externally fixed approval SHA."""
from __future__ import annotations

import hashlib
import json
import re
import sys
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
VALIDATOR_V3_SHA256 = "fb34a42ed1acda6bd04a948dd2c1355be0a2b2332acd5cef278b64eb9150c8f3"
DRIVER_V16_SHA256 = "4b948272d89ba6ececd6b0f3f126f74118909ed14f9e2e9a1f19bd1630ffba3b"
PREPARER_RETRY_V2_SHA256 = "00078da1c3b1d0729ed553ba93beec4d3735785563a7bc04aa08ffc9fea37dee"
SHA256 = re.compile(r"[0-9a-f]{64}")


def load_exact(name, path, expected):
    raw = Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise RuntimeError("pinned retry-validator-v2 dependency differs: " + Path(path).name)
    module = types.ModuleType(name)
    module.__file__ = str(path)
    module.__package__ = ""
    sys.modules[name] = module
    exec(compile(raw, str(path), "exec"), module.__dict__)
    return module


base = load_exact("_skillformer_bundle_validator_v3_for_retry_v2",
                  HERE / "validate_scaleout_bundle_v3.py", VALIDATOR_V3_SHA256)
driver = load_exact("_skillformer_driver_v16_for_retry_validator_v2",
                    HERE / "formal_scaleout_driver_v16.py", DRIVER_V16_SHA256)
retry_preparer = load_exact("_skillformer_retry_preparer_v2_for_validator",
                            HERE / "prepare_v0_retry_batch_v2.py", PREPARER_RETRY_V2_SHA256)
base._v2.driver = driver
base.driver = driver


def validate(spec_path, spec_sha, expected_retry_sha, output):
    base._v2.require(SHA256.fullmatch(expected_retry_sha or "") is not None,
                     "expected retry approval SHA-256 differs")
    spec = json.loads(Path(spec_path).read_bytes())
    plan = json.loads(Path(spec["plan"]["path"]).read_bytes())
    base.proxy.role = plan["role"]
    base._v2.require(plan["role"] == "V0" and len(plan["jobs"]) == 1,
                     "retry bundle must contain exactly one V0 job")
    job = plan["jobs"][0]
    sidecar = (Path(plan["role_ledger"]["path"]).parent / "retry_approvals"
               / (job["attempt_id"] + ".json"))
    base._v2.require(sidecar.is_file() and not sidecar.is_symlink(),
                     "retry approval sidecar is absent")
    raw = sidecar.read_bytes()
    actual_sha = hashlib.sha256(raw).hexdigest()
    base._v2.require(actual_sha == expected_retry_sha,
                     "retry approval differs from the externally approved SHA-256")
    approval = json.loads(raw)
    base._v2.require(retry_preparer.canonical(approval) == raw
                     and approval.get("schema") == "skillformer_parent_retry_approval_v1"
                     and approval.get("parent_log") == job["parent_log"]
                     and approval.get("new_attempt_id") == job["attempt_id"]
                     and approval.get("request_sha256") == job["request_sha256"]
                     and approval.get("policy_sha256") == job["policy_sha256"],
                     "retry approval identity/binding differs")
    real = retry_preparer.ledger_v2.validate_ledger_chain(
        plan["role_ledger"]["path"], plan["role_ledger"]["sha256"])
    rows = [row for row in real["entries"] if row["parent_log"] == job["parent_log"]]
    base._v2.require(len(rows) == 1 and rows[0]["state"] == "FAILED_PRESERVED",
                     "retry parent real pre-run ledger state differs")
    result = base._v2.validate(spec_path, spec_sha, output)
    base._v2.require(len(result["worker_checks"]) == 1
                     and result["worker_checks"][0]["parent_log"] == job["parent_log"],
                     "retry worker result coverage differs")
    result["worker_checks"][0]["ledger_state"] = "FAILED_PRESERVED"
    result["worker_checks"][0]["validation_shadow_state"] = "NOT_STARTED"
    result["schema"] = "skillformer_v0_retry_bundle_validation_v2"
    result["retry_parent"] = job["parent_log"]
    result["retry_approval_sha256"] = actual_sha
    result["approved_retry_approval_sha256"] = expected_retry_sha
    result["driver_sha256"] = DRIVER_V16_SHA256
    result["preparer_sha256"] = PREPARER_RETRY_V2_SHA256
    Path(output).write_bytes(base._v2.canonical(result))
    return result


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        base._v2.require(len(argv) == 4,
                         "usage: validate_v0_retry_bundle_v2.py SPEC SPEC_SHA RETRY_SHA OUTPUT")
        result = validate(argv[0], argv[1], argv[2], argv[3])
    except Exception as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2
    print(json.dumps({"status": result["status"],
                      "retry_parent": result["retry_parent"]}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
