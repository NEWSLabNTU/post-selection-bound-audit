"""One read-only SSH probe before a server action: ps of the shared account and GPU usage.

Fixed command, no writes on the server, one connection, no retry. Records argv, outputs and times in a
new directory. Used as the R1 check under the user's 2026-11-08 delegation.
usage: python -I -B readonly_server_probe_v1.py <label>
"""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parents[3] / "tools"
sys.path.insert(0, str(TOOLS))
import first_d0_server_request_runner_v3 as transport  # noqa: E402  (fixed host, options, executables)

REMOTE = ("/usr/bin/timeout -k 5 60 /bin/sh -c '"
          "ps -u thsxw -o pid,ppid,sid,stat,etime,comm,args; "
          "echo ===GPU; nvidia-smi --query-gpu=memory.used,memory.total,utilization.gpu --format=csv,noheader,nounits; "
          "echo ===APPS; nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader,nounits'")


def main(label):
    out = HERE / "SERVER_PROBES" / label
    out.mkdir(parents=True, exist_ok=False)
    argv = [str(item) for item in transport.ssh_argv(REMOTE)]
    started = datetime.now(timezone.utc).isoformat()
    done = subprocess.run(argv, stdin=subprocess.DEVNULL, capture_output=True, timeout=90, shell=False)
    finished = datetime.now(timezone.utc).isoformat()
    (out / "stdout.txt").write_bytes(done.stdout)
    (out / "stderr.txt").write_bytes(done.stderr)
    record = {"label": label, "argv": argv, "read_only": True, "connections": 1, "retry": False,
              "started_at_utc": started, "finished_at_utc": finished, "exit_code": done.returncode,
              "stdout_sha256": hashlib.sha256(done.stdout).hexdigest(),
              "stderr_sha256": hashlib.sha256(done.stderr).hexdigest()}
    (out / "PROBE.json").write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(record, indent=1))
    print(done.stdout.decode("utf-8", "replace"))
    print(done.stderr.decode("utf-8", "replace"))
    return done.returncode


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1]))
