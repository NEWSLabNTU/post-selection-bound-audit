# -*- coding: utf-8 -*-
"""Server test runner for the rerun chain (test only; v3).

This is run_server_tests_v2.py (itself the reviewed v1 uploader, unchanged and imported) with the rerun folder
`RERUN_V1` added to the upload and its suites added. Connections, credential scan, manifest check, nice, timeout,
thread limits and the probe requirement are v1's own code.
usage: python -I -B run_server_tests_v3.py <label> <probe_label> <suite> [<suite> ...]
"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run_server_tests_v2 as v2  # noqa: E402  (applies its own extensions to v1 on import)

v1 = v2.v1
RERUN = v2.FOLDER + "/RERUN_V1"
SUITES = {"stage17r": (RERUN, "test_stage17r_v1.py", 600),
          "sup15": (RERUN, "test_supervisor15_remote16_v1.py", 600),
          "chain24": (RERUN, "test_chain24_logic_v1.py", 300),
          "classify": (RERUN, "test_classify_state_v1.py", 600)}
v1.DIRS = v1.DIRS + [RERUN]
v1.DIR_SUFFIXES = dict(v1.DIR_SUFFIXES, **{RERUN: {".py"}})
v1.SUITES = dict(v1.SUITES, **SUITES)

if __name__ == "__main__":
    raise SystemExit(v1.main(*sys.argv[1:]))
