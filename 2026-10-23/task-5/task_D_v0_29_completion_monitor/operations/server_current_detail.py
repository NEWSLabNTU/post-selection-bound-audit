#!/usr/bin/env python3
"""Focused read-only current-batch detail without walking artifact trees."""
import json
import os
import re
import sqlite3
import subprocess
import time
from pathlib import Path

P = Path("/mnt/disk1/thsxw/unitraj_av2_v1")
R = P / "runtime/task_D_train_s02_continuation_v0_27"
L = P / "runtime/task_D_train_s02_continuation_v0_27_launch"
DB = P / "runtime/cross_stage_scheduler_v1/cross_stage_ledger.sqlite3"


def process(pid):
    try:
        fields = ((Path("/proc") / str(pid) / "stat").read_text().rsplit(")", 1)[1].split())
        return {"exists": True, "pid": pid, "ppid": int(fields[1]), "sid": int(fields[3]),
                "tty_nr": int(fields[4]), "start_ticks": int(fields[19])}
    except FileNotFoundError:
        return {"exists": False, "pid": pid}


gpu = subprocess.run(
    ["nvidia-smi", "--query-gpu=timestamp,utilization.gpu,memory.used", "--format=csv,noheader"],
    stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=30,
)
server_date = subprocess.run(
    ["date", "--iso-8601=ns"], stdin=subprocess.DEVNULL,
    capture_output=True, text=True, timeout=10,
)
launch = json.loads((L / "launch.json").read_text())
batch_roots = sorted(
    [path for path in R.iterdir() if path.is_dir() and re.fullmatch(r"train-s02-batch-\d{4}", path.name)]
)
current = batch_roots[-1]

def stat(path):
    try:
        item = path.stat()
        return {"exists": True, "bytes": item.st_size, "mtime_ns": item.st_mtime_ns}
    except FileNotFoundError:
        return {"exists": False}


c = sqlite3.connect(DB.as_uri() + "?mode=ro", uri=True)
c.row_factory = sqlite3.Row
c.execute("PRAGMA query_only=ON")
pattern = f"%-{current.name}-rec-%"
try:
    recording_states = {
        row["state"]: int(row["n"])
        for row in c.execute(
            "SELECT state,COUNT(*) AS n FROM reservations WHERE task_id LIKE ? GROUP BY state", (pattern,)
        )
    }
    current_unsettled = [
        dict(row)
        for row in c.execute(
            "SELECT token,task_id,state,reserved_bytes,actual_written_bytes,output_root "
            "FROM reservations WHERE task_id LIKE ? AND state IN ('ACTIVE','HELD') ORDER BY rowid",
            (pattern,),
        )
    ]
finally:
    c.close()

out = {
    "schema": "task-d-v0-29-current-detail-v1",
    "sampled_unix_ns": time.time_ns(),
    "gpu": gpu.stdout.strip(),
    "server_date": server_date.stdout.strip(),
    "current_batch": current.name,
    "controller": process(int(launch["controller_pid"])),
    "controller_stdout": stat(L / "controller.stdout"),
    "controller_stderr": stat(L / "controller.stderr"),
    "dispatch_stdout": stat(current / "dispatch.stdout"),
    "dispatch_stderr": stat(current / "dispatch.stderr"),
    "accepted": (current / "ACCEPTED_BATCH.json").is_file(),
    "failed": (R / "FAILED.json").is_file(),
    "final": (R / "FINAL.json").is_file(),
    "recording_reservation_states": recording_states,
    "current_recording_unsettled": current_unsettled,
    "committed_anchor_count": None,
    "committed_anchor_count_reason": "not available from status receipts or ledger without walking recording artifacts before batch dispatch completion",
}
print(json.dumps(out, sort_keys=True))
