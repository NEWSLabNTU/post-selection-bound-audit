# -*- coding: utf-8 -*-
"""One read-only SSH check of memory and kernel OOM-killer messages on 241 (diagnosis only; 2026-11-14).

Why: two of our CPU test processes (trainer8f in t241s2c, trainer8ok in t241s2f) ended with SIGKILL inside
test_other_kinds well before their time limits (exit 137). This checks whether the kernel OOM killer was involved.
Fixed command, no writes, no signals, one connection, no retry; the RERUN_V1_241 transport (host 10.4.42.241).
Output saved to SERVER_TESTS/MEMCHECK/<label>/ with the argv, exit code and SHA-256.
usage: python -I -B readonly_memory_check_241_v1.py <label>
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("_site241_memcheck_transport",
                                               HERE / "RERUN_V1_241" / "first_d0_server_request_runner_v3.py")
transport = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(transport)
assert transport.HOST == "thsxw@10.4.42.241"
COMMAND = ("/usr/bin/timeout -k 5 60 /bin/sh -c '"
           "echo ===FREE; free -m; echo ===OURS; ps -u thsxw -o pid,rss,vsz,etime,args --sort=-rss | head -12 | cut -c1-200; echo ===TOP_RSS_ALL; ps -eo user,pid,rss,etime,comm --sort=-rss | head -12; echo ===NPROC; nproc; echo ===UPTIME; uptime; "
           "echo ===JOURNAL; journalctl -k --since \"-6h\" --no-pager 2>&1 | grep -i -E \"oom|out of memory|killed process\" | tail -40; "
           "echo ===DMESG; dmesg 2>&1 | grep -i -E \"oom|out of memory|killed process|not permitted\" | tail -40'")


def main(label):
    if not re.fullmatch(r"[A-Za-z0-9_]{1,40}", label):
        raise SystemExit(__doc__)
    out = HERE / "SERVER_TESTS" / "MEMCHECK" / label
    out.mkdir(parents=True, exist_ok=False)
    argv = [str(item) for item in transport.ssh_argv(COMMAND)]
    started = datetime.now(timezone.utc).isoformat()
    try:
        done = subprocess.run(argv, stdin=subprocess.DEVNULL, capture_output=True, timeout=120, shell=False)
        stdout, stderr, code, error = done.stdout, done.stderr, done.returncode, None
    except subprocess.TimeoutExpired as exc:
        stdout, stderr, code, error = exc.stdout or b"", exc.stderr or b"", None, "local timeout"
    (out / "stdout.txt").write_bytes(stdout)
    (out / "stderr.txt").write_bytes(stderr)
    record = {"label": label, "argv": argv, "read_only": True, "connections": 1, "retry": False, "exit_code": code,
              "error": error, "started_at_utc": started, "finished_at_utc": datetime.now(timezone.utc).isoformat(),
              "stdout_sha256": hashlib.sha256(stdout).hexdigest(), "stderr_sha256": hashlib.sha256(stderr).hexdigest()}
    (out / "RECORD.json").write_bytes((json.dumps(record, indent=1) + "\n").encode())
    sys.stdout.write(stdout.decode("utf-8", "replace"))
    return 0 if code == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main(*sys.argv[1:]))
