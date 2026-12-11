# -*- coding: utf-8 -*-
"""Server test runner for package 2f on the 241 site (test only; 2026-11-16; PACKAGE2F_LAUNCH_FIX_DESIGN_V3.md
section 4).

run_server_tests_241p2e2_v1 (2a-2e upload sets and suites, p2esupp included) with the package-2f folders added:
POST_20261113_STEP2_V1/P2F and CHAIN_S2EF (Python files only) and FIXTURES_P2F (.json and .md: byte copies of the real
E plan b99548f5, its make manifest, the confirmed U output and confirmation, and the amendment v6 excerpt), and the
2f suites p2fled (T3), p2fgate (T4, T4b, T4c), p2frem (T1, T1b, T2: real remote v18f and the real supervisor v17 on
this host, test task roots a4_s2e_b99548f5_b9NN under WORK, removed after) and p2fiso (T6). Tests are not registered
runs; they never use the live execution policy or the live ledger.
usage: python -I -B run_server_tests_241p2f_v1.py <label> <probe_label> <suite> [<suite> ...]
"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run_server_tests_241p2e2_v1 as p2e2  # noqa: E402

s2 = p2e2.s2
P2F = s2.STEP2 + "/P2F"
CHAIN_S2EF = s2.STEP2 + "/CHAIN_S2EF"
FIXTURES_P2F = s2.STEP2 + "/FIXTURES_P2F"
FIXTURES_P2F_PLAN = FIXTURES_P2F + "/plan_out"
s2.v1.DIRS = s2.v1.DIRS + [P2F, CHAIN_S2EF, FIXTURES_P2F, FIXTURES_P2F_PLAN]
s2.v1.DIR_SUFFIXES = dict(s2.v1.DIR_SUFFIXES, **{P2F: {".py"}, CHAIN_S2EF: {".py"}, FIXTURES_P2F: {".json", ".md"},
                                                 FIXTURES_P2F_PLAN: {".json"}})
s2.v1.SUITES = dict(s2.v1.SUITES, **{"p2fled": (P2F, "test_p2f_ledger_v1.py", 3600),
                                     "p2fgate": (P2F, "test_p2f_gate_v1.py", 5400),
                                     "p2frem": (P2F, "test_p2f_remote_v1.py", 5400),
                                     "p2fiso": (P2F, "test_p2f_isolation_v1.py", 1800)})

if __name__ == "__main__":
    raise SystemExit(s2.main(*sys.argv[1:]))
