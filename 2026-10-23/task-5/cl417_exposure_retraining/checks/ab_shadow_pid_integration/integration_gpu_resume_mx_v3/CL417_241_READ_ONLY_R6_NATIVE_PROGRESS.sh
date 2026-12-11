#!/bin/bash
set -euo pipefail
export LC_ALL=C
gpu=$(nvidia-smi --query-gpu=index,pci.bus_id,uuid --format=csv,noheader -i 1)
printf '%s\n' "$gpu"
test "$gpu" = '1, 00000000:04:00.0, GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581'
test "$(hostname -s)" = newslab-server-241
test "$(id -un)" = thsxw
test "$(id -u)" = 1000090
export CUDA_VISIBLE_DEVICES='' NVIDIA_VISIBLE_DEVICES=void
exec /usr/bin/timeout 30s python3 -I -B -S - <<'CL417_R6_PROGRESS_PY'
import datetime
import hashlib
import json
import os
import re
from pathlib import Path
import stat
import time

root = Path("/home/thsxw/cl417_exposure/ab_shadow/cl417-ab-rehearsal-20261125-exit-r6")
assert root.resolve(strict=True) == root and root.stat().st_uid == 1000090
boot = Path("/proc/sys/kernel/random/boot_id").read_text().strip()
assert boot == "f109deb2-a488-4e80-afaa-480cf6c65d59"


def emit(record):
    print(json.dumps(record, sort_keys=True), flush=True)


def read(relative, maximum=1048576, allow_tail=False):
    path = root / relative
    try:
        before = path.lstat()
    except FileNotFoundError:
        emit({"file": relative, "state": "ABSENT"})
        return None
    assert (path.resolve(strict=True) == path and stat.S_ISREG(before.st_mode)
            and before.st_uid == 1000090 and before.st_nlink == 1)
    result = {"file": relative, "bytes_at_open": before.st_size}
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW)
    with os.fdopen(fd, "rb") as handle:
        current = os.fstat(handle.fileno())
        assert (before.st_dev, before.st_ino) == (current.st_dev, current.st_ino)
        where = max(0, current.st_size - maximum) if allow_tail else 0
        handle.seek(where)
        result["offset"] = where
        raw = handle.read(maximum + 1)
    if len(raw) > maximum:
        emit(dict(result, state="OVER_BOUND"))
        return None
    emit(dict(result, state="PRESENT", available_sha256=hashlib.sha256(raw).hexdigest(),
              content=raw.decode("utf-8", errors="replace")))
    return raw


lock = read("control/site_lock.json")
marker = read("records/attempt_started.json")
release = read("control/watcher/release/mx")
assert hashlib.sha256(lock).hexdigest() == "00c948904c9b3215591bb37a0ff04c91e01eb1f5e5cf3033ea314747eb83ff82"
assert hashlib.sha256(marker).hexdigest() == "c84c4f2b51ff1dc49132dd1eb314d9bc3afcb57e180ee3ee3c8558b01044d82f"
assert hashlib.sha256(release).hexdigest() == "3ecf59f28efcd264176a1a704f83e62ebe1ffdd4e12e82a61159840238faee08"
attempt = json.loads(marker)
seconds = (attempt["started_monotonic_ns"] + attempt["run_limit_seconds"] * 10**9 - time.monotonic_ns()) // 10**9
emit({"event": "R6_READ_ONLY_PROGRESS", "attempt_id": root.name, "action_seconds_remaining": seconds,
      "utc": datetime.datetime.now(datetime.timezone.utc).isoformat()})

for name, size, tail in (
    ("control/watcher/state.json", 16384, False),
    ("control/watcher/watch.log", 32768, True),
    ("control/watcher/ALERT_mx_held", 8192, False),
    ("records/sequence.stdout", 32768, True),
    ("records/sequence.stderr", 32768, True),
    ("records/sequence_result.json", 16384, False),
    ("records/controller.stdout", 16384, True),
    ("mx_shadow/code/job/job.pid", 512, False),
    ("mx_shadow/code/job/job.out", 32768, True),
    ("mx_shadow/code/job/job.err", 32768, True),
    ("mx_shadow/code/job/terminal.json", 16384, False),
    ("records/host_entry.json", 16384, False),
    ("records/r2_observer.stdout", 8388608, False),
    ("control/launch_hold.json", 8192, False),
    ("records/controller_terminal.json", 16384, False),
    ("records/exit_births.json", 65536, False),
):
    read(name, size, tail)
identity_prefix = "mx_shadow/runtime/" + root.name
lineage = read(identity_prefix + "/RUN_LINEAGE.jsonl", 1048576)
if lineage:
    starts = [row["run_id"] for line in lineage.splitlines() if line
              for row in [json.loads(line)] if row.get("kind") == "run_start"]
    if len(starts) == 1 and re.fullmatch(r"[0-9a-f]{32}", starts[0]):
        scoped_run = identity_prefix + "/runs/" + starts[0]
        emit({"event": "R6_NATIVE_RUN", "run_id": starts[0], "scoped_run": scoped_run})
        for name, size, tail in (
            ("run_record.json", 524288, False),
            ("run_events.jsonl", 65536, True),
            ("initial_state_record.json", 1048576, False),
            ("initial_state_first_forward.json", 1048576, False),
            ("step_log_rank0.jsonl", 32768, True),
            ("budget_log.jsonl", 32768, True),
        ):
            read(scoped_run + "/" + name, size, tail)
assert Path("/proc/sys/kernel/random/boot_id").read_text().strip() == boot
CL417_R6_PROGRESS_PY
