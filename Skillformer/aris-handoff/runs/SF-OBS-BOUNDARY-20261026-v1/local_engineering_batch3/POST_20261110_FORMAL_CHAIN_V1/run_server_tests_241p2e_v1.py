# -*- coding: utf-8 -*-
"""Server test runner for package 2e on the 241 site (test only; 2026-11-16).

run_server_tests_241p2d2_v1 (2a-2d and view-v2 upload sets and suites) with the package-2e folders added:
POST_20261113_STEP2_V1/P2E and CHAIN_S2EC (Python files only) and FIXTURES_P2E (.json and .md: the joint identity
decision and the confirmed amendment v6.3 V2 text), and the 2e suites. Tests are not registered runs; they never use the
live execution policy or the live ledger.
usage: python -I -B run_server_tests_241p2e_v1.py <label> <probe_label> <suite> [<suite> ...]
"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run_server_tests_241p2d2_v1 as p2d2  # noqa: E402

s2 = p2d2.s2
P2E = s2.STEP2 + "/P2E"
CHAIN_S2EC = s2.STEP2 + "/CHAIN_S2EC"
FIXTURES_P2E = s2.STEP2 + "/FIXTURES_P2E"
s2.v1.DIRS = s2.v1.DIRS + [P2E, CHAIN_S2EC, FIXTURES_P2E]
s2.v1.DIR_SUFFIXES = dict(s2.v1.DIR_SUFFIXES, **{P2E: {".py"}, CHAIN_S2EC: {".py"}, FIXTURES_P2E: {".json", ".md"}})
s2.v1.SUITES = dict(s2.v1.SUITES, **{"p2ecap": (P2E, "test_p2e_cap_v1.py", 3600),
                                     "life2e": (P2E, "test_p2e_life_v1.py", 5400),
                                     "p2eiso": (P2E, "test_p2e_isolation_v1.py", 1800)})

if __name__ == "__main__":
    raise SystemExit(s2.main(*sys.argv[1:]))
