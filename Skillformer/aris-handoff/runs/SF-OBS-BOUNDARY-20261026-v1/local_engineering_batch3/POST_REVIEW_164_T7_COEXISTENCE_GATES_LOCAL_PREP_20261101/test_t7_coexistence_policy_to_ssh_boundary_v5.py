"""Prime Windows platform detection before the v3 worker-SSH boundary patch.

Attempt 4 proved that the first patched ``Popen`` was Python's internal
``platform.system()`` probe (``shell=True``), not the worker SSH.  The v3/v4
tests and evidence remain unchanged.  This entry primes that read-only cache,
then runs the exact v3 test module; the only patched call inside each test can
therefore be the reviewed driver's worker ``ssh.exe`` launch.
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


_original_reach = _v3.BatchExtractCoexistenceBoundaryTests.reach_extract_boundary


def _reach_after_platform_probe(self, running):
    platform.system()
    return _original_reach(self, running)


_v3.BatchExtractCoexistenceBoundaryTests.reach_extract_boundary = (
    _reach_after_platform_probe)


if __name__ == "__main__":
    unittest.main(module=_v3, verbosity=2)
