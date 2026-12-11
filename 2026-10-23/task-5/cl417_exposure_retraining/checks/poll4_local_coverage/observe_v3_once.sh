#!/bin/bash
set -euo pipefail
export LC_ALL=C
gpu=$(nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.free --format=csv,noheader,nounits -i 1)
printf '%s\n' "$gpu"
case "$gpu" in "1, 00000000:04:00.0, GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581, "*) ;; *) exit 3 ;; esac
test "$(hostname -s)" = newslab-server-241
test "$(id -un)" = thsxw
test "$(id -u)" = 1000090
exec /usr/bin/timeout 35s python3 -I -B -S - <<'CL417_FORMAL_MX_OBSERVE'
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess

base = Path("/home/thsxw/cl417_exposure")
watch = base / "ctl/watch5"
arm = base / "mx_r3"
code = arm / "code"
run_identity = "cl417-mx-s20261007-v3"
uuid = "GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581"
bdf = "00000000:04:00.0"
boot_id = "f109deb2-a488-4e80-afaa-480cf6c65d59"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def read(path, maximum=1048576, missing=False):
    try:
        s = path.lstat()
    except FileNotFoundError:
        if missing:
            return None
        raise
    assert (path.resolve(strict=True) == path and stat.S_ISREG(s.st_mode) and s.st_uid == 1000090
            and s.st_nlink == 1 and s.st_size <= maximum), str(path)
    return path.read_bytes()


def jsonlines(raw):
    if raw is None:
        return []
    return [json.loads(line) for line in raw.splitlines(keepends=True) if line.endswith(b"\n") and line.strip()]


def step_tail(path):
    try:
        size = path.stat().st_size
    except FileNotFoundError:
        return []
    entry = path.lstat()
    assert path.resolve(strict=True) == path and stat.S_ISREG(entry.st_mode) and entry.st_uid == 1000090
    assert entry.st_nlink == 1
    offset = max(0, size - 16384)
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW)
    with os.fdopen(fd, "rb") as stream:
        assert (os.fstat(stream.fileno()).st_dev, os.fstat(stream.fileno()).st_ino) == (entry.st_dev, entry.st_ino)
        stream.seek(offset)
        raw = stream.read(32768)
    if offset:
        raw = raw.partition(b"\n")[2]
    return [{k: row[k] for k in ("epoch", "batch_idx", "global_step")} for row in jsonlines(raw)[-3:]]


def process(pid, program):
    path = Path("/proc") / str(pid)
    try:
        assert path.stat().st_uid == 1000090
        ns = os.readlink(path / "ns/pid")
        assert ns == os.readlink("/proc/self/ns/pid")
        stat_fields = (path / "stat").read_text().rsplit(") ", 1)[1].split()
        argv = (path / "cmdline").read_bytes().decode().rstrip("\0").split("\0")
    except FileNotFoundError:
        return None
    if str(program) not in argv:
        return None
    return {"pid": pid, "ticks": int(stat_fields[19]), "ppid": int(stat_fields[1]), "argv": argv, "pid_namespace": ns}


def emit(values):
    print(json.dumps(values, sort_keys=True), flush=True)


import time
from datetime import datetime, timezone
assert Path("/proc/sys/kernel/random/boot_id").read_text().strip() == boot_id
state = json.loads(read(watch / "state.json"))
store = arm / "runtime" / run_identity / "runs/a93dde243a8a4fddbdc3ff9f5bb9387b"
assert json.loads(read(store / "run_record.json"))["run_identity"] == run_identity
log = store / "step_log_rank0.jsonl"
def snapshot():
    steps = step_tail(log)
    return {"time": datetime.now(timezone.utc).isoformat(), "last_steps": steps,
            "log_mtime":log.stat().st_mtime if steps else None}
first = snapshot()
time.sleep(4)
second = snapshot()
for pid, ticks, path in [(4027908,591541702,code/"job_formal_local.py"),(4028019,591541730,code/"train_entry.py"),(3927280,591511026,watch/"watch_241_v5r3.py")]:
    proc = process(pid,path)
    print("identity",pid, bool(proc and proc["ticks"] == ticks))
term = json.loads(read(code/"job/terminal.json",missing=True) or b"{}")
state = json.loads(read(watch/"state.json"))
emit({"first":first,"second":second,"terminal":term.get("state"),"terminal_result":(term.get("result") or {}).get("terminal_state"),"mx_phase":state["mx"].get("phase"),"my_phase":state["my"].get("phase"),"mx_hold":os.path.lexists(watch/"ALERT_mx_held"),"my_hold":os.path.lexists(watch/"ALERT_my_held")})
CL417_FORMAL_MX_OBSERVE
