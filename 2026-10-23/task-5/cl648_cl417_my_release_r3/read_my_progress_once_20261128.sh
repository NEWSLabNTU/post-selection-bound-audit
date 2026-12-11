nvidia-smi --query-gpu=index,pci.bus_id,uuid --format=csv,noheader -i 1 </dev/null || exit "$?"
set -eu
test "$(hostname -s)" = newslab-server-241
test "$(id -u)" = 1000090
exec /usr/bin/timeout 25s python3 -I -B -S - <<'MY_PROGRESS'
from datetime import datetime, timedelta, timezone
import json
import os
from pathlib import Path
import re
import stat

ARM = Path("/home/thsxw/cl417_exposure/my_r3")
IDENTITY = "cl417-my-s20261007-v3"
NATIVE = "7c6db4d36cb24edea677b09ab14d1b18"
ROOT = ARM / "runtime" / IDENTITY
CODE = ARM / "code"
BOOT_PATH = Path("/proc/sys/kernel/random/boot_id")
BOOT = BOOT_PATH.read_text().strip()
assert BOOT == "f109deb2-a488-4e80-afaa-480cf6c65d59"


def open_record(path):
    assert path.resolve() == path, path
    stream = os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW), "rb")
    info = os.fstat(stream.fileno())
    if not stat.S_ISREG(info.st_mode) or info.st_uid != os.getuid():
        stream.close()
        raise ValueError(f"unexpected record identity: {path}")
    return stream


def read(path, limit=4 * 1024**2):
    try:
        with open_record(path) as stream:
            data = stream.read(limit + 1)
    except FileNotFoundError:
        return None
    assert len(data) <= limit, path
    return data


def rows(data):
    return [json.loads(line) for line in data.split(b"\n")[:-1] if line]


def process(pid, birth, program):
    proc = Path("/proc") / str(pid)
    try:
        observed_uid = proc.stat().st_uid
        fields = (proc / "stat").read_text().rsplit(") ", 1)[1].split()
        if fields[0] in ("Z", "X"):
            return {"pid": pid, "status": "exited"}
        if observed_uid != os.getuid() or int(fields[19]) != birth:
            return {"pid": pid, "status": "identity_mismatch"}
        argv = (proc / "cmdline").read_bytes().split(b"\0")
        if os.fsencode(program) not in argv:
            return {"pid": pid, "status": "identity_mismatch"}
        return {"pid": pid, "birth_ticks": birth, "ppid": int(fields[1]), "status": "alive"}
    except (FileNotFoundError, ProcessLookupError):
        return {"pid": pid, "status": "absent"}


def step_tail(path):
    try:
        with open_record(path) as stream:
            info = os.fstat(stream.fileno())
            offset = max(0, info.st_size - 65536)
            stream.seek(offset)
            data = stream.read(info.st_size - offset)
    except FileNotFoundError:
        return {"latest": None, "mtime": None}
    complete = rows(data.partition(b"\n")[2] if offset else data)
    latest = {key: complete[-1][key] for key in ("epoch", "batch_idx", "global_step")} if complete else None
    return {"latest": latest, "mtime": datetime.fromtimestamp(info.st_mtime, taipei).isoformat(timespec="seconds")}


taipei = timezone(timedelta(hours=8))
sample_start = datetime.now(taipei).isoformat(timespec="seconds")
lineage = read(ROOT / "RUN_LINEAGE.jsonl")
assert lineage, "missing M_Y lineage"
records = rows(lineage)
assert [row["run_id"] for row in records if row.get("kind") == "run_start"] == [NATIVE]
run = ROOT / "runs" / NATIVE
run_record = json.loads(read(run / "run_record.json"))
assert run_record["run_identity"] == IDENTITY
checkpoints = {}
for row in records:
    if row.get("kind") != "checkpoint_complete":
        continue
    epoch = row["epoch"]
    path = Path(row["checkpoint_path"])
    digest = row.get("checkpoint_sha256")
    assert type(epoch) is int and epoch >= 1 and epoch not in checkpoints, epoch
    assert path.parent == ROOT / "checkpoints" and path.resolve() == path, path
    checkpoints[epoch] = {"epoch": epoch, "global_step": row.get("global_step"), "path": str(path),
                          "file_present": path.is_file(),
                          "digest_recorded": bool(isinstance(digest, str) and re.fullmatch("[0-9a-f]{64}", digest))}
job_pid_file = read(CODE / "job/job.pid", 64)
terminal = read(CODE / "job/terminal.json")
term = json.loads(terminal) if terminal else {}
job = process(377442, 611322021, CODE / "job_formal_local.py")
entry = process(377464, 611322040, CODE / "train_entry.py")
out = {"sample_start": sample_start, "boot_id": BOOT, "identity": IDENTITY, "native_run_id": NATIVE,
       "job_pid_file": job_pid_file.decode().strip() if job_pid_file else None, "job": job, "entry": entry,
       "steps": step_tail(run / "step_log_rank0.jsonl"), "lineage_partial_tail": not lineage.endswith(b"\n"),
       "published_epochs": sorted(checkpoints), "latest_checkpoint": checkpoints[max(checkpoints)] if checkpoints else None,
       "terminal": term.get("state"), "terminal_result": (term.get("result") or {}).get("terminal_state")}
assert BOOT_PATH.read_text().strip() == BOOT
out["sample_end"] = datetime.now(taipei).isoformat(timespec="seconds")
print("MY_PROGRESS " + json.dumps(out, sort_keys=True), flush=True)
MY_PROGRESS
