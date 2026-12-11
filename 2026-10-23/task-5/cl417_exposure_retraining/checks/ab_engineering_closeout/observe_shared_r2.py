"""Read-only snapshot of a point-bound lab attempt and two observed local PIDs."""
import argparse
import base64
import datetime as dt
import hashlib
import json
import os
import re
import subprocess
from pathlib import Path

from shared_common import approved_lock, confined, digest, exact_bytes

PROC_ENV = {b"CUDA_VISIBLE_DEVICES", b"NVIDIA_VISIBLE_DEVICES", b"CUDA_DEVICE_ORDER", b"CL417_SHADOW_ATTEMPT"}


def proc_snapshot(pid, allowed_program, root):
    p = Path("/proc") / str(pid)
    stat = (p / "stat").read_text(encoding="ascii")
    argv = (p / "cmdline").read_bytes().decode().rstrip("\0").split("\0")
    if str(confined(root, allowed_program)) not in argv:
        raise ValueError(f"unbound program for PID {pid}")
    status = dict(line.split(":", 1) for line in (p / "status").read_text().splitlines() if ":" in line)
    tail = stat.rsplit(") ", 1)[1].split()
    selected = {}
    for line in (p / "environ").read_bytes().split(b"\0"):
        key, _, value = line.partition(b"=")
        if key in PROC_ENV:
            selected[key.decode()] = value.decode()
    cgroup = (p / "cgroup").read_text()
    again = (p / "stat").read_text(encoding="ascii").rsplit(") ", 1)[1].split()
    if tail[19] != again[19]:
        raise ValueError(f"PID changed identity while being observed: {pid}")
    pid_namespace = os.readlink(p / "ns/pid")
    return {"pid": pid, "ppid": int(tail[1]), "pid_namespace": pid_namespace,
            "start_ticks": int(tail[19]), "pgid": int(tail[2]), "sid": int(tail[3]),
            "uid": int(status["Uid"].split()[1]), "nspid": [int(x) for x in status["NSpid"].split()],
            "cgroup": cgroup, "argv": argv, "visible": selected}


def gpu_query(executable, fields):
    command = [executable, fields, "--format=csv,noheader,nounits"]
    p = subprocess.run(command, capture_output=True, timeout=30, text=True, check=False)
    return {"argv": command, "rc": p.returncode, "stdout": p.stdout, "stderr": p.stderr}


def run_relative(attempt_id, run_id):
    if not re.fullmatch(r"[0-9a-f]{32}", run_id):
        raise ValueError("native run UUID required")
    return "mx_shadow/runtime/" + attempt_id + "/runs/" + run_id + "/"


def named_records(root, attempt_id, run_id):
    runtime = run_relative(attempt_id, run_id)
    fixed = {"attempt": "records/attempt_started.json", "sequence": "records/sequence_result.json",
             "job_pid": "mx_shadow/code/job/job.pid", "watch_log": "control/watcher/watch.log",
             "job_out": "mx_shadow/code/job/job.out", "run_record": runtime + "run_record.json",
             "run_events": runtime + "run_events.jsonl",
             "initial": runtime + "initial_state_record.json", "forward": runtime + "initial_state_first_forward.json",
             "budget_log": runtime + "budget_log.jsonl", "step_log": runtime + "step_log_rank0.jsonl"}
    captured = {}
    for name, relative in fixed.items():
        try:
            raw = exact_bytes(confined(root, relative), 16 * 1024 * 1024)
        except FileNotFoundError:
            captured[name] = None
        else:
            captured[name] = {"path": relative, "bytes": len(raw), "sha256": digest(raw),
                              "raw_b64": base64.b64encode(raw).decode("ascii")}
    return captured


