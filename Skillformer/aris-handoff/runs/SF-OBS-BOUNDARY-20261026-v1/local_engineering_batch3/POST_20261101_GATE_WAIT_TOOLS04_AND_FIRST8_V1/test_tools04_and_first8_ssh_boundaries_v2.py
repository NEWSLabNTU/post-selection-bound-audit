"""Attempt 2: preserve the bounded-run interruption and use fresh evidence paths."""
from __future__ import annotations

import importlib.util
from pathlib import Path


HERE = Path(__file__).resolve().parent
SOURCE = HERE / "test_tools04_and_first8_ssh_boundaries_v1.py"
SPEC = importlib.util.spec_from_file_location("tools04_first8_boundary_v1_for_v2", SOURCE)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("cannot load v1 boundary harness")
v1 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(v1)
v1.TEST_ROOT = v1.HANDOFF / "test-evidence" / "TOOLS04_AND_FIRST8_V2"
v1.TOOLS_RESULT = v1.PREP / "RCHARV4TOOLS04_POLICY_TO_SSH_BOUNDARY_RESULT_V2.json"
v1.BUNDLE_RESULT = v1.PREP / "FIRST_8_D0_REAL_BUNDLE_SSH_BOUNDARY_RESULT_V6.json"


if __name__ == "__main__":
    raise SystemExit(v1.main())
