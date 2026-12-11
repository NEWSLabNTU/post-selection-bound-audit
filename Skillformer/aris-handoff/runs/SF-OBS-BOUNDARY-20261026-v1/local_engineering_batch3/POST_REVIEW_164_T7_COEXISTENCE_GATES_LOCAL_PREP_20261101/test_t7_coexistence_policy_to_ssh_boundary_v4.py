"""Isolated-startup entry for the v3 T7 coexistence boundary tests.

Attempt 3 showed that ``python -I`` intentionally omits the script directory
from ``sys.path``.  The v3 test and its failed evidence stay unchanged.  This
entry adds only its own fixed directory, imports v3, and runs that test module.
"""
from __future__ import annotations

import sys
import unittest
from pathlib import Path


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import test_t7_coexistence_policy_to_ssh_boundary_v3 as _v3


if __name__ == "__main__":
    unittest.main(module=_v3, verbosity=2)
