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
exec /usr/bin/timeout 25s python3 -I -B -S - <<'CL417_FRESH_R2_CAPTURE'
import hashlib
import json
import os
from pathlib import Path
import stat

root = Path("/home/thsxw/cl417_exposure/ab_shadow/cl417-ab-rehearsal-20261125-exit-r6")
python = "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python"
lock_sha = "00c948904c9b3215591bb37a0ff04c91e01eb1f5e5cf3033ea314747eb83ff82"
approval_sha = "e1856962aa97b83e7a82504c9aaf0636675abbf60933ccdd12c8a4a380aa76ef"
config_sha = "d978d668ad2b0c39c063727b77110d2d0565ae23587c2bd7968702157adcb5f5"
run_id = "2acd7e8d76854aa6845defdfc231ae0f"
uid = 1000090


def checked(name, wanted=None, maximum=1048576):
    p = root / name
    item = p.lstat()
    assert p.resolve(strict=True) == p and stat.S_ISREG(item.st_mode) and item.st_uid == uid
    assert item.st_nlink == 1 and item.st_size <= maximum
    raw = p.read_bytes()
    assert wanted is None or hashlib.sha256(raw).hexdigest() == wanted, name
    return raw


assert root.resolve(strict=True) == root and root.stat().st_uid == uid
lock = json.loads(checked("control/site_lock.json", lock_sha))
checked("control/approval.json", approval_sha)
checked("records/attempt_started.json", "c84c4f2b51ff1dc49132dd1eb314d9bc3afcb57e180ee3ee3c8558b01044d82f")
ready = json.loads(checked("records/controller_ready.json", "e01381952e1d9429e5fa7e853834d993e4678c12d21fb3aa2b8a59b6e4f52b0f"))
kind = "control/observe_shared_r2.py"
checked(kind, "c06c516a52761b4ec87f44ed38356662441a036b56c6af570d041c1b9b0f84f3")
base = f"mx_shadow/runtime/{root.name}"
rows = [json.loads(line) for line in checked(base + "/RUN_LINEAGE.jsonl").splitlines() if line]
assert [row["run_id"] for row in rows if row["kind"] == "run_start"] == [run_id]
site = lock["site"]
assert Path("/proc/sys/kernel/random/boot_id").read_text().strip() == ready["boot_id"] == site["boot_id"]
assert os.readlink("/proc/self/ns/pid") == site["observer_host_pid_ns"]
assert os.readlink("/proc/self/ns/mnt") == site["observation_mount_namespaces"]["host"]
prefix = base + "/runs/" + run_id + "/"
record = json.loads(checked(prefix + "run_record.json"))
assert record["run_identity"] == root.name and record["config_file_sha256"] == config_sha
initial = json.loads(checked(prefix + "initial_state_record.json", "3b168d88637e6ff3e6f725b762673c83e6343ffab9b9481d90e06cc6d449e47b"))
checked(prefix + "initial_state_first_forward.json", "a4f13f7c1b2134d1cc3a6ebc7a493259b9beb338872fd2296ea26aec19fe50bc")
local_job_pid = int(checked("mx_shadow/code/job/job.pid").strip())


def process(pid):
    path = Path("/proc") / str(pid)
    if path.stat().st_uid != uid or os.readlink(path / "ns/pid") != site["namespaces"]["pid"]:
        raise ValueError("unbound scope process")
    fields = (path / "stat").read_text().rsplit(") ", 1)[1].split()
    status = dict(line.split(":", 1) for line in (path / "status").read_text().splitlines() if ":" in line)
    ids = list(map(int, status["NSpid"].split()))
    assert len(ids) == 2 and ids[0] == pid and (path / "cgroup").read_text() == site["cgroup_record"]
    argv = (path / "cmdline").read_bytes().decode().rstrip("\0").split("\0")
    return {"pid": pid, "birth_ticks": int(fields[19]), "parent": int(fields[1]), "inner_pid": ids[1], "argv": argv}


init = ready["pid1_birth"]
init_process = process(init["pid"])
assert init_process["birth_ticks"] == init["ticks"] and init_process["inner_pid"] == 1
pending, roster = [init["pid"]], {}
while pending:
    pid = pending.pop()
    assert pid not in roster and len(roster) < 48
    try:
        row = process(pid)
        children = (Path("/proc") / str(pid) / "task" / str(pid) / "children").read_text()
    except FileNotFoundError:
        continue
    roster[pid] = row
    pending.extend(map(int, children.split()))

code = root / "mx_shadow/code"
jobs = [p for p in roster.values() if str(code / "job_formal_local.py") in p["argv"] and p["inner_pid"] == local_job_pid]
assert len(jobs) == 1
job = jobs[0]
entries = [p for p in roster.values() if (str(code / "train_entry.py") in p["argv"]
           and p["inner_pid"] == initial["pid"] and p["parent"] == job["pid"])]
assert len(entries) == 1
entry = entries[0]
assert entry["argv"][entry["argv"].index("--config-sha256") + 1] == config_sha
assert all(process(item["pid"]) == item for item in (job, entry))
print(json.dumps({"event": "R6_INDEPENDENT_BOUND_OBSERVER", "job": job, "entry": entry,
                  "run_id": run_id, "config_sha256": config_sha}, sort_keys=True), flush=True)
os.execv(python, [python, "-B", str(root / kind), str(root), "--lock-sha256", lock_sha, "--approval-sha256",
                  approval_sha, "--job-pid", str(job["pid"]), "--entry-pid", str(entry["pid"]), "--run-id", run_id])
CL417_FRESH_R2_CAPTURE
