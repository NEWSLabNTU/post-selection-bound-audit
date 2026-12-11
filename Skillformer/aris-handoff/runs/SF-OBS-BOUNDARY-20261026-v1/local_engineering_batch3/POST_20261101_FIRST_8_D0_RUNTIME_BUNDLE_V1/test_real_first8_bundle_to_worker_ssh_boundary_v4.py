"""Attempt 4: validate the watched v2 bundle and stop before worker SSH.

The historical attempts and the 08:55 v1 bundle remain unchanged.  This wrapper
reuses their reviewed boundary harness, points it at the watched v2 bytes, and
checks the cutoff derived by the real driver.  Only subprocess.Popen at the
worker SSH boundary is replaced; no server connection is made.
"""
from __future__ import annotations

import importlib.util
import platform
from datetime import datetime, timezone
from pathlib import Path


HERE = Path(__file__).resolve().parent
SOURCE = HERE / "test_real_first8_bundle_to_worker_ssh_boundary_v2.py"
SPEC = importlib.util.spec_from_file_location("first8_boundary_v2_for_watch", SOURCE)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("cannot load v2 boundary harness")
v2 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(v2)
v1 = v2.v1

v1.BATCH_ID = "full_d0_batch01_runtime_v2"
v1.REAL_BATCH = v1.BATCHES / v1.BATCH_ID
v1.REAL_PLAN = v1.REAL_BATCH / "bundle" / "plan.json"
v1.REAL_INIT = v1.PREP / "FIRST_8_D0_RUNTIME_POLICY_INIT_V2.json"
v1.REAL_REQUEST = v1.PREP / "FIRST_8_D0_FULL_BATCH_EXECUTION_REQUEST_V2.md"
v1.TEST_ROOT = v1.HANDOFF / "test-evidence" / "FIRST8_D0_RUNTIME_WATCH_V1"
v1.RESULT = v1.PREP / "FIRST_8_D0_REAL_BUNDLE_SSH_BOUNDARY_RESULT_V4.json"
v1.EXPECTED = dict(v1.EXPECTED)
v1.EXPECTED["plan"] = (
    "5862bade2e092c1444c7998bf1736d1de4ef25feb14d5f40eb5652ca53ab99dd"
)
v1.EXPECTED["request"] = (
    "bdf9997422fc1fbde8b42cdeccce22b75f1edf065a0808cb2103c3a4d73ca9d2"
)

_original_exact_plan_validation = v1.exact_plan_validation
_original_boundary_run = v1.boundary_run


def exact_plan_validation_for_watch(test_root):
    result = _original_exact_plan_validation(test_root)
    actual = datetime.fromisoformat(result["cutoff_utc"])
    expected = datetime(2026, 11, 1, 13, 32, tzinfo=timezone.utc)
    if actual != expected:
        raise RuntimeError(
            "real driver cutoff differs: %s != %s" % (actual.isoformat(), expected.isoformat())
        )
    result["cutoff_local"] = "2026-11-01T21:32:00+08:00"
    result["cutoff_formula_verified"] = True
    return result


def boundary_run_after_platform_probe(test_root):
    # Prime Windows platform detection before Popen is replaced.  The first
    # replaced Popen must therefore be the worker SSH boundary itself.
    platform.system()
    return _original_boundary_run(test_root)


v1.exact_plan_validation = exact_plan_validation_for_watch
v1.boundary_run = boundary_run_after_platform_probe


if __name__ == "__main__":
    raise SystemExit(v1.main())
