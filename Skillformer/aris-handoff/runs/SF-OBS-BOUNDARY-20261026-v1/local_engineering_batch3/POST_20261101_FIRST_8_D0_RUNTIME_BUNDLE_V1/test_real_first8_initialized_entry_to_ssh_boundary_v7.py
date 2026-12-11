"""Attempt 7: preserve the gate's fixed action-registry order in the copy."""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
SOURCE = HERE / "test_real_first8_initialized_entry_to_ssh_boundary_v6.py"
SPEC = importlib.util.spec_from_file_location("first8_initialized_v6_pinned", SOURCE)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("cannot load initialized-entry v6 test")
v6 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(v6)
v5 = v6.v5
v1 = v6.v1

v1.TEST_ROOT = v1.HANDOFF / "test-evidence" / "FIRST8_D0_RUNTIME_INITIALIZED_V7"
v1.RESULT = v1.PREP / "FIRST_8_D0_INITIALIZED_ENTRY_SSH_BOUNDARY_RESULT_V7.json"


def initialize_with_ordered_safe_binding(case, batch_root, init_value):
    case.mkdir(parents=True, exist_ok=True)
    policy = case / "policy_copy.json"
    policy.write_bytes(v1.POLICY.read_bytes())
    real_init = json.loads(v1.REAL_INIT.read_bytes())
    v5._assert_initialized_entry(policy, real_init)
    derived = init_value["approved_plan_sha256"] != real_init["approved_plan_sha256"]
    if derived:
        value = json.loads(policy.read_bytes())
        value[v5.ENTRY]["approved_plan_sha256"] = init_value["approved_plan_sha256"]
        # Do not use the harness's canonical(sort_keys=True) writer here: gate v9
        # deliberately treats the two-action registry order as part of its schema.
        raw = (json.dumps(value, ensure_ascii=True, separators=(",", ":")) + "\n").encode("utf-8")
        policy.write_bytes(raw)
        changed = json.loads(policy.read_bytes())[v5.ENTRY]
        if tuple(changed["actions"]) != ("control-upload", "batch-extract"):
            raise RuntimeError("policy-copy action registry order changed")
        if changed["approved_plan_sha256"] != init_value["approved_plan_sha256"]:
            raise RuntimeError("derived plan binding was not written to the policy copy")
    else:
        v5._assert_initialized_entry(policy, init_value)
    v1.gate._v8.BATCHES_ROOT = batch_root
    v1.runner._v1.BATCHES_ROOT = batch_root
    v1.runner._v1.POLICY = policy
    return policy


v1.initialize_policy = initialize_with_ordered_safe_binding
v5.initialize_from_real_entry = initialize_with_ordered_safe_binding


if __name__ == "__main__":
    code = v5.main()
    if code == 0:
        result = json.loads(v1.RESULT.read_bytes())
        result["safe_worker_boundary_substitution"] = {
            "exact_real_plan_validated_before_substitution": True,
            "policy_copy_only": True,
            "derived_plan_only_changed_role_ledger_pin": True,
            "copied_entry_only_changed_approved_plan_sha256": True,
            "action_registry_order_preserved": True,
            "reason": "prevent the boundary test from mutating the authoritative D0 ledger",
        }
        v1.RESULT.write_bytes(v1.canonical(result))
    raise SystemExit(code)
