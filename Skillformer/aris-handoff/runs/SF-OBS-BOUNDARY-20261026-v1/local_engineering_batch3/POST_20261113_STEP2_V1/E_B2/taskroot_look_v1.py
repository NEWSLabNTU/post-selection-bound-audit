# -*- coding: utf-8 -*-
"""One-off read-only look at our own b2 task root (user decision 2026-11-17: "Yes, option A";
E_B2/INCIDENT_E_B2_R1_UNRESOLVED_V1.md section 3).

Same transport and recording as readonly_server_probe_v2 (fixed host and SSH options, one connection, no retry,
timeout). Fixed command, read-only: `ls` of the task root and its batch folder, the first 64 KiB of
watchdog.stdout and watchdog.stderr (absence reported), and whether watchdog.json exists with its size. No write,
no signal, nothing outside a4_s2e_b99548f5_b2.
usage: python -I -B taskroot_look_v1.py <label>
"""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
SITE = HERE.parents[1] / "POST_20261110_FORMAL_CHAIN_V1" / "RERUN_V1_241"
sys.path.insert(0, str(SITE))
import first_d0_server_request_runner_v3 as transport  # noqa: E402  (241 site: fixed host, options, executables)

R = "/home/thsxw/skillformer_obs_boundary_v1/a4_s2e_b99548f5_b2"
COMMANDS = ('R=' + R + '; '
            'ls -la --time-style=full-iso "$R"; echo ===BATCH; ls -la --time-style=full-iso "$R/batch"; '
            'echo ===WDJSON; if [ -e "$R/watchdog.json" ]; then ls -la --time-style=full-iso "$R/watchdog.json"; '
            'else echo ABSENT; fi; '
            'echo ===WDOUT; if [ -f "$R/watchdog.stdout" ]; then head -c 65536 "$R/watchdog.stdout"; else echo ABSENT; fi; '
            'echo; echo ===WDERR; if [ -f "$R/watchdog.stderr" ]; then head -c 65536 "$R/watchdog.stderr"; '
            'else echo ABSENT; fi; echo; echo ===END')
REMOTE = "/usr/bin/timeout -k 5 60 /bin/sh -ec '" + COMMANDS + "'"
SSH_TIMEOUT = 90


def as_bytes(value):
    if value is None:
        return b""
    return value if isinstance(value, bytes) else value.encode("utf-8", "replace")


def main(label):
    out = HERE / ("TASKROOT_LOOK_" + label)
    out.mkdir(parents=True, exist_ok=False)
    argv = [str(item) for item in transport.ssh_argv(REMOTE)]
    started = datetime.now(timezone.utc).isoformat()
    outcome, code, stdout, stderr, error = "COMPLETED", None, b"", b"", None
    try:
        done = subprocess.run(argv, stdin=subprocess.DEVNULL, capture_output=True, timeout=SSH_TIMEOUT, shell=False)
        code, stdout, stderr = done.returncode, as_bytes(done.stdout), as_bytes(done.stderr)
        if code != 0:
            outcome = "NONZERO_EXIT"
    except subprocess.TimeoutExpired as exc:
        outcome, stdout, stderr, error = "TIMEOUT", as_bytes(exc.stdout), as_bytes(exc.stderr), str(exc)[:500]
    except OSError as exc:
        outcome, error = "STARTUP_ERROR", (str(exc) or type(exc).__name__)[:500]
    finished = datetime.now(timezone.utc).isoformat()
    (out / "stdout.txt").write_bytes(stdout)
    (out / "stderr.txt").write_bytes(stderr)
    record = {"label": label, "purpose": "one-off read-only look at our b2 task root (user: Yes, option A)",
              "tool_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), "argv": argv,
              "read_only": True, "connections": 1, "retry": False, "outcome": outcome, "exit_code": code,
              "error": error, "started_at_utc": started, "finished_at_utc": finished,
              "stdout_sha256": hashlib.sha256(stdout).hexdigest(), "stderr_sha256": hashlib.sha256(stderr).hexdigest()}
    (out / "LOOK.json").write_bytes((json.dumps(record, indent=1) + "\n").encode("utf-8"))
    print(json.dumps({k: record[k] for k in ("outcome", "exit_code", "error")}))
    print(stdout.decode("utf-8", "replace"))
    print(stderr.decode("utf-8", "replace"))
    return 0 if outcome == "COMPLETED" else 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1]))
