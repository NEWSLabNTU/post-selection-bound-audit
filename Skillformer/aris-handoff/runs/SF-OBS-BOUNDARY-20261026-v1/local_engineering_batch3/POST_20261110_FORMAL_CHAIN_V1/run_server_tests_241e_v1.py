# -*- coding: utf-8 -*-
"""Server test runner for the 241 site profile, STAGING copy RERUN_V1_241E_STAGE (evo role copies, derive_site241_v2;
test only; derived from run_server_tests_241_v1.py: the profile folder is the staging folder; suite evo241 added).

Original docstring:

run_server_tests_v4 (v1's reviewed uploader through v2-v4) with exactly these overrides:
- transport: RERUN_V1_241/first_d0_server_request_runner_v3.py (host 10.4.42.241, same fixed options), loaded by
  path and checked against the 241 profile's TRANSPORT_SHA;
- remote test base /home/thsxw/skillformer_obs_boundary_v1/selftests and the 241 env's python;
- RERUN_V1_241 (and its SERVER_FIXTURES) added to the upload; suites site241, stage17r_241, classify_241, sup15_241,
  drreplay_241 run there;
- the pre-check probe must be a 241 probe (its recorded argv names host 241).
usage: python -I -B run_server_tests_241_v1.py <label> <probe_label> <suite> [<suite> ...]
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
PROFILE = HERE / "RERUN_V1_241E_STAGE"
_spec = importlib.util.spec_from_file_location("_site241_common_probe", PROFILE / "first_d0_server_request_runner_v3.py")
transport = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(transport)
assert transport.HOST == "thsxw@10.4.42.241"
v1.transport = transport
v1.REMOTE_BASE = "/home/thsxw/skillformer_obs_boundary_v1/selftests"
v1.REMOTE_PY = "/home/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/bin/python"
R241 = v4.v3.v2.FOLDER + "/RERUN_V1_241E_STAGE"
FIX241 = R241 + "/SERVER_FIXTURES"
(PROFILE / "SERVER_FIXTURES").mkdir(exist_ok=True)
v1.DIRS = v1.DIRS + [R241, FIX241]
v1.DIR_SUFFIXES = dict(v1.DIR_SUFFIXES, **{R241: {".py", ".txt"}, FIX241: {".json"}})
v1.SUITES = {"evo241": (R241, "test_evo241_v1.py", 900), "site241": (R241, "test_site241_v1.py", 300), "stage17r_241": (R241, "test_stage17r_v1.py", 600),
             "classify_241": (R241, "test_classify_state_v1.py", 600),
             "sup15_241": (R241, "test_supervisor15_remote16_v1.py", 600),
             "sup15diag_241": (R241, "sup15_diag241_v1.py", 600),
             "wdretry_241": (R241, "test_watchdog_retry_v1.py", 600),
             "probedesc_241": (R241, "test_probe_descendants_v1.py", 300),
             "rbcensus_241": (R241, "test_readback_census_v1.py", 900),
             "siteiso_241": (R241, "test_site_isolation_v1.py", 600),
             "drreplay_241": (R241, "server_replay_rerun_v1.py", 1500)}


def main(label, probe_label, *suites):
    probe = HERE.parent / "POST_20261108_STABILIZED_DEPLOY_V1" / "SERVER_PROBES" / probe_label
    record = json.loads((probe / "PROBE.json").read_bytes())
    if "thsxw@10.4.42.241" not in record.get("argv", []):
        raise SystemExit("the pre-check probe is not a 241 probe")
    return v1.main(label, probe_label, *suites)


if __name__ == "__main__":
    raise SystemExit(main(*sys.argv[1:]))
