# -*- coding: utf-8 -*-
"""Server test runner for u_extension_view_v2 on the 241 site (test only; 2026-11-15).

run_server_tests_241p2d_v1 (the package-2d runner: P2D, CHAIN_S2T and FIXTURES_P2D uploaded) with the suite p2dview2
(P2D/test_p2d_view_v2.py) added. Tests are not registered runs; they never use the live execution policy or ledger.
usage: python -I -B run_server_tests_241p2d2_v1.py <label> <probe_label> <suite> [<suite> ...]
"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run_server_tests_241p2d_v1 as p2d  # noqa: E402

s2 = p2d.s2
s2.v1.SUITES = dict(s2.v1.SUITES, **{"p2dview2": (p2d.P2D, "test_p2d_view_v2.py", 5400)})

if __name__ == "__main__":
    raise SystemExit(s2.main(*sys.argv[1:]))
