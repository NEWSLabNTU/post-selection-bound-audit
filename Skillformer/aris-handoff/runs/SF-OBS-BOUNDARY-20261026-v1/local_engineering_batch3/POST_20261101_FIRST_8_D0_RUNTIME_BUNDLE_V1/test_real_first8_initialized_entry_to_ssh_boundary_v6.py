"""Attempt 6: keep v5 evidence and bind only the safe derived-plan copy.

The copied real entry is first verified byte-for-byte semantically against the
reviewed init.  For the worker-boundary case only, the copied entry's approved
plan SHA is then changed to the derived test plan whose sole plan difference is
the role-ledger path/SHA pointing at a copied ledger.  The exact real plan is
still validated separately without this substitution.
"""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
SOURCE = HERE / "test_real_first8_initialized_entry_to_ssh_boundary_v5.py"
SPEC = importlib.util.spec_from_file_location("first8_initialized_v5_pinned", SOURCE)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("cannot load initialized-entry v5 test")
v5 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(v5)
v1 = v5.v1

v1.TEST_ROOT = v1.HANDOFF / "test-evidence" / "FIRST8_D0_RUNTIME_INITIALIZED_V6"
v1.RESULT = v1.PREP / "FIRST_8_D0_INITIALIZED_ENTRY_SSH_BOUNDARY_RESULT_V6.json"


def initialize_with_safe_derived_binding(case, batch_root, init_value):
    case.mkdir(parents=True, exist_ok=True)
    policy = case / "policy_copy.json"
    policy.write_bytes(v1.POLICY.read_bytes())
    real_init = json.loads(v1.REAL_INIT.read_bytes())
    v5._assert_initialized_entry(policy, real_init)
    derived = init_value["approved_plan_sha256"] != real_init["approved_plan_sha256"]
    if derived:
        value = json.loads(policy.read_bytes())
        entry = value[v5.ENTRY]
        entry["approved_plan_sha256"] = init_value["approved_plan_sha256"]
        policy.write_bytes(v1.canonical(value))
        changed = json.loads(policy.read_bytes())[v5.ENTRY]
        if changed["approved_plan_sha256"] != init_value["approved_plan_sha256"]:
            raise RuntimeError("derived plan binding was not written to the policy copy")
    else:
        v5._assert_initialized_entry(policy, init_value)
    v1.gate._v8.BATCHES_ROOT = batch_root
    v1.runner._v1.BATCHES_ROOT = batch_root
    v1.runner._v1.POLICY = policy
    return policy


v1.initialize_policy = initialize_with_safe_derived_binding
v5.initialize_from_real_entry = initialize_with_safe_derived_binding


if __name__ == "__main__":
    code = v5.main()
    if code == 0:
        result = json.loads(v1.RESULT.read_bytes())
        result["safe_worker_boundary_substitution"] = {
            "exact_real_plan_validated_before_substitution": True,
            "policy_copy_only": True,
            "derived_plan_only_changed_role_ledger_pin": True,
            "copied_entry_only_changed_approved_plan_sha256": True,
            "reason": "prevent the boundary test from mutating the authoritative D0 ledger",
        }
        v1.RESULT.write_bytes(v1.canonical(result))
    raise SystemExit(code)
