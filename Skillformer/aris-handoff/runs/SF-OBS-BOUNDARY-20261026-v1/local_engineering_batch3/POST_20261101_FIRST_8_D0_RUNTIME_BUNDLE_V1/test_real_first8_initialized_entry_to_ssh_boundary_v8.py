"""Attempt 8: use a short evidence root for the Windows path-length limit."""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
SOURCE = HERE / "test_real_first8_initialized_entry_to_ssh_boundary_v7.py"
SPEC = importlib.util.spec_from_file_location("first8_initialized_v7_pinned", SOURCE)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("cannot load initialized-entry v7 test")
v7 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(v7)
v5 = v7.v5
v1 = v7.v1

v1.TEST_ROOT = v1.HANDOFF / "test-evidence" / "F8I8"
v1.RESULT = v1.PREP / "FIRST_8_D0_INITIALIZED_ENTRY_SSH_BOUNDARY_RESULT_V8.json"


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
            "short_evidence_root_used_for_windows_path_limit": True,
            "reason": "prevent the boundary test from mutating the authoritative D0 ledger",
        }
        v1.RESULT.write_bytes(v1.canonical(result))
    raise SystemExit(code)
