"""Lifecycle-only repair of the v1 T7 coexistence boundary tests.

The v1 test and failed attempt evidence remain unchanged.  Its clock test class
removed the shared temporary parent before the batch class ran.  This wrapper
reuses every v1 test method and changes only class-level temporary-root setup
and teardown.
"""
from __future__ import annotations

import importlib.util
import sys
import unittest
from pathlib import Path


HERE = Path(__file__).resolve().parent
V1 = HERE / "test_t7_coexistence_policy_to_ssh_boundary_v1.py"
SPEC = importlib.util.spec_from_file_location("t7_coexistence_boundary_tests_v1", V1)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("cannot load v1 coexistence boundary tests")
_v1 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(_v1)


class ClockCoexistenceBoundaryTests(_v1.ClockCoexistenceBoundaryTests):
    @classmethod
    def setUpClass(cls):
        cls.real_policy_sha = _v1.sha(_v1.REAL_POLICY)
        _v1.TEST_TEMP_ROOT.mkdir(exist_ok=False)

    @classmethod
    def tearDownClass(cls):
        # Batch tests below reuse this parent.  Final cleanup happens there.
        pass


class BatchCoexistenceBoundaryTests(_v1.BatchCoexistenceBoundaryTests):
    @classmethod
    def setUpClass(cls):
        _v1.TEST_TEMP_ROOT.mkdir(exist_ok=True)

    @classmethod
    def tearDownClass(cls):
        if _v1.TEST_TEMP_ROOT.is_dir() and not any(_v1.TEST_TEMP_ROOT.iterdir()):
            _v1.TEST_TEMP_ROOT.rmdir()


class CudaVisibilityBindingTests(_v1.CudaVisibilityBindingTests):
    pass


if __name__ == "__main__":
    unittest.main(verbosity=2)
