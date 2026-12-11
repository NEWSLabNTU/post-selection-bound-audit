"""Attempt 2: preserve attempt 1 evidence and use a fresh equal-length root.

The first orchestration attempt created its evidence root before the command
was interrupted and therefore cannot be reused.  The tested implementation
and assertions are unchanged.
"""
from __future__ import annotations

import importlib.util
from pathlib import Path


SOURCE = Path(__file__).with_name("test_d0b05_real_length_boundary_v1.py")
SPEC = importlib.util.spec_from_file_location("d0b05_boundary_v1_for_attempt2", SOURCE)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("cannot load d0b05 boundary attempt 1")
v1 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(v1)

component = "D0B05_REAL_LENGTH_BOUNDARY_ATTEMPT2".ljust(41, "x")
v1.TEST_COMPONENT = component
v1.TEST_ROOT = v1.HANDOFF / "test-evidence" / component
v1.RESULT = v1.PREP / "D0B05_REAL_LENGTH_BOUNDARY_RESULT_V2.json"


if __name__ == "__main__":
    raise SystemExit(v1.main())
