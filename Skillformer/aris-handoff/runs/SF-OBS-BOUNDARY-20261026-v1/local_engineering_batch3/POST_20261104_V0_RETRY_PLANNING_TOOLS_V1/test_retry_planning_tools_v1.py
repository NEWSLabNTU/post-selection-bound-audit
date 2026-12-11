from __future__ import annotations

import copy
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
TOOLS = ROOT / "aris-handoff" / "tools"
sys.path.insert(0, str(TOOLS))

import formal_extraction_ledger_v2 as ledger
import formal_scaleout_driver_v15 as driver

PKG = Path(__file__).resolve().parent
ROOT = next(path for path in (PKG, *PKG.parents) if (path / "AGENTS.md").is_file())
PLAN = ROOT / "aris-handoff" / "runs" / "SF-OBS-BOUNDARY-20261026-v1" / "local_engineering_batch3" / "SCALEOUT_BATCHES_20261031" / "vr03" / "bundle" / "plan.json"


def expect_refusal(fn, label):
    try:
        fn()
    except Exception:
        return {"name": label, "passed": True}
    raise AssertionError(label + " was accepted")


def main():
    plan = json.loads(PLAN.read_bytes())
    job = plan["jobs"][0]
    ledger_pin = plan["role_ledger"]
    value = ledger.validate_ledger_chain(ledger_pin["path"], ledger_pin["sha256"])
    entry = [row for row in value["entries"] if row["parent_log"] == job["parent_log"]][0]
    sidecar = Path(ledger_pin["path"]).parent / "retry_approvals" / (job["attempt_id"] + ".json")
    pin = {"path": str(sidecar), "sha256": hashlib.sha256(sidecar.read_bytes()).hexdigest()}
    change = driver._original_make_transition("V0", job["parent_log"],
                                              "FAILED_PRESERVED", "RUNNING", job,
                                              "2026-11-03T23:50:00+08:00")
    change["retry_approval"] = pin
    ledger.validate_retry_approval(pin, value, entry, change)
    tests = [{"name": "real_failed_parent_good_pin", "passed": True}]

    bad = json.loads(sidecar.read_bytes())
    bad["new_attempt_id"] = "wrong-attempt"
    bad_path = PKG / "test-evidence" / "bad_retry_approval.json"
    bad_path.parent.mkdir(mode=0o700, exist_ok=True)
    bad_path.write_bytes((json.dumps(bad, sort_keys=True, separators=(",", ":")) + "\n").encode())
    bad_pin = {"path": str(bad_path), "sha256": hashlib.sha256(bad_path.read_bytes()).hexdigest()}
    tests.append(expect_refusal(lambda: ledger.validate_retry_approval(
        bad_pin, value, entry, {**change, "retry_approval": bad_pin}),
        "wrong_new_attempt_rejected"))

    wrong_request = copy.deepcopy(change)
    wrong_request["request_sha256"] = "0" * 64
    tests.append(expect_refusal(lambda: ledger.validate_retry_approval(
        pin, value, entry, wrong_request), "wrong_request_sha_rejected"))

    summary = {
        "schema": "skillformer_v0_retry_planning_test_v1",
        "status": "PASS" if all(row["passed"] for row in tests) else "FAIL",
        "tests": tests,
        "real_parent": job["parent_log"],
        "real_ledger_sha256": ledger_pin["sha256"],
        "retry_approval_sha256": pin["sha256"],
        "server_connected": False,
        "real_policy_modified": False,
    }
    output = PKG / "test-evidence" / "TEST_RESULT_V1.json"
    output.write_bytes((json.dumps(summary, sort_keys=True, separators=(",", ":")) + "\n").encode())
    print(json.dumps(summary, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
