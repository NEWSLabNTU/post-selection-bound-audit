# -*- coding: utf-8 -*-
"""Server test runner for package 1 round 2 on the 241 site (test only; 2026-11-14).

run_server_tests_v4 (v1's reviewed uploader through v2-v4, which already uploads this folder's Python files) with
exactly these overrides, as run_server_tests_241_v1.py:
- transport: RERUN_V1_241/first_d0_server_request_runner_v3.py (host 10.4.42.241, same fixed options), loaded by
  path; the 241 env's Python and the 241 selftests base;
- SERVER_FIXTURES_S2 (a byte-identical copy of the reviewed amendment v6.1 excerpt, 96ddd879..., for the calibration
  gate test) added to the upload;
- the suites are the package-1 round-2 suites only (CPU; the trainer suites run trainer v8 on CPU);
- the pre-check probe must be a 241 probe (its recorded argv names host 241) with a CLEAR inspection (v1's check).
Tests are not registered runs; they never use the live execution policy and never enter U, selection or B.
usage: python -I -B run_server_tests_241s2_v1.py <label> <probe_label> <suite> [<suite> ...]
"""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run_server_tests_v4 as v4  # noqa: E402

v1 = v4.v1
PROFILE = HERE / "RERUN_V1_241"
_spec = importlib.util.spec_from_file_location("_site241_s2_transport", PROFILE / "first_d0_server_request_runner_v3.py")
transport = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(transport)
assert transport.HOST == "thsxw@10.4.42.241"
v1.transport = transport
v1.REMOTE_BASE = "/home/thsxw/skillformer_obs_boundary_v1/selftests"
v1.REMOTE_PY = "/home/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/bin/python"
FOLDER = v4.v3.v2.FOLDER
FIXTURES_S2 = FOLDER + "/SERVER_FIXTURES_S2"
STEP2 = v1.BATCH + "POST_20261113_STEP2_V1"  # compute_u_v3/v4 and their test (Python files only)
v1.DIRS = v1.DIRS + [FIXTURES_S2, STEP2]
v1.DIR_SUFFIXES = dict(v1.DIR_SUFFIXES, **{FIXTURES_S2: {".md"}, STEP2: {".py"}})
v1.SUITES = {"eroster": (FOLDER, "test_e_roster_v1.py", 300),
             "eattempt": (FOLDER, "test_e_attempt_schema_v1.py", 300),
             "rules2": (FOLDER, "test_rules_v2.py", 900),
             "tierb": (FOLDER, "test_tier_b_rulings_v1.py", 300),
             "locku2": (FOLDER, "test_lock_u_v2.py", 600),
             "artifacts8": (FOLDER, "test_artifacts8_v1.py", 1800),
             "entry2run17": (FOLDER, "test_entry2_run17_v1.py", 900),
             "stage19": (FOLDER, "test_stage19_scheduler_v1.py", 1200),
             "stage19b": (FOLDER, "test_stage19_batch_v1.py", 600),
             "stage19c": (FOLDER, "test_stage19_classify_v1.py", 600),
             "edet2": (FOLDER, "test_edet_report_v2.py", 900),
             "run17fin": (FOLDER, "test_run17_finalization_v1.py", 7200),
             "computeu4": (STEP2, "test_compute_u_v4_v1.py", 2400),
             # no `trainer8` suite: test_trainer8_v1's own main collects every class, i.e. trainer8b + trainer8f again
             # (t241s2c: it timed out inside the bitwise class that trainer8b runs with its own 4,200 s budget)
             # trainer8b (bitwise + evaluation + import guard) ran out 4,200 s on 241 after three bitwise tests
             "trainer8bw": (FOLDER, "test_trainer8_bitwise_only_v1.py", 9000),
             "trainer8eg": (FOLDER, "test_trainer8_eval_guard_v1.py", 4200),
             # trainer8f ran out 4,200 s on 241 inside test_other_kinds: split into trainer8fr and trainer8ok
             "trainer8fr": (FOLDER, "test_trainer8_fail_rest_v1.py", 9000),
             "trainer8ok": (FOLDER, "test_trainer8_other_kinds_v1.py", 18000)}


def main(label, probe_label, *suites):
    probe = HERE.parent / "POST_20261108_STABILIZED_DEPLOY_V1" / "SERVER_PROBES" / probe_label
    record = json.loads((probe / "PROBE.json").read_bytes())
    if "thsxw@10.4.42.241" not in record.get("argv", []):
        raise SystemExit("the pre-check probe is not a 241 probe")
    return v1.main(label, probe_label, *suites)


if __name__ == "__main__":
    raise SystemExit(main(*sys.argv[1:]))
