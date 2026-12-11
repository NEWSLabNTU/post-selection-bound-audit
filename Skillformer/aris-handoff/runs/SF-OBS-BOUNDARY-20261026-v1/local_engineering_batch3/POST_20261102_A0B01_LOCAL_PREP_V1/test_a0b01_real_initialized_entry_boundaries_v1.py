"""Exercise the initialized a0b01 entry on policy copies at real path length.

The real gate v9, runner v4 and driver v13 are used.  Separate control and
worker roots make each copied batch directory exactly as long as the real
BATCHES_ROOT/a0b01 path.  Only the final subprocess.Popen call that would
create each SSH process is replaced; no server connection occurs.  The
authoritative A ledger is copied before the worker boundary is exercised.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import platform
import sys
from datetime import datetime
from pathlib import Path


ROOT = Path(r"D:\Codex\Skillformer")
HANDOFF = ROOT / "aris-handoff"
TOOLS = HANDOFF / "tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import formal_scaleout_driver_v13 as driver
import scaleout_batch_runner_v4 as runner


PREP = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
        "local_engineering_batch3" / "POST_20261102_A0B01_LOCAL_PREP_V1")
BATCHES = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" / "SCALEOUT_BATCHES_20261031")
POLICY = HANDOFF / "config" / "execution_policy.json"
BATCH_ID = "a0b01"
ENTRY = "scaleout_batch_" + BATCH_ID
REAL_BATCH = BATCHES / BATCH_ID
REAL_PLAN = REAL_BATCH / "bundle" / "plan.json"
REAL_REQUEST = PREP / "A0B01_FULL_BATCH_EXECUTION_REQUEST_V1.md"
REAL_INIT = PREP / "A0B01_RUNTIME_POLICY_INIT_V1.json"
RESULT = PREP / "A0B01_REAL_INITIALIZED_ENTRY_BOUNDARIES_RESULT_V1.json"
UMBRELLA = HANDOFF / "test-evidence" / "A0B01_INITIALIZED_ENTRY_V1"
TEST_BASE = HANDOFF / "test-evidence"

HARNESS = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" /
           "POST_20261101_FIRST_8_D0_RUNTIME_BUNDLE_V1" /
           "test_real_first8_initialized_entry_to_ssh_boundary_v8.py")

EXPECTED = {
    "policy": "8eae7bd1d62b15532d264d274bf8f805c137d87c4a66b5a4305354b4469d6ee7",
    "gate": "79ec1f7b9cba5387e760796b029852617069b9e138bf0ebc4940c29e7dbc71ae",
    "runner": "a608442b8590b2a21a5d22d595ae0f62795ed5b3acee1ef117d415eec0fe646d",
    "driver": "630d26c4579c48c8ddb9b6179bd125eabb2ec7d4b9bda11de2a6185e1137fad9",
    "plan": "f81d7c62748f111f46997b8e478ed0ad0eb0d4de7acb0412837bacc996b392d3",
    "request": "deebf1fda830c5dd9c002e5960edfe9f3b9c5d30a5702bdb0f3357df0cf66737",
    "manifest": "c31d7688e8b3949f7a1d4ccfde2c8ab25bf7fb12b0f24fbc69cd098b54822a41",
    "script": "7f3f64c32cec8e3afcdaf654ac0260059882690db43f517ad4dbac221b45be31",
    "clock": "88db68b656b738c9b4bc42a2cff4399bdebbab4fbb694226720a09a910b07a03",
    "ledger": "35d2aaa7ce72d66d366464318665f1ae05d92981ea4c1aa7520cc67c29a97e6c",
}


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load %s" % path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def equal_length_root(label, suffix):
    needed = len(str(REAL_BATCH)) - len(str(TEST_BASE)) - 1 - len(suffix)
    if needed <= 0 or len(label) > needed:
        raise RuntimeError("cannot construct equal-length test root")
    root = TEST_BASE / label.ljust(needed, "x")
    if len(str(root) + suffix) != len(str(REAL_BATCH)):
        raise RuntimeError("equal-length root calculation differs")
    return root


def verify_real_entry():
    init_value = json.loads(REAL_INIT.read_bytes())
    policy = json.loads(POLICY.read_bytes())
    if ENTRY not in policy:
        raise RuntimeError("initialized a0b01 entry is absent")
    entry = policy[ENTRY]
    bindings = {
        "approved_gate_sha256": init_value["approved_gate_sha256"],
        "approved_runner_sha256": init_value["approved_runner_sha256"],
        "approved_plan_sha256": init_value["approved_plan_sha256"],
        "approved_driver_sha256": init_value["approved_driver_sha256"],
        "approved_ledger_v2_sha256": init_value["approved_ledger_v2_sha256"],
        "approved_upload_manifest_sha256": init_value["approved_upload_manifest_sha256"],
        "approved_role": init_value["approved_role"],
        "batch_id": BATCH_ID,
    }
    for key, value in bindings.items():
        if entry.get(key) != value:
            raise RuntimeError("initialized entry binding differs: " + key)
    if entry.get("execution_forbidden") is not True or entry.get("active_action") is not None:
        raise RuntimeError("initialized entry is not locked")
    true_switches = sorted(key for key, value in entry.items()
                           if key.endswith("_authorized") and value is True)
    if true_switches:
        raise RuntimeError("initialized entry has true switches: %r" % true_switches)
    for action in ("control-upload", "batch-extract"):
        state = entry["actions"][action]
        if (state["attempts_started"] != 0 or state["status"] != "NOT_STARTED"
                or state["result_status"] != "NOT_STARTED"
                or state["active_approval"] is not None
                or state["request_document_sha256"]
                != init_value["request_document_sha256"]):
            raise RuntimeError("initialized action is not pristine/bound: " + action)
    return {
        "entry_locked": True,
        "true_authorization_switches": [],
        "bindings_match_init": True,
        "per_action_request_bindings_match_init": True,
        "actions_pristine": True,
    }


def main():
    for path, expected in (
            (POLICY, EXPECTED["policy"]), (runner.__file__, EXPECTED["runner"]),
            (driver.__file__, EXPECTED["driver"]), (REAL_PLAN, EXPECTED["plan"]),
            (REAL_REQUEST, EXPECTED["request"]),
            (REAL_BATCH / "control_upload_manifest.json", EXPECTED["manifest"]),
            (REAL_BATCH / "control_upload.sh", EXPECTED["script"])):
        if sha(path) != expected:
            raise RuntimeError("fixed SHA differs: %s" % path)
    real_entry = verify_real_entry()
    if UMBRELLA.exists() or RESULT.exists():
        raise RuntimeError("test evidence target already exists")

    wrapper = load_module("a0b01_initialized_v8", HARNESS)
    v7, v5, base = wrapper.v7, wrapper.v7.v5, wrapper.v7.v1
    # The historical wrapper asserts an obsolete D0 cutoff.  The original
    # helper beneath it invokes the real driver-v13 validate_plan function.
    base.exact_plan_validation = v5.v4._original_exact_plan_validation
    base.runner = runner
    base.driver = driver
    base.BATCH_ID = BATCH_ID
    base.REAL_BATCH = REAL_BATCH
    base.REAL_PLAN = REAL_PLAN
    base.REAL_INIT = REAL_INIT
    base.REAL_REQUEST = REAL_REQUEST
    base.TEST_ROOT = UMBRELLA
    base.RESULT = RESULT
    base.EXPECTED = dict(base.EXPECTED)
    base.EXPECTED.update({
        "gate": EXPECTED["gate"], "runner": EXPECTED["runner"],
        "driver": EXPECTED["driver"], "plan": EXPECTED["plan"],
        "request": EXPECTED["request"], "clock": EXPECTED["clock"],
        "ledger": EXPECTED["ledger"],
    })
    v5.ENTRY = ENTRY

    control_suffix = "\\control_upload_ssh_boundary\\batches\\" + BATCH_ID
    worker_suffix = "\\worker_ssh_boundary\\batches\\" + BATCH_ID
    control_root = equal_length_root("A0B01_INIT_CONTROL_", control_suffix)
    worker_root = equal_length_root("A0B01_INIT_WORKER_", worker_suffix)
    control_batch = Path(str(control_root) + control_suffix)
    worker_batch = Path(str(worker_root) + worker_suffix)
    for path in (control_root, worker_root):
        if path.exists():
            raise RuntimeError("equal-length evidence target already exists: %s" % path)

    original_exact = base.exact_plan_validation
    original_control = v5.control_upload_boundary
    original_worker = base.boundary_run

    def exact(root):
        value = original_exact(root)
        actual = datetime.fromisoformat(value["cutoff_utc"])
        expected = datetime.fromisoformat("2026-11-02T09:55:00+00:00")
        if actual != expected:
            raise RuntimeError("cutoff differs: %s" % actual.isoformat())
        value["cutoff_local"] = "2026-11-02T17:55:00+08:00"
        value["a0b01_user_latest_batch_extract_start_local"] = (
            "2026-11-02T15:30:00+08:00")
        value["latest_start_is_earlier_than_driver_cutoff"] = True
        return value

    def control(_unused):
        value = original_control(control_root)
        if len(str(control_batch)) != len(str(REAL_BATCH)):
            raise RuntimeError("control test batch length differs")
        value.update({
            "real_batch_directory_characters": len(str(REAL_BATCH)),
            "copied_test_batch_directory": str(control_batch),
            "copied_test_batch_directory_characters": len(str(control_batch)),
            "copied_test_batch_length_equals_real": True,
        })
        return value

    def worker(_unused):
        platform.system()
        value = original_worker(worker_root)
        if len(str(worker_batch)) != len(str(REAL_BATCH)):
            raise RuntimeError("worker test batch length differs")
        worker_argv = Path(value["worker_argv_path"])
        parent = json.loads(REAL_PLAN.read_bytes())["jobs"][0]["parent_log"]
        attempt_id = BATCH_ID + "-" + parent
        real_first = (REAL_BATCH / "BATCH_EXTRACT_ATTEMPT1" /
                      ("001_" + parent + "_" + attempt_id) / "worker_argv.json")
        if len(str(worker_argv)) != len(str(real_first)):
            raise RuntimeError("worker evidence path length differs")
        value.update({
            "real_batch_directory_characters": len(str(REAL_BATCH)),
            "copied_test_batch_directory": str(worker_batch),
            "copied_test_batch_directory_characters": len(str(worker_batch)),
            "copied_test_batch_length_equals_real": True,
            "real_first_worker_argv_characters": len(str(real_first)),
            "test_first_worker_argv_characters": len(str(worker_argv)),
            "authoritative_role_ledger_role": "A",
        })
        return value

    base.exact_plan_validation = exact
    v5.control_upload_boundary = control
    base.boundary_run = worker
    code = v5.main()
    if code != 0:
        raise RuntimeError("initialized-entry harness returned %s" % code)

    result = json.loads(RESULT.read_bytes())
    result["initialized_real_entry"] = real_entry
    result["equal_length_boundaries"] = {
        "real_batch_directory_characters": len(str(REAL_BATCH)),
        "control_test_batch_directory_characters": len(str(control_batch)),
        "worker_test_batch_directory_characters": len(str(worker_batch)),
        "both_equal_real": True,
    }
    result["safe_worker_boundary_substitution"] = {
        "exact_real_plan_validated_before_substitution": True,
        "policy_copy_only": True,
        "derived_plan_only_changed_role_ledger_pin": True,
        "copied_entry_only_changed_approved_plan_sha256": True,
        "action_registry_order_preserved": True,
        "authoritative_role_ledger": "A",
        "reason": "prevent the boundary test from mutating the authoritative A ledger",
    }
    RESULT.write_bytes(base.canonical(result))
    print(json.dumps({
        "status": result["status"],
        "real_policy_sha256": result["real_policy_sha256"],
        "control_upload_boundary": result["control_upload_ssh_boundary"][
            "control_upload_ssh_popen_reached"],
        "worker_boundary": result["worker_ssh_boundary"]["worker_ssh_popen_reached"],
        "real_batch_directory_characters": len(str(REAL_BATCH)),
        "control_test_batch_directory_characters": len(str(control_batch)),
        "worker_test_batch_directory_characters": len(str(worker_batch)),
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
