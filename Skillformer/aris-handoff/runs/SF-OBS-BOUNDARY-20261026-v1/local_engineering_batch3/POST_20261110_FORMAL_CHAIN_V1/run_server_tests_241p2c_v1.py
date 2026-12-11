# -*- coding: utf-8 -*-
"""Server test runner for package 2c on the 241 site (test only; 2026-11-14).

run_server_tests_241p2b_v1 (2b runner: reviewed transport, 241 probe check, the 2a and 2b upload sets and suites) with
the package-2c folders (POST_20261113_STEP2_V1/P2C and CHAIN_S2N, Python files only) and the 2c suites added. Tests are
not registered runs; they never use the live execution policy.
usage: python -I -B run_server_tests_241p2c_v1.py <label> <probe_label> <suite> [<suite> ...]
"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run_server_tests_241p2b_v1 as p2b  # noqa: E402

s2 = p2b.s2
P2C = s2.STEP2 + "/P2C"
CHAIN_S2N = s2.STEP2 + "/CHAIN_S2N"
s2.v1.DIRS = s2.v1.DIRS + [P2C, CHAIN_S2N]
s2.v1.DIR_SUFFIXES = dict(s2.v1.DIR_SUFFIXES, **{P2C: {".py"}, CHAIN_S2N: {".py"}})
s2.v1.SUITES = dict(s2.v1.SUITES, **{"p2cprep": (P2C, "test_p2c_prepare_v1.py", 3600),
                                     "p2ceval": (P2C, "test_p2c_eval_v1.py", 3600),
                                     "life2c": (P2C, "test_p2c_route_v1.py", 5400)})

if __name__ == "__main__":
    raise SystemExit(s2.main(*sys.argv[1:]))
