# -*- coding: utf-8 -*-
"""Server test runner for package 2d on the 241 site (test only; 2026-11-15).

run_server_tests_241p2c_v1 (2c runner: reviewed transport, 241 probe check, the 2a, 2b and 2c upload sets and suites)
with the package-2d folders added: POST_20261113_STEP2_V1/P2D and CHAIN_S2T (Python files only) and FIXTURES_P2D
(.json and .md: byte copies of the real calibration ledger, entries, plan and the amendment v6.2 V2 text), and the 2d
suites. Tests are not registered runs; they never use the live execution policy or the live ledger.
usage: python -I -B run_server_tests_241p2d_v1.py <label> <probe_label> <suite> [<suite> ...]
"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run_server_tests_241p2c_v1 as p2c  # noqa: E402

s2 = p2c.s2
P2D = s2.STEP2 + "/P2D"
CHAIN_S2T = s2.STEP2 + "/CHAIN_S2T"
FIXTURES_P2D = s2.STEP2 + "/FIXTURES_P2D"
s2.v1.DIRS = s2.v1.DIRS + [P2D, CHAIN_S2T, FIXTURES_P2D]
s2.v1.DIR_SUFFIXES = dict(s2.v1.DIR_SUFFIXES, **{P2D: {".py"}, CHAIN_S2T: {".py"}, FIXTURES_P2D: {".json", ".md"}})
s2.v1.SUITES = dict(s2.v1.SUITES, **{"p2dunit": (P2D, "test_p2d_units_v1.py", 3600),
                                     "p2dview": (P2D, "test_p2d_view_v1.py", 7200),
                                     "life2d": (P2D, "test_p2d_lifecycle_v1.py", 5400)})

if __name__ == "__main__":
    raise SystemExit(s2.main(*sys.argv[1:]))
