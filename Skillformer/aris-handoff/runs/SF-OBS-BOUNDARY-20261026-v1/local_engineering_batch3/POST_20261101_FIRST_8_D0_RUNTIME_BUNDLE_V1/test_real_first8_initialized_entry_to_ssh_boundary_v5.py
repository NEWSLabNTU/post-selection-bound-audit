"""Confirm the initialized real entry through both local SSH boundaries.

The real policy is copied after its reviewed, all-locked init.  Gate open/close
operations occur only on those copies.  The control-upload SSH and first worker
SSH subprocess creation calls are replaced, so this test cannot connect to the
server or mutate the authoritative role ledger.
"""
from __future__ import annotations

import importlib.util
import json
import platform
import shutil
import subprocess
from pathlib import Path
from unittest import mock


HERE = Path(__file__).resolve().parent
SOURCE = HERE / "test_real_first8_bundle_to_worker_ssh_boundary_v4.py"
SPEC = importlib.util.spec_from_file_location("first8_watch_v4_initialized", SOURCE)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("cannot load watched v4 boundary harness")
v4 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(v4)
v1 = v4.v1

ENTRY = "scaleout_batch_" + v1.BATCH_ID
v1.TEST_ROOT = v1.HANDOFF / "test-evidence" / "FIRST8_D0_RUNTIME_INITIALIZED_V5"
v1.RESULT = v1.PREP / "FIRST_8_D0_INITIALIZED_ENTRY_SSH_BOUNDARY_RESULT_V5.json"


def _assert_initialized_entry(policy, init_value):
    value = json.loads(Path(policy).read_bytes())
    if ENTRY not in value:
        raise RuntimeError("initialized batch entry is absent from the real-policy copy")
    entry = value[ENTRY]
    bindings = {
        "approved_gate_sha256": "approved_gate_sha256",
        "approved_runner_sha256": "approved_runner_sha256",
        "approved_plan_sha256": "approved_plan_sha256",
        "approved_driver_sha256": "approved_driver_sha256",
        "approved_ledger_v2_sha256": "approved_ledger_v2_sha256",
        "approved_upload_manifest_sha256": "approved_upload_manifest_sha256",
        "approved_role": "approved_role",
    }
    for entry_key, init_key in bindings.items():
        if entry.get(entry_key) != init_value[init_key]:
            raise RuntimeError("initialized entry binding differs: " + entry_key)
    if entry.get("batch_id") != v1.BATCH_ID:
        raise RuntimeError("initialized entry batch id differs")
    if entry.get("execution_forbidden") is not True or entry.get("active_action") is not None:
        raise RuntimeError("initialized entry is not locked")
    true_switches = sorted(
        key for key, item in entry.items()
        if key.endswith("_authorized") and item is True
    )
    if true_switches:
        raise RuntimeError("initialized entry has true authorization switches: %r" % true_switches)
    for action in ("control-upload", "batch-extract"):
        state = entry["actions"][action]
        if (state["attempts_started"] != 0 or state["status"] != "NOT_STARTED"
                or state["result_status"] != "NOT_STARTED"
                or state["active_approval"] is not None):
            raise RuntimeError("initialized action is not pristine: " + action)
    return {"entry_locked": True, "true_authorization_switches": []}


def initialize_from_real_entry(case, batch_root, init_value):
    case.mkdir(parents=True, exist_ok=True)
    policy = case / "policy_copy.json"
    shutil.copyfile(v1.POLICY, policy)
    _assert_initialized_entry(policy, init_value)
    v1.gate._v8.BATCHES_ROOT = batch_root
    v1.runner._v1.BATCHES_ROOT = batch_root
    v1.runner._v1.POLICY = policy
    return policy


v1.initialize_policy = initialize_from_real_entry


