"""Attempt 2: validate request bindings at their real per-action location."""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
SOURCE = HERE / "test_d0b03_real_initialized_entry_boundaries_v1.py"
SPEC = importlib.util.spec_from_file_location("d0b03_initialized_boundary_v1", SOURCE)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("cannot load d0b03 initialized-entry v1 test")
v1 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(v1)

v1.RESULT = HERE / "D0B03_REAL_INITIALIZED_ENTRY_BOUNDARIES_RESULT_V2.json"
v1.UMBRELLA = v1.HANDOFF / "test-evidence" / "D0B03_INITIALIZED_ENTRY_V2"


def verify_real_entry_v2():
    init_value = json.loads(v1.REAL_INIT.read_bytes())
    policy = json.loads(v1.POLICY.read_bytes())
    if v1.ENTRY not in policy:
        raise RuntimeError("initialized d0b03 entry is absent")
    entry = policy[v1.ENTRY]
    bindings = {
        "approved_gate_sha256": init_value["approved_gate_sha256"],
        "approved_runner_sha256": init_value["approved_runner_sha256"],
        "approved_plan_sha256": init_value["approved_plan_sha256"],
        "approved_driver_sha256": init_value["approved_driver_sha256"],
        "approved_ledger_v2_sha256": init_value["approved_ledger_v2_sha256"],
        "approved_upload_manifest_sha256": init_value["approved_upload_manifest_sha256"],
        "approved_role": init_value["approved_role"],
        "batch_id": v1.BATCH_ID,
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
                or state["active_approval"] is not None
                or state["request_document_sha256"]
                != init_value["request_document_sha256"]):
            raise RuntimeError("initialized action is not pristine/bound: " + action)
    return {"entry_locked": True, "true_authorization_switches": [],
            "bindings_match_init": True,
            "per_action_request_bindings_match_init": True,
            "actions_pristine": True}


v1.verify_real_entry = verify_real_entry_v2

if __name__ == "__main__":
    raise SystemExit(v1.main())
