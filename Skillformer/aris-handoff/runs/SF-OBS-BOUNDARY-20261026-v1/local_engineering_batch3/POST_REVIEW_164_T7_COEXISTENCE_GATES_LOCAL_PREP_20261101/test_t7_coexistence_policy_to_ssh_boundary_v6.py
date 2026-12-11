"""Use a short disposable root for the real run_batch boundary test.

Attempt 5 reached the real driver but the deeply nested package temp path made
the next evidence filename exceed the Windows host path limit.  All prior test
files and evidence stay unchanged.  This entry changes only the disposable
temp parent, primes platform detection as v5 did, and runs the exact v3 tests.
"""
from __future__ import annotations

import platform
import sys
import unittest
from pathlib import Path


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import test_t7_coexistence_policy_to_ssh_boundary_v3 as _v3


_v3.TEST_TEMP_ROOT = Path(r"D:\Codex\Skillformer\LOCAL_TEST_TEMP_T7_V6")
_original_reach = _v3.BatchExtractCoexistenceBoundaryTests.reach_extract_boundary


def _reach_after_platform_probe(self, running):
    platform.system()
    return _original_reach(self, running)


_v3.BatchExtractCoexistenceBoundaryTests.reach_extract_boundary = (
    _reach_after_platform_probe)


if __name__ == "__main__":
    unittest.main(module=_v3, verbosity=2)
