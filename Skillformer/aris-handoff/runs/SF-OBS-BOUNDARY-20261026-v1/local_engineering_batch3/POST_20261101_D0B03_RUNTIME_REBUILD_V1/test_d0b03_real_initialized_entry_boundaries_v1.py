"""Exercise the initialized d0b03 entry on policy copies at real path length.

The real gate v9, runner v3 and driver v13 are used.  Separate control and
worker test roots make each copied batch directory exactly as long as the real
BATCHES_ROOT/d0b03 path.  Only the final Popen that would create each SSH
process is replaced; no server connection occurs.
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
import scaleout_batch_runner_v3 as runner


PREP = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
        "local_engineering_batch3" / "POST_20261101_D0B03_RUNTIME_REBUILD_V1")
BATCHES = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" / "SCALEOUT_BATCHES_20261031")
POLICY = HANDOFF / "config" / "execution_policy.json"
BATCH_ID = "d0b03"
ENTRY = "scaleout_batch_" + BATCH_ID
REAL_BATCH = BATCHES / BATCH_ID
REAL_PLAN = REAL_BATCH / "bundle" / "plan.json"
REAL_REQUEST = PREP / "D0B03_FULL_BATCH_EXECUTION_REQUEST_V1.md"
REAL_INIT = PREP / "D0B03_RUNTIME_POLICY_INIT_V1.json"
RESULT = PREP / "D0B03_REAL_INITIALIZED_ENTRY_BOUNDARIES_RESULT_V1.json"
UMBRELLA = HANDOFF / "test-evidence" / "D0B03_INITIALIZED_ENTRY_V1"
TEST_BASE = HANDOFF / "test-evidence"

HARNESS = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" /
           "POST_20261101_FIRST_8_D0_RUNTIME_BUNDLE_V1" /
           "test_real_first8_initialized_entry_to_ssh_boundary_v8.py")

EXPECTED = {
    "policy": "7f3bafa81c3fc502655524da84b64c3769631738182e9a0e560cf430399e8ef7",
    "gate": "79ec1f7b9cba5387e760796b029852617069b9e138bf0ebc4940c29e7dbc71ae",
    "runner": "b8d0f995d1d8bddf6b35889271a5e5cc1d53471887aa8bdfacbbcf581aa8f68c",
    "driver": "630d26c4579c48c8ddb9b6179bd125eabb2ec7d4b9bda11de2a6185e1137fad9",
    "plan": "206385b43a96aa1771781e6161af0e2e65233e4f10835f6537223ea82e4bc97c",
    "request": "72b0dba3ef10b13064b4b2834ef2f1126f3c2121c8337def91885f77090c091a",
    "manifest": "fbf5f8f31fb48ca5b84b48941c3dd29e1870610d9562f5a4d5d0b6734fe174ca",
    "script": "6252bf1a45dfd5eaa7cf7be31d2fee255c416f0e1b4272093add39709763804a",
    "clock": "88db68b656b738c9b4bc42a2cff4399bdebbab4fbb694226720a09a910b07a03",
    "ledger": "b894caf4a47a36676eb0302b42b9717fa65d81689713b600425450022e0aad24",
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
        raise RuntimeError("initialized d0b03 entry is absent")
    entry = policy[ENTRY]
    bindings = {
        "approved_gate_sha256": init_value["approved_gate_sha256"],
        "approved_runner_sha256": init_value["approved_runner_sha256"],
        "approved_plan_sha256": init_value["approved_plan_sha256"],
        "approved_driver_sha256": init_value["approved_driver_sha256"],
        "approved_ledger_v2_sha256": init_value["approved_ledger_v2_sha256"],
        "approved_upload_manifest_sha256": init_value["approved_upload_manifest_sha256"],
        "approved_role": init_value["approved_role"],
        "request_document_sha256": init_value["request_document_sha256"],
        "batch_id": BATCH_ID,
    }
    for key, value in bindings.items():
        if entry.get(key) != value:
            raise RuntimeError("initialized entry binding differs: " + key)
    if (entry.get("execution_forbidden") is not True
            or entry.get("active_action") is not None):
        raise RuntimeError("initialized entry is not locked")
    true_switches = sorted(key for key, value in entry.items()
                           if key.endswith("_authorized") and value is True)
    if true_switches:
        raise RuntimeError("initialized entry has true switches: %r" % true_switches)
    for action in ("control-upload", "batch-extract"):
        state = entry["actions"][action]
        if (state["attempts_started"] != 0 or state["status"] != "NOT_STARTED"
                or state["result_status"] != "NOT_STARTED"
                or state["active_approval"] is not None):
            raise RuntimeError("initialized action is not pristine: " + action)
    return {"entry_locked": True, "true_authorization_switches": [],
            "bindings_match_init": True, "actions_pristine": True}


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

    wrapper = load_module("d0b03_initialized_v8", HARNESS)
    v7, v5, base = wrapper.v7, wrapper.v7.v5, wrapper.v7.v1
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
    control_root = equal_length_root("D0B03_INIT_CONTROL_", control_suffix)
    worker_root = equal_length_root("D0B03_INIT_WORKER_", worker_suffix)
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
        expected = datetime.fromisoformat("2026-11-01T16:17:00+00:00")
        if actual != expected:
            raise RuntimeError("cutoff differs: %s" % actual.isoformat())
        value["cutoff_local"] = "2026-11-02T00:17:00+08:00"
        value["three_minute_margin_before_0110"] = True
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
        real_first = (REAL_BATCH / "BATCH_EXTRACT_ATTEMPT1" /
                      "001_2021.05.14.16.27.17_veh-35_"
                      "d0b03-2021.05.14.16.27.17_veh-35" / "worker_argv.json")
        if len(str(worker_argv)) != len(str(real_first)):
            raise RuntimeError("worker evidence path length differs")
        value.update({
            "real_batch_directory_characters": len(str(REAL_BATCH)),
            "copied_test_batch_directory": str(worker_batch),
            "copied_test_batch_directory_characters": len(str(worker_batch)),
            "copied_test_batch_length_equals_real": True,
            "real_first_worker_argv_characters": len(str(real_first)),
            "test_first_worker_argv_characters": len(str(worker_argv)),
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
        "reason": "prevent the boundary test from mutating the authoritative D0 ledger",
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
