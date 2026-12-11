"""Attempt 2: keep v1 evidence and fix only its pre-existing case directory."""
from __future__ import annotations

import importlib.util
import json
import shutil
from pathlib import Path


HERE = Path(__file__).resolve().parent
SOURCE = HERE / "test_real_first8_bundle_to_worker_ssh_boundary_v1.py"
SPEC = importlib.util.spec_from_file_location("first8_boundary_v1_pinned", SOURCE)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("cannot load v1 boundary test")
v1 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(v1)

v1.TEST_ROOT = v1.HANDOFF / "test-evidence" / "FIRST8_D0_RUNTIME_V2"
v1.RESULT = v1.PREP / "FIRST_8_D0_REAL_BUNDLE_SSH_BOUNDARY_RESULT_V2.json"


def initialize_policy(case, batch_root, init_value):
    case.mkdir(parents=True, exist_ok=True)
    policy = case / "policy_copy.json"
    shutil.copyfile(v1.POLICY, policy)
    init_path = v1.write_json(case / "init.json", init_value)
    v1.gate._v8.BATCHES_ROOT = batch_root
    v1.runner._v1.BATCHES_ROOT = batch_root
    v1.runner._v1.POLICY = policy
    v1.call_gate(
        "--mode", "init", "--entry", "scaleout_batch_" + v1.BATCH_ID,
        "--policy", str(policy), "--audit", str(case / "init_audit.json"),
        "--expected-before-sha256", v1.digest(policy),
        "--init-json", str(init_path))
    return policy


v1.initialize_policy = initialize_policy

if __name__ == "__main__":
    raise SystemExit(v1.main())
