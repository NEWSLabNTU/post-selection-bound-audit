# -*- coding: utf-8 -*-
"""Server test runner for the rerun chain (test only; v4).

v3 (itself the reviewed v1 uploader through v2, unchanged and imported) plus, for code review round 1:
- suite `chain24r1` (test_chain24_round1_v1.py);
- suite `drreplay` (server_replay_rerun_v1.py): replays the exact SSH payloads the real local runner produced for
  the integrated walk, from RERUN_V1/SERVER_FIXTURES/*.json (uploaded with the code; credential scan applies);
  its outputs stay in the test's own tmp/ folder and are fetched with fetch_server_test_output_v1.py.
Connections, credential scan, manifest check, nice, timeout, thread limits and the probe requirement are v1's own.
usage: python -I -B run_server_tests_v4.py <label> <probe_label> <suite> [<suite> ...]
"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run_server_tests_v3 as v3  # noqa: E402  (applies v2's and its own extensions on import)

v1 = v3.v1
FIXTURES = v3.RERUN + "/SERVER_FIXTURES"
(HERE / "RERUN_V1" / "SERVER_FIXTURES").mkdir(exist_ok=True)
SUITES = {"chain24r1": (v3.RERUN, "test_chain24_round1_v1.py", 300),
          "drreplay": (v3.RERUN, "server_replay_rerun_v1.py", 1500),
          "cpass": (v3.RERUN, "test_complete_pass_v1.py", 600),
          "wdretry": (v3.RERUN, "test_watchdog_retry_v1.py", 600),  # round 3
          "probedesc": (v3.RERUN, "test_probe_descendants_v1.py", 300),  # round 3
          "rbcensus": (v3.RERUN, "test_readback_census_v1.py", 900),  # round 3
          "siteiso": (v3.RERUN, "test_site_isolation_v1.py", 600)}  # round 3 review items 1 and 5
v1.DIRS = v1.DIRS + [FIXTURES]
v1.DIR_SUFFIXES = dict(v1.DIR_SUFFIXES, **{FIXTURES: {".json"}})
v1.SUITES = dict(v1.SUITES, **SUITES)

if __name__ == "__main__":
    raise SystemExit(v1.main(*sys.argv[1:]))
