"""Attempt 3: retain v1/v2 and prime Windows platform detection before Popen."""
from __future__ import annotations

import importlib.util
import platform
from pathlib import Path


HERE = Path(__file__).resolve().parent
SOURCE = HERE / "test_real_first8_bundle_to_worker_ssh_boundary_v2.py"
SPEC = importlib.util.spec_from_file_location("first8_boundary_v2_pinned", SOURCE)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("cannot load v2 boundary test")
v2 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(v2)
v1 = v2.v1

v1.TEST_ROOT = v1.HANDOFF / "test-evidence" / "FIRST8_D0_RUNTIME_V3"
v1.RESULT = v1.PREP / "FIRST_8_D0_REAL_BUNDLE_SSH_BOUNDARY_RESULT_V3.json"

_original_boundary_run = v1.boundary_run


def boundary_run_after_platform_probe(test_root):
    platform.system()
    return _original_boundary_run(test_root)


v1.boundary_run = boundary_run_after_platform_probe

if __name__ == "__main__":
    raise SystemExit(v1.main())
