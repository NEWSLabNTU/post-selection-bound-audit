"""Attempt 2: preserve attempt 1 evidence and use a fresh equal-length root.

Attempt 1 was interrupted by the local orchestration wait boundary after it
had written partial synthetic evidence; it produced no final result.  The
tested implementation and assertions are unchanged.
"""
from __future__ import annotations

import importlib.util
from pathlib import Path


SOURCE = Path(__file__).with_name("test_a0b02_real_length_boundary_v1.py")
SPEC = importlib.util.spec_from_file_location("a0b02_boundary_v1_for_attempt2", SOURCE)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("cannot load a0b02 boundary attempt 1")
v1 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(v1)

component = "A0B02_REAL_LENGTH_BOUNDARY_ATTEMPT2".ljust(41, "x")
v1.TEST_COMPONENT = component
v1.TEST_ROOT = v1.HANDOFF / "test-evidence" / component
v1.RESULT = v1.PREP / "A0B02_REAL_LENGTH_BOUNDARY_RESULT_V2.json"


if __name__ == "__main__":
    raise SystemExit(v1.main())