def control_upload_boundary(test_root):
    case = test_root / "control_upload_ssh_boundary"
    batch_root = case / "batches"
    shutil.copytree(v1.REAL_BATCH, batch_root / v1.BATCH_ID)
    init_value = json.loads(v1.REAL_INIT.read_bytes())
    policy = initialize_from_real_entry(case, batch_root, init_value)
    opened = v1.open_action(case, policy, "control-upload", v1.EXPECTED["plan"])
    captured = {}

    def popen_boundary(*args, **kwargs):
        captured["args"] = args
        captured["kwargs"] = kwargs
        raise v1.BoundaryReached()

    platform.system()
    reached = False
    try:
        with mock.patch.object(subprocess, "Popen", side_effect=popen_boundary):
            v1.runner.main([v1.BATCH_ID, "control-upload"])
    except v1.BoundaryReached:
        reached = True
    if not reached:
        raise RuntimeError("control-upload SSH Popen boundary was not reached")
    v1.close_action(case, policy, "control-upload", opened, True)
    argv = captured["args"][0]
    if not str(argv[0]).lower().endswith("ssh.exe"):
        raise RuntimeError("control-upload boundary is not ssh.exe")
    if captured["kwargs"].get("shell") is not False:
        raise RuntimeError("control-upload did not use shell=False")
    value = json.loads(policy.read_bytes())[ENTRY]
    if value["execution_forbidden"] is not True or value["active_action"] is not None:
        raise RuntimeError("policy copy was not relocked after control boundary")
    return {
        "control_upload_ssh_popen_reached": True,
        "only_ssh_popen_replaced": True,
        "shell": False,
        "ssh_executable": str(argv[0]),
        "policy_copy_locked_after_boundary": True,
    }


def main():
    for path, expected in (
            (v1.gate.__file__, v1.EXPECTED["gate"]),
            (v1.runner.__file__, v1.EXPECTED["runner"]),
            (v1.driver.__file__, v1.EXPECTED["driver"]),
            (v1.REAL_PLAN, v1.EXPECTED["plan"]),
            (v1.REAL_REQUEST, v1.EXPECTED["request"])):
        if v1.digest(path) != expected:
            raise RuntimeError("fixed SHA differs: %s" % path)
    init_value = json.loads(v1.REAL_INIT.read_bytes())
    real_entry = _assert_initialized_entry(v1.POLICY, init_value)
    if v1.TEST_ROOT.exists() or v1.RESULT.exists():
        raise RuntimeError("test evidence target already exists")
    v1.TEST_ROOT.mkdir(parents=True)
    policy_sha_before = v1.digest(v1.POLICY)
    plan_sha_before = v1.digest(v1.REAL_PLAN)
    ledger_path = json.loads(v1.REAL_PLAN.read_bytes())["role_ledger"]["path"]
    ledger_sha_before = v1.digest(ledger_path)

    exact = v1.exact_plan_validation(v1.TEST_ROOT)
    control = control_upload_boundary(v1.TEST_ROOT)
    worker = v1.boundary_run(v1.TEST_ROOT)

    if v1.digest(v1.POLICY) != policy_sha_before:
        raise RuntimeError("real policy changed during initialized-entry test")
    if v1.digest(v1.REAL_PLAN) != plan_sha_before:
        raise RuntimeError("real plan changed during initialized-entry test")
    if v1.digest(ledger_path) != ledger_sha_before:
        raise RuntimeError("authoritative ledger changed during initialized-entry test")
    result = {
        "schema": "skillformer_first8_initialized_entry_ssh_boundary_test_v1",
        "status": "PASS",
        "server_connection_performed": False,
        "real_policy_modified": False,
        "real_plan_modified": False,
        "authoritative_ledger_modified": False,
        "real_policy_sha256": policy_sha_before,
        "real_plan_sha256": plan_sha_before,
        "real_ledger_sha256": ledger_sha_before,
        "real_entry_before_test": real_entry,
        "exact_plan_validation": exact,
        "control_upload_ssh_boundary": control,
        "worker_ssh_boundary": worker,
    }
    v1.RESULT.write_bytes(v1.canonical(result))
    print(json.dumps({
        "status": "PASS",
        "result": str(v1.RESULT),
        "cutoff_local": exact["cutoff_local"],
        "parents_audited": len(exact["cuda_chain_rows"]),
        "control_upload_boundary": True,
        "worker_boundary": True,
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
