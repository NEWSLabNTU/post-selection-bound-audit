# -*- coding: utf-8 -*-
"""Server test runner layer for package 2i (test only; 2026-11-17; PACKAGE2I_RECEIPT_BUDGET_DESIGN_V2.md section 3).
run_server_tests_241p2g_v1 (2a-2g upload sets and suites) plus POST_20261113_STEP2_V1/CHAIN_S2EI, P2I and
P2I_BUILD_PARTS (Python), and the suites p2ireceipt (receipt budget, v17 vs v17i), p2irem (the 2f remote suite through
chain s2ei with the watchdog receipt assertion) and p2igate (the 2f gate suite through chain s2ei: T4c with
finish_proven_withdraw_v1i). Tests are not registered runs; they never use the live execution policy or ledger.
usage: python -I -B run_server_tests_241p2i_v1.py <label> <probe_label> <suite> [<suite> ...]
"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run_server_tests_241p2g_v1 as p2g  # noqa: E402

s2 = p2g.s2
CHAIN_S2EI = s2.STEP2 + "/CHAIN_S2EI"
P2I = s2.STEP2 + "/P2I"
P2I_BUILD = s2.STEP2 + "/P2I_BUILD_PARTS"
s2.v1.DIRS = s2.v1.DIRS + [CHAIN_S2EI, P2I, P2I_BUILD]
s2.v1.DIR_SUFFIXES = dict(s2.v1.DIR_SUFFIXES, **{CHAIN_S2EI: {".py"}, P2I: {".py"}, P2I_BUILD: {".py"}})
s2.v1.SUITES = dict(s2.v1.SUITES, **{"p2ireceipt": (P2I, "test_p2i_receipt_v1.py", 1800),
                                     "p2irem": (P2I, "test_p2i_remote_v1.py", 5400),
                                     "p2igate": (P2I, "test_p2i_gate_v1.py", 5400)})

if __name__ == "__main__":
    raise SystemExit(s2.main(*sys.argv[1:]))
