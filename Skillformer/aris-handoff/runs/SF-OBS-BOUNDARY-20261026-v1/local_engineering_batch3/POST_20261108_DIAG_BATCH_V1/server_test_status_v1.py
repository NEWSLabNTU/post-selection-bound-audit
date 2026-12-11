# -*- coding: utf-8 -*-
"""Read-only status of one of our own server test directories (sanity runs), one SSH, no writes (test only; v1).

Prints the server time, each run's GPU observation times, a listing of its training and diagnostics files with times,
the last diagnostics rows and the last per-step rows. Reads only under our selftests directory. Records go to
SERVER_SANITY/<label>/status_<utc>.txt.
usage: python -I -B server_test_status_v1.py <sanity label>
"""
from __future__ import annotations

import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = next(path for path in HERE.parents if (path / "AGENTS.md").is_file())
sys.path.insert(0, str(ROOT / "aris-handoff/tools"))
import first_d0_server_request_runner_v3 as transport  # noqa: E402

BASE = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/selftests/diagb_sanity_"


def main(label):
    if not re.fullmatch(r"[a-z0-9]{1,24}", label):
        raise SystemExit("label differs")
    runs = BASE + label + "/task/runs"
    script = ("date -u +%FT%T; cd " + runs + " || exit 97; for d in *; do echo \"== $d\"; "
              "grep -ho \"checked_at_utc\\\":\\\"[^\\\"]*\" $d/gpu_checks_a*/*.json; "
              "ls -la --time-style=+%T $d $d/training $d/training/prefix $d/training/diagnostics 2>/dev/null; "
              "echo \"-- diagnostics tail\"; tail -n 3 $d/training/diagnostics/diagnostics.jsonl 2>/dev/null | cut -c1-600; "
              "echo \"-- steps tail\"; tail -n 2 $d/training/diagnostics/steps.jsonl 2>/dev/null | cut -c1-400; "
              "echo \"-- stderr tail\"; tail -c 800 $d/child_a1_stderr.bin; done")
    remote = "/bin/sh -c '%s'" % script.replace("'", "'\\''")
    done = subprocess.run(transport.ssh_argv(remote), capture_output=True, timeout=90)
    text = done.stdout.decode("utf-8", "replace")
    out = HERE / "SERVER_SANITY" / label / ("status_%s.txt" % datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ"))
    out.write_text(text + "\n--- stderr ---\n" + done.stderr.decode("utf-8", "replace"), encoding="utf-8")
    print(done.returncode)
    print(text[-8000:])
    return 0 if done.returncode == 0 else 2


if __name__ == "__main__":
    raise SystemExit(main(*sys.argv[1:]))
