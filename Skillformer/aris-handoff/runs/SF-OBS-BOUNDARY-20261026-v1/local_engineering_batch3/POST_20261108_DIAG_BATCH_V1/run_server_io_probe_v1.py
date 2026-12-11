# -*- coding: utf-8 -*-
"""Read-only server measurement of the D0/V0 read cost under the current shared load (test only, v1).

One SSH connection with the probe tool's fixed host and options, under `timeout`. Writes nothing on the server.
Reads only our own role stores. Never touches the other mainline. No retry, no cleanup.
It records:
- `du -sb` and file counts of the D0 and V0 role stores;
- /proc/meminfo (total, available, cached);
- `df -B1 /mnt/disk1`;
- the device's /proc/diskstats line, before and after;
- two timed passes that read and SHA-256 every file under both stores (what the loader's verification costs);
  the second pass shows whether the page cache keeps the stores between runs.
Runs at `nice -n 10` like the scheduler's children.
usage: python -I -B run_server_io_probe_v1.py <label> <probe_label>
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
DEPLOY = HERE.parent / "POST_20261108_STABILIZED_DEPLOY_V1"
ROOT = next(path for path in HERE.parents if (path / "AGENTS.md").is_file())
sys.path.insert(0, str(ROOT / "aris-handoff/tools"))
import first_d0_server_request_runner_v3 as transport  # noqa: E402

D0 = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/a4_roles_d0_20261106_v1/D0"
V0 = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/a4_roles_v0_20261106_v1/V0"
PASS = ("s=$(date +%s.%N); find {d0} {v0} -type f -print0 | xargs -0 nice -n 10 sha256sum | sha256sum; "
        "e=$(date +%s.%N); echo PASS{n}_SECONDS $(echo \"$e - $s\" | bc)").format
COMMAND = "; ".join([
    "echo ===DU; du -sb {d0} {v0}; echo ===COUNT; find {d0} -type f | wc -l; find {v0} -type f | wc -l",
    "echo ===MEM; grep -E '^(MemTotal|MemAvailable|Cached|Buffers):' /proc/meminfo",
    "echo ===DF; df -B1 /mnt/disk1",
    "echo ===DEV; df --output=source /mnt/disk1 | tail -1",
    "echo ===DISKSTATS_BEFORE; cat /proc/diskstats",
    "echo ===PASS1; " + PASS(d0="{d0}", v0="{v0}", n=1),
    "echo ===PASS2; " + PASS(d0="{d0}", v0="{v0}", n=2),
    "echo ===DISKSTATS_AFTER; cat /proc/diskstats",
    "echo ===MEM_AFTER; grep -E '^(MemAvailable|Cached):' /proc/meminfo",
]).format(d0=D0, v0=V0)
REMOTE = "/usr/bin/timeout -k 10 2400 /bin/sh -c '%s'" % COMMAND.replace("'", "'\\''")


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def main(label, probe_label):
    if not (re.fullmatch(r"[a-z0-9]{1,24}", label) and re.fullmatch(r"[A-Za-z0-9_]{1,40}", probe_label)):
        raise SystemExit("labels differ")
    probe = DEPLOY / "SERVER_PROBES" / probe_label
    inspection = json.loads((probe / "INSPECTION.json").read_bytes())
    if inspection.get("verdict") != "CLEAR" or inspection.get("stdout_sha256") != sha((probe / "stdout.txt").read_bytes()):
        raise SystemExit("probe inspection missing, not CLEAR, or for other bytes")
    folder = HERE / "SERVER_SANITY" / ("io_" + label)
    folder.mkdir(parents=True, exist_ok=False)
    argv = [str(a) for a in transport.ssh_argv(REMOTE)]
    record = {"label": label, "probe": probe_label, "read_only": True, "connections": 1, "retry": False,
              "cleanup": False, "test_only_never_registered": True, "argv": argv,
              "started_at_utc": datetime.now(timezone.utc).isoformat()}
    try:
        done = subprocess.run(argv, capture_output=True, timeout=2500)
        code, out, err, error = done.returncode, done.stdout, done.stderr, None
    except subprocess.TimeoutExpired as exc:
        code, out, err, error = None, exc.stdout or b"", exc.stderr or b"", "timeout"
    (folder / "stdout.txt").write_bytes(out)
    (folder / "stderr.txt").write_bytes(err)
    record.update(exit_code=code, error=error, finished_at_utc=datetime.now(timezone.utc).isoformat(),
                  stdout_sha256=sha(out), stderr_sha256=sha(err))
    (folder / "METHOD_RECORD.json").write_text(json.dumps(record, indent=1), encoding="utf-8")
    text = out.decode("utf-8", "replace")
    print("\n".join(line for line in text.splitlines() if not re.match(r"\s*\d+\s+\d+\s+\w", line))[:6000])
    print("exit", code, error, err.decode("utf-8", "replace")[-1500:])
    return 0 if code == 0 else 2


if __name__ == "__main__":
    raise SystemExit(main(*sys.argv[1:]))
