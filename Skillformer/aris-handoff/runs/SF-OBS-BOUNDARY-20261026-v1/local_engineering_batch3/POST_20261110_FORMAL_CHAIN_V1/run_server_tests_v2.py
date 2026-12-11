# -*- coding: utf-8 -*-
"""Server test runner for the step-2 formal chain (test only; v2).

This is the reviewed uploader `POST_20261108_DIAG_BATCH_V1/run_server_tests_v1.py` (Codex round 8 PASS), unchanged
and imported, with three of its module settings extended before `main` runs:
- this folder's Python files are added to the upload;
- this folder's suites are added;
- records are written to this folder's SERVER_TESTS/<label>, not v1's.
The connections, the credential scan, the manifest check, nice, timeout, thread limits and the probe requirement are
v1's own code.
usage: python -I -B run_server_tests_v2.py <label> <probe_label> <suite> [<suite> ...]
"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "POST_20261108_DIAG_BATCH_V1"))
import run_server_tests_v1 as v1  # noqa: E402

FOLDER = v1.BATCH + "POST_20261110_FORMAL_CHAIN_V1"
SUITES = {"trainer7": (FOLDER, "test_trainer7_v1.py", 2400),
          "trainer7b": (FOLDER, "test_trainer7_bitwise_v1.py", 4200),
          "trainer7f": (FOLDER, "test_trainer7_fail_v1.py", 4200),
          "artifacts7": (FOLDER, "test_artifacts7_v1.py", 6000),
          "rules": (FOLDER, "test_rules_v1.py", 300),
          "select": (FOLDER, "test_select_v1.py", 120),
          "engentry": (FOLDER, "test_eng_entry_v1.py", 900),
          "stage18": (FOLDER, "test_stage18_scheduler_v1.py", 900),
          "stage18c": (FOLDER, "test_stage18_classify_v1.py", 1800)}

v1.HERE = HERE
v1.DIRS = v1.DIRS + [FOLDER]
v1.DIR_SUFFIXES = dict(v1.DIR_SUFFIXES, **{FOLDER: {".py"}})
v1.SUITES = dict(v1.SUITES, **SUITES)

if __name__ == "__main__":
    raise SystemExit(v1.main(*sys.argv[1:]))
