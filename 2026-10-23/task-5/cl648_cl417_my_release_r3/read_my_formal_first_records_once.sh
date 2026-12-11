nvidia-smi --query-gpu=index,pci.bus_id,uuid --format=csv,noheader -i 1 </dev/null || exit "$?"
set -eu
test "$(hostname -s)" = newslab-server-241
test "$(id -u)" = 1000090
exec /usr/bin/timeout 25s python3 -I -B -S - <<'MY_FIRST'
from datetime import datetime, timedelta, timezone
import json
import os
from pathlib import Path
import re

arm = Path("/home/thsxw/cl417_exposure/my_r3")
identity = "cl417-my-s20261007-v3"
root = arm / "runtime" / identity
code = arm / "code"
boot = Path("/proc/sys/kernel/random/boot_id").read_text().strip()
assert boot == "f109deb2-a488-4e80-afaa-480cf6c65d59"

def read(path, limit=4*1024**2):
    try:
        with path.open("rb") as handle:
            data = handle.read(limit + 1)
    except FileNotFoundError:
        return None
    assert len(data) <= limit, path
    return data

def rows(raw):
    return [json.loads(line) for line in (raw or b"").split(b"\n")[:-1] if line]

def proc(pid, program):
    p = Path("/proc") / str(pid)
    try:
        if p.stat().st_uid != os.getuid():
            return None
        a = (p / "stat").read_text().rsplit(") ", 1)[1].split()
        argv = (p / "cmdline").read_bytes().split(b"\0")
        if a[0] in ("Z", "X") or os.fsencode(program) not in argv:
            return None
        return {"pid": pid, "birth_ticks": int(a[19]), "ppid": int(a[1])}
    except (FileNotFoundError, ProcessLookupError):
        return None

job_pid = read(code / "job/job.pid", 64)
job = proc(377442, code / "job_formal_local.py") if job_pid and job_pid.strip() == b"377442" else None
entries = []
if job:
    children = read(Path("/proc/377442/task/377442/children"), 8192)
    entries = [entry for pid in (children or b"").split()
               if (entry := proc(int(pid), code / "train_entry.py")) and entry["ppid"] == 377442]
starts = [r["run_id"] for r in rows(read(root / "RUN_LINEAGE.jsonl")) if r.get("kind") == "run_start"]
out = {"time": datetime.now(timezone(timedelta(hours=8))).isoformat(timespec="seconds"),
       "boot_id": boot, "identity": identity, "job_pid_file": job_pid.decode().strip() if job_pid else None,
       "job": job, "entries": entries, "native_runs": starts, "latest_step": None, "reached_64": None}
terminal = read(code / "job/terminal.json")
out["terminal"] = json.loads(terminal).get("state") if terminal else None
if len(starts) == 1 and re.fullmatch("[0-9a-f]{32}", starts[0]):
    run = root / "runs" / starts[0]
    record = read(run / "run_record.json")
    out["run_record_matches"] = bool(record and json.loads(record).get("run_identity") == identity)
    step = run / "step_log_rank0.jsonl"
    if step.is_file():
        with step.open("rb") as handle:
            offset = max(0, os.fstat(handle.fileno()).st_size - 32768)
            handle.seek(offset)
            data = handle.read(65536)
        observed = rows(data.partition(b"\n")[2] if offset else data)
        if observed:
            out["latest_step"] = {k: observed[-1][k] for k in ("epoch", "batch_idx", "global_step")}
            out["reached_64"] = observed[-1]["global_step"] >= 64
    files = {}
    payload = run / "initial_model_state.pt"
    if payload.is_file():
        files[payload.name] = {"bytes": payload.stat().st_size}
    for name in ("initial_state_record.json", "initial_state_first_forward.json"):
        raw = read(run / name)
        if raw is not None:
            data = json.loads(raw)
            files[name] = {"bytes": len(raw), "position": data.get("position"),
                           "at_first_step": data.get("at_first_step"),
                           "equal_to_batch_start": data.get("equal_to_batch_start")}
        else:
            files[name] = None
    events = rows(read(run / "run_events.jsonl"))
    out["initial_files"] = files
    out["initial_events"] = [r for r in events if r.get("kind") in
                             ("initial_state_recorded", "initial_state_first_forward")]
print("MY_FORMAL_FIRST " + json.dumps(out, sort_keys=True), flush=True)
MY_FIRST
