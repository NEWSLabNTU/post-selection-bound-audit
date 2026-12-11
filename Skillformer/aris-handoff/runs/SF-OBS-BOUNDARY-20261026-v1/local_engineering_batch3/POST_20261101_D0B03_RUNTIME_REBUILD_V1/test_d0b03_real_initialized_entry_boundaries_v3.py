"""Attempt 3: use the real cutoff helper beneath the obsolete 21:32 wrapper."""
from __future__ import annotations

import importlib.util
from pathlib import Path


HERE = Path(__file__).resolve().parent
SOURCE = HERE / "test_d0b03_real_initialized_entry_boundaries_v2.py"
SPEC = importlib.util.spec_from_file_location("d0b03_initialized_boundary_v2", SOURCE)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("cannot load d0b03 initialized-entry v2 test")
v2 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(v2)
v1 = v2.v1

v1.HARNESS = HERE / "d0b03_initialized_harness_shim_v1.py"
v1.RESULT = HERE / "D0B03_REAL_INITIALIZED_ENTRY_BOUNDARIES_RESULT_V3.json"
v1.UMBRELLA = v1.HANDOFF / "test-evidence" / "D0B03_INITIALIZED_ENTRY_V3"

if __name__ == "__main__":
    raise SystemExit(v1.main())
