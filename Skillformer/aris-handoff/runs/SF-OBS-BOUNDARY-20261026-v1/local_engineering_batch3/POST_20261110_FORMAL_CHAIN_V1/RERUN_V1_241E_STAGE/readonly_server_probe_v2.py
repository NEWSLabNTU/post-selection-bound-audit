"""One read-only SSH probe before a server action: ps of the shared account and GPU usage (v2).

v2 (binding review 1): the remote shell runs with -e, so the first failing command ends the probe with a
nonzero status (ps can no longer fail behind a succeeding nvidia-smi); SSH timeout and startup errors are
caught and recorded with any partial output. Fixed command, no writes on the server, one connection, no
retry. Exit 0 only when SSH and every remote command succeeded.
usage: python -I -B readonly_server_probe_v2.py <label>
"""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))  # 241 site profile: this folder's transport (host 241)
import first_d0_server_request_runner_v3 as transport  # noqa: E402  (fixed host, options, executables)

# 241 site profile: the GPU0 shim must hold its reviewed bytes (else the probe fails), and both GPU queries
# name GPU0 by UUID (GPU1 belongs to the other mainline).
GPU0 = "GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f"
SHIM_SHA = "fb2d4884eb6c9a4b8417775d298486c9d828141d0b423f5eb0f700396844b1b9"
COMMANDS = ('test "$(sha256sum < /home/thsxw/skillformer_obs_boundary_v1/site_bin/nvidia-smi)" = "%s  -"; ' % SHIM_SHA +
            "ps -u thsxw -o pid,ppid,sid,stat,etime,comm,args; "
            "echo ===GPU; nvidia-smi -i " + GPU0 + " --query-gpu=memory.used,memory.total,utilization.gpu "
            "--format=csv,noheader,nounits; "
            "echo ===APPS; nvidia-smi -i " + GPU0 + " --query-compute-apps=pid,used_memory --format=csv,noheader,nounits")
REMOTE = "/usr/bin/timeout -k 5 60 /bin/sh -ec '" + COMMANDS + "'"
SSH_TIMEOUT = 90


def as_bytes(value):
    if value is None:
        return b""
    return value if isinstance(value, bytes) else value.encode("utf-8", "replace")


def main(label, argv=None, runner=subprocess.run):
    out = HERE.parents[1] / "POST_20261108_STABILIZED_DEPLOY_V1" / "SERVER_PROBES" / label  # one probe folder
    out.mkdir(parents=True, exist_ok=False)
    argv = argv or [str(item) for item in transport.ssh_argv(REMOTE)]
    started = datetime.now(timezone.utc).isoformat()
    outcome, code, stdout, stderr, error = "COMPLETED", None, b"", b"", None
    try:
        done = runner(argv, stdin=subprocess.DEVNULL, capture_output=True, timeout=SSH_TIMEOUT, shell=False)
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
    record = {"label": label, "argv": argv, "read_only": True, "connections": 1, "retry": False,
              "outcome": outcome, "exit_code": code, "error": error,
              "started_at_utc": started, "finished_at_utc": finished,
              "stdout_sha256": hashlib.sha256(stdout).hexdigest(), "stderr_sha256": hashlib.sha256(stderr).hexdigest()}
    (out / "PROBE.json").write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(record, indent=1))
    print(stdout.decode("utf-8", "replace"))
    print(stderr.decode("utf-8", "replace"))
    return 0 if outcome == "COMPLETED" else 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1]))
