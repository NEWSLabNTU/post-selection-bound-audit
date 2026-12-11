#!/usr/bin/env python3
"""Low-cost, read-only status for the fixed v0.27 production continuation."""
import json
import os
import sqlite3
import subprocess
import time
from pathlib import Path

P = Path("/mnt/disk1/thsxw/unitraj_av2_v1")
R = P / "runtime/task_D_train_s02_continuation_v0_27"
L = P / "runtime/task_D_train_s02_continuation_v0_27_launch"
DB = P / "runtime/cross_stage_scheduler_v1/cross_stage_ledger.sqlite3"


def load(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return None


def proc(pid):
    try:
        root = Path("/proc") / str(pid)
        fields = (root / "stat").read_text().rsplit(")", 1)[1].split()
        return {
            "exists": True,
            "pid": pid,
            "ppid": int(fields[1]),
            "sid": int(fields[3]),
            "tty_nr": int(fields[4]),
            "start_ticks": int(fields[19]),
            "cmdline": [
                item.decode(errors="replace")
                for item in (root / "cmdline").read_bytes().split(b"\0")
                if item
            ],
        }
    except FileNotFoundError:
        return {"exists": False, "pid": pid}


gpu = subprocess.run(
    ["nvidia-smi", "--query-gpu=timestamp,utilization.gpu,memory.used", "--format=csv,noheader"],
    stdin=subprocess.DEVNULL,
    capture_output=True,
    text=True,
    timeout=30,
)
server_date = subprocess.run(
    ["date", "--iso-8601=ns"], stdin=subprocess.DEVNULL,
    capture_output=True, text=True, timeout=10,
)
launch = load(L / "launch.json") or {}
controller_pid = int(launch.get("controller_pid", -1))
supervisor_pid = int(launch.get("supervisor_pid", -1))

batches = []
for number in range(2, 21):
    batch_id = f"train-s02-batch-{number:04d}"
    root = R / batch_id
    if not root.is_dir():
        continue
    accepted = load(root / "ACCEPTED_BATCH.json")
    dispatch_exit = load(root / "dispatch.exit.json")
    gate_exit = load(root / "e_native.exit.json")
    if accepted is not None:
        phase = "ACCEPTED"
    elif (root / "e_native.launch.json").is_file():
        phase = "GATE_RUNNING_OR_FINALIZING"
    elif dispatch_exit is not None:
        phase = "CONVERSION_DONE_PRE_GATE"
    elif (root / "dispatch.launch.json").is_file():
        phase = "CONVERTING"
    elif (root / "admission.json").is_file():
        phase = "ADMITTED"
    else:
        phase = "DIRECTORY_CREATED"
    batches.append(
        {
            "batch_id": batch_id,
            "phase": phase,
            "accepted_status": None if accepted is None else accepted.get("status"),
            "dispatch_exit": dispatch_exit,
            "gate_exit": gate_exit,
        }
    )

c = sqlite3.connect(DB.as_uri() + "?mode=ro", uri=True)
c.row_factory = sqlite3.Row
c.execute("PRAGMA query_only=ON")
try:
    unsettled = [
        dict(row)
        for row in c.execute(
            "SELECT token,task_id,stage,component,output_root,reserved_bytes,actual_written_bytes,state "
            "FROM reservations WHERE state IN ('ACTIVE','HELD') ORDER BY rowid"
        )
    ]
    reservation_counts = {
        row["state"]: int(row["n"])
        for row in c.execute("SELECT state,COUNT(*) AS n FROM reservations GROUP BY state")
    }
    artifact_by_stage = {
        row["stage"]: {"count": int(row["n"]), "committed_bytes": int(row["b"] or 0)}
        for row in c.execute(
            "SELECT stage,COUNT(*) AS n,SUM(actual_allocated_bytes) AS b FROM artifacts GROUP BY stage"
        )
    }
finally:
    c.close()

vfs = os.statvfs(P)
out = {
    "schema": "task-d-v0-29-lightweight-monitor-v1",
    "sampled_unix_ns": time.time_ns(),
    "gpu": gpu.stdout.strip(),
    "server_date": server_date.stdout.strip(),
    "controller": proc(controller_pid),
    "supervisor": proc(supervisor_pid),
    "controller_stdout_bytes": (L / "controller.stdout").stat().st_size,
    "controller_stderr_bytes": (L / "controller.stderr").stat().st_size,
    "controller_exit": load(L / "exit.json"),
    "run_final": load(R / "FINAL.json"),
    "run_failure": load(R / "FAILED.json"),
    "batches": batches,
    "accepted_count": sum(1 for row in batches if row["phase"] == "ACCEPTED"),
    "unsettled": unsettled,
    "reservation_counts": reservation_counts,
    "artifact_by_stage": artifact_by_stage,
    "free_bytes": vfs.f_bavail * vfs.f_frsize,
}
print(json.dumps(out, sort_keys=True))
