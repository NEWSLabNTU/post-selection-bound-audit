# -*- coding: utf-8 -*-
"""Server test runner layer for the package-2e supplementary suite p2esupp (test only; 2026-11-16).
run_server_tests_241p2e_v1 (frozen) plus the suite P2E/test_p2e_supp_v1.py.
usage: python -I -B run_server_tests_241p2e2_v1.py <label> <probe_label> <suite> [<suite> ...]
"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run_server_tests_241p2e_v1 as p2e  # noqa: E402

s2 = p2e.s2
s2.v1.SUITES = dict(s2.v1.SUITES, **{"p2esupp": (p2e.P2E, "test_p2e_supp_v1.py", 3600)})

if __name__ == "__main__":
    raise SystemExit(s2.main(*sys.argv[1:]))
