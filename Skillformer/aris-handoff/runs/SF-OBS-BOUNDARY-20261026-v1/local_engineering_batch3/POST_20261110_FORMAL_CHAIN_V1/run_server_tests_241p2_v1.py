# -*- coding: utf-8 -*-
"""Server test runner for package 2a on the 241 site (test only; 2026-11-14).

run_server_tests_241s2_v1 (reviewed transport, upload set incl. POST_20261113_STEP2_V1 Python files, 241 probe check)
with the package-2a suites added. Tests are not registered runs; they never use the live execution policy.
usage: python -I -B run_server_tests_241p2_v1.py <label> <probe_label> <suite> [<suite> ...]
"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run_server_tests_241s2_v1 as s2  # noqa: E402

FIXTURES_P2 = s2.STEP2 + "/FIXTURES_P2"  # template binding of a reviewed 241 rerun (JSON) for the prepare test
R241 = s2.FOLDER + "/RERUN_V1_241"  # the reviewed 241 site modules (wire, transport, probe) the chain imports
CHAIN_S2 = s2.STEP2 + "/CHAIN_S2"  # the package-2a chain (Python files only)
s2.v1.DIRS = s2.v1.DIRS + [FIXTURES_P2, R241, CHAIN_S2]
s2.v1.DIR_SUFFIXES = dict(s2.v1.DIR_SUFFIXES, **{FIXTURES_P2: {".json", ".py"}, R241: {".py"}, CHAIN_S2: {".py"}})  # .py: only the 241 wire copy (not on sys.path)
s2.v1.SUITES = dict(s2.v1.SUITES, **{"ledger1": (s2.STEP2, "test_attempt_ledger_v1.py", 900),
                                     "prep1": (s2.STEP2, "test_prepare_step2_v1.py", 1800),
                                     "ubuild1": (s2.STEP2, "test_build_u_inputs_v1.py", 3600),
                                     "chain1": (s2.STEP2, "test_chain_s2_e2e_v1.py", 3600),
                                     "life1": (s2.STEP2, "test_lifecycle_s2_v1.py", 5400)})

if __name__ == "__main__":
    raise SystemExit(s2.main(*sys.argv[1:]))
