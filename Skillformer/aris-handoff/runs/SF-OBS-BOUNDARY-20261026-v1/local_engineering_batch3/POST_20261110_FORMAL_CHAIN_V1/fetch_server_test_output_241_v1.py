# -*- coding: utf-8 -*-
"""Fetch one output file of a finished 241 server test (test only; read-only; 2026-11-14).

fetch_server_test_output_v1.py unchanged and imported, with exactly the 241 overrides of run_server_tests_241s2_v1:
the RERUN_V1_241 transport (host 10.4.42.241, same fixed options) and the 241 selftests base. One SSH call running
`/usr/bin/timeout -k 5 60 /bin/cat <selftests>/tests_<label>/tmp/<name>`; no writes, no signals, no retry.
usage: python -I -B fetch_server_test_output_241_v1.py <label> <name>
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import fetch_server_test_output_v1 as fetch  # noqa: E402

_spec = importlib.util.spec_from_file_location("_site241_fetch_transport",
                                               HERE / "RERUN_V1_241" / "first_d0_server_request_runner_v3.py")
transport = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(transport)
assert transport.HOST == "thsxw@10.4.42.241"
fetch.transport = transport
fetch.REMOTE_BASE = "/home/thsxw/skillformer_obs_boundary_v1/selftests"

if __name__ == "__main__":
    raise SystemExit(fetch.main(*sys.argv[1:]))
