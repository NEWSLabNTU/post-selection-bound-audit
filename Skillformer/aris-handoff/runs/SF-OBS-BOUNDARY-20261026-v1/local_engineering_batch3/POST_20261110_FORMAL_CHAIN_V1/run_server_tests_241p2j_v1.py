# -*- coding: utf-8 -*-
"""Server test runner layer for package 2j (test only; 2026-11-19; PACKAGE2J_V64_CAP_DESIGN_V3.md section 4).
run_server_tests_241p2i2_v1 (2a-2i upload sets and suites, unchanged) plus POST_20261113_STEP2_V1/CHAIN_S2EJ, P2J and
P2J_BUILD_PARTS (Python) and FIXTURES_P2J (.md: the byte copy of the confirmed amendment v6.4 V2 text), and the suites
p2jcap (cap and schema at the helpers, prepare.build and common.task_config), p2jdeadline (stage v20 run_one with a
fixed clock: entry boundaries, hard and soft deadlines, admission guard), p2jrem, p2jgate and p2jreceipt (the 2i
suites through chain s2ej) and p2jprobe (executor v16j equals v16i). Tests are not registered runs; they never use the
live execution policy or ledger.
usage: python -I -B run_server_tests_241p2j_v1.py <label> <probe_label> <suite> [<suite> ...]
"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run_server_tests_241p2i2_v1 as p2i2  # noqa: E402

s2 = p2i2.s2
CHAIN_S2EJ = s2.STEP2 + "/CHAIN_S2EJ"
P2J = s2.STEP2 + "/P2J"
P2J_BUILD = s2.STEP2 + "/P2J_BUILD_PARTS"
FIXTURES_P2J = s2.STEP2 + "/FIXTURES_P2J"
s2.v1.DIRS = s2.v1.DIRS + [CHAIN_S2EJ, P2J, P2J_BUILD, FIXTURES_P2J]
s2.v1.DIR_SUFFIXES = dict(s2.v1.DIR_SUFFIXES, **{CHAIN_S2EJ: {".py"}, P2J: {".py"}, P2J_BUILD: {".py"},
                                                 FIXTURES_P2J: {".md"}})
s2.v1.SUITES = dict(s2.v1.SUITES, **{"p2jcap": (P2J, "test_p2j_cap_v1.py", 3600),
                                     "p2jdeadline": (P2J, "test_p2j_deadline_v1.py", 1800),
                                     "p2jrem": (P2J, "test_p2j_remote_v1.py", 5400),
                                     "p2jgate": (P2J, "test_p2j_gate_v1.py", 5400),
                                     "p2jreceipt": (P2J, "test_p2j_receipt_v1.py", 1800),
                                     "p2jprobe": (P2J, "test_p2j_probe_v1.py", 1800)})

if __name__ == "__main__":
    raise SystemExit(s2.main(*sys.argv[1:]))
