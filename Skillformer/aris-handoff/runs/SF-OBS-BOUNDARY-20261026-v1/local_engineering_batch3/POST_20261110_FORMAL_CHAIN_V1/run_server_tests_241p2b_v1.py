# -*- coding: utf-8 -*-
"""Server test runner for package 2b on the 241 site (test only; 2026-11-14).

run_server_tests_241p2_v1 (2a runner: reviewed transport, 241 probe check, the 2a upload set and suites) with the
package-2b folders (POST_20261113_STEP2_V1/P2B and CHAIN_S2E, Python files only) and the 2b suites added. Tests are not
registered runs; they never use the live execution policy.
usage: python -I -B run_server_tests_241p2b_v1.py <label> <probe_label> <suite> [<suite> ...]
"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run_server_tests_241p2_v1 as p2  # noqa: E402

s2 = p2.s2
P2B = s2.STEP2 + "/P2B"
CHAIN_S2E = s2.STEP2 + "/CHAIN_S2E"
s2.v1.DIRS = s2.v1.DIRS + [P2B, CHAIN_S2E]
s2.v1.DIR_SUFFIXES = dict(s2.v1.DIR_SUFFIXES, **{P2B: {".py"}, CHAIN_S2E: {".py"}})
s2.v1.SUITES = dict(s2.v1.SUITES, **{"p2bunit": (P2B, "test_p2b_units_v1.py", 1800),
                                     "p2bledger": (P2B, "test_p2b_ledger_v1.py", 900),
                                     "p2bprep": (P2B, "test_p2b_prepare_v1.py", 3600),
                                     "life2b": (P2B, "test_p2b_lifecycle_v1.py", 5400),
                                     "p2bedet": (P2B, "test_p2b_edet_v1.py", 3600)})

if __name__ == "__main__":
    raise SystemExit(s2.main(*sys.argv[1:]))