def state_file_info(root, attempt_id, run_id):
    try:
        path = confined(root, run_relative(attempt_id, run_id) + "initial_model_state.pt")
    except FileNotFoundError:
        return None
    if not path.is_file() or path.stat().st_size > 4294967296:
        raise ValueError("initial state shape exceeds the lab evidence budget")
    digest_state = hashlib.sha256()
    with path.open("rb") as f:
        before = os.fstat(f.fileno())
        for block in iter(lambda: f.read(1024 * 1024), b""):
            digest_state.update(block)
        after = os.fstat(f.fileno())
    if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
        raise ValueError("initial state changed during capture")
    return {"bytes": before.st_size, "sha256": digest_state.hexdigest()}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("lab_root", type=Path)
    p.add_argument("--lock-sha256", required=True)
    p.add_argument("--approval-sha256", required=True)
    p.add_argument("--job-pid", required=True, type=int)
    p.add_argument("--entry-pid", required=True, type=int)
    p.add_argument("--run-id", required=True, help="native run UUID for the exact output subdirectory")
    args = p.parse_args()
    root = args.lab_root
    lock = approved_lock(root, args.lock_sha256, args.approval_sha256)
    if os.uname().nodename != lock["site"]["host"]:
        raise ValueError("unbound observation host")
    proc_view = os.readlink("/proc/self/ns/pid")
    if proc_view != lock["site"]["observer_host_pid_ns"]:
        raise ValueError("observer is outside the approved host PID view")
    boot_id = Path("/proc/sys/kernel/random/boot_id").read_text(encoding="ascii").strip()
    gpu = lock["site"]["nvidia_smi"]
    if gpu != "/usr/bin/nvidia-smi":
        raise ValueError("unbound NVIDIA query program")
    # First external operation on this approved node.
    board = gpu_query(gpu, "--query-gpu=index,pci.bus_id,uuid,memory.used,memory.total")
    if min(args.job_pid, args.entry_pid) < 2:
        raise ValueError("invalid observed PIDs")
    job = proc_snapshot(args.job_pid, "mx_shadow/code/job_formal_local.py", root)
    entry = proc_snapshot(args.entry_pid, "mx_shadow/code/train_entry.py", root)
    for item in (job, entry):
        if (item["uid"], item["cgroup"]) != (lock["site"]["uid"], lock["site"]["cgroup_record"]):
            raise ValueError("PID does not belong to the approved shadow cgroup")
    records = named_records(root, lock["attempt_id"], args.run_id)
    state = state_file_info(root, lock["attempt_id"], args.run_id)
    apps = gpu_query(gpu, "--query-compute-apps=pid,gpu_uuid")
    job_after = proc_snapshot(args.job_pid, "mx_shadow/code/job_formal_local.py", root)
    entry_after = proc_snapshot(args.entry_pid, "mx_shadow/code/train_entry.py", root)
    if boot_id != Path("/proc/sys/kernel/random/boot_id").read_text(encoding="ascii").strip():
        raise ValueError("boot identity changed during capture")
    capture = {"attempt_id": lock["attempt_id"], "lock_sha256": args.lock_sha256,
               "run_id": args.run_id, "capture_boot_id": boot_id,
               "observer_host_pid_ns": proc_view, "approved_observer_host_pid_ns": lock["site"]["observer_host_pid_ns"],
               "capture_host": os.uname().nodename, "captured_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
               "approved_gpu_index": lock["site"]["gpu_index"], "approved_gpu_bdf": lock["site"]["gpu_bdf"],
               "approved_gpu_uuid": lock["site"]["gpu_uuid"], "card_query": board, "compute_query": apps,
               "job": job, "entry": entry, "job_after": job_after, "entry_after": entry_after,
               "records": records, "state_file": state}
    print(json.dumps(capture, sort_keys=True))


if __name__ == "__main__":
    try:
        main()
    except (KeyError, OSError, ValueError, subprocess.SubprocessError) as exc:
        print(json.dumps({"status": "UNKNOWN", "reason": str(exc)}, sort_keys=True))
        raise SystemExit(2)
