# -*- coding: utf-8 -*-
"""Fetch one output file of a finished server test (test only; read-only).

One SSH call with the reviewed transport (fixed host and options of first_d0_server_request_runner_v3) running
exactly `/usr/bin/timeout -k 5 60 /bin/cat <selftests>/tests_<label>/tmp/<name>`: no writes, no signals, no other
paths. The name is a plain file name; at most 16 MiB is kept; 120 s local timeout; no retry.
Saved to SERVER_TESTS/<label>/FETCHED/<name> with FETCH_<name>.json (argv, exit code, sizes, SHA-256).
usage: python -I -B fetch_server_test_output_v1.py <label> <name>
"""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = next(path for path in HERE.parents if (path / "AGENTS.md").is_file())
sys.path.insert(0, str(ROOT / "aris-handoff/tools"))
import first_d0_server_request_runner_v3 as transport  # noqa: E402

REMOTE_BASE = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/selftests"
CAP = 16 << 20


def main(label, name):
    if not (re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}", label) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,95}", name)):
        raise SystemExit(__doc__)
    folder = HERE / "SERVER_TESTS" / label
    if not (folder / "METHOD_RECORD.json").is_file():
        raise SystemExit("no local record of server test " + label)
    out = folder / "FETCHED"
    out.mkdir(exist_ok=True)
    command = "/usr/bin/timeout -k 5 60 /bin/cat %s/tests_%s/tmp/%s" % (REMOTE_BASE, label, name)
    argv = [str(item) for item in transport.ssh_argv(command)]
    started = datetime.now(timezone.utc).isoformat()
    try:
        done = subprocess.run(argv, stdin=subprocess.DEVNULL, capture_output=True, timeout=120, shell=False)
        code, stdout, stderr, error = done.returncode, done.stdout, done.stderr, None
    except subprocess.TimeoutExpired as exc:
        code, stdout, stderr, error = None, exc.stdout or b"", exc.stderr or b"", "timeout"
    truncated = len(stdout) > CAP
    stdout = stdout[:CAP]
    (out / name).write_bytes(stdout)
    record = {"label": label, "name": name, "remote_command": command, "argv": argv, "read_only": True,
              "connections": 1, "retry": False, "exit_code": code, "error": error, "truncated": truncated,
              "bytes": len(stdout), "sha256": hashlib.sha256(stdout).hexdigest(),
              "stderr": stderr.decode("utf-8", "replace")[:2000], "started_at_utc": started,
              "finished_at_utc": datetime.now(timezone.utc).isoformat()}
    (out / ("FETCH_%s.json" % name)).write_text(json.dumps(record, indent=1), encoding="utf-8")
    print(json.dumps({k: record[k] for k in ("exit_code", "bytes", "sha256", "truncated", "error")}))
    return 0 if code == 0 and not truncated else 2


if __name__ == "__main__":
    raise SystemExit(main(*sys.argv[1:]))
