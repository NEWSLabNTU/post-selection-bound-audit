# -*- coding: utf-8 -*-
"""Server test runner layer for package 2g (test only; 2026-11-17; PACKAGE2G_PROBE_SSHD_DESIGN_V1.md section 4).
run_server_tests_241p2f_v1 (2a-2f upload sets and suites) plus POST_20261113_STEP2_V1/P2G and P2G_BUILD_PARTS (Python)
and FIXTURES_P2G/<label> (byte copies of real probe records: PROBE.json and stdout.txt), and the suite p2gprobe.
usage: python -I -B run_server_tests_241p2g_v1.py <label> <probe_label> <suite> [<suite> ...]
"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run_server_tests_241p2f_v1 as p2f  # noqa: E402

s2 = p2f.s2
P2G = s2.STEP2 + "/P2G"
P2G_BUILD = s2.STEP2 + "/P2G_BUILD_PARTS"
FIX = s2.STEP2 + "/FIXTURES_P2G"
LABELS = ("e2r1_p", "e2r1_p2", "e2ub_p", "e2la_p", "e2m_170622", "e2m_170722", "e2m_171322")
FIX_DIRS = [FIX + "/" + label for label in LABELS]
s2.v1.DIRS = s2.v1.DIRS + [P2G, P2G_BUILD] + FIX_DIRS
s2.v1.DIR_SUFFIXES = dict(s2.v1.DIR_SUFFIXES, **{P2G: {".py"}, P2G_BUILD: {".py"}},
                          **{d: {".json", ".txt"} for d in FIX_DIRS})
s2.v1.SUITES = dict(s2.v1.SUITES, **{"p2gprobe": (P2G, "test_p2g_probe_v1.py", 1800)})

if __name__ == "__main__":
    raise SystemExit(s2.main(*sys.argv[1:]))
