# -*- coding: utf-8 -*-
"""Server test runner layer for package 2i, addendum (test only; 2026-11-17; CODEX_REVIEW_ATTEMPT58 non-blocking item 4).
run_server_tests_241p2i_v1 (unchanged) plus the suite p2iprobe: executor v16i probe parsing equals the frozen v16g's
on the package-2g real probe fixtures and adversarial edits (FIXTURES_P2G is uploaded by the p2g layer).
usage: python -I -B run_server_tests_241p2i2_v1.py <label> <probe_label> <suite> [<suite> ...]
"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run_server_tests_241p2i_v1 as p2i  # noqa: E402

s2 = p2i.s2
s2.v1.SUITES = dict(s2.v1.SUITES, **{"p2iprobe": (p2i.P2I, "test_p2i_probe_v1.py", 1800)})

if __name__ == "__main__":
    raise SystemExit(s2.main(*sys.argv[1:]))
