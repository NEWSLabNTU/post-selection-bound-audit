import hashlib
import json
import os
from datetime import datetime
from pathlib import Path
import signal
import subprocess
import time


ROOT = Path("/home/thsxw/cl870_mtr_5090_short")
PYTHON = ROOT / "venv/bin/python"
HEADROOM = 24 * 1024
PERIOD = 10.0


def event(label, **fields):
    print("CL870_" + label, json.dumps({"time": datetime.now().astimezone().isoformat(), **fields},
                                       sort_keys=True), flush=True)


def nv(argument):
    raw = subprocess.check_output(["nvidia-smi", argument, "--format=csv,noheader,nounits"], text=True, timeout=8)
    return [[field.strip() for field in line.split(",")] for line in raw.splitlines() if line.strip()]


def inventory():
    fields = ["index", "uuid", "name", "capability", "total_mib", "used_mib", "free_mib", "utilization_pct"]
    cards = []
    for raw in nv("--query-gpu=index,uuid,name,compute_cap,memory.total,memory.used,memory.free,utilization.gpu"):
        card = dict(zip(fields, raw))
        for key in ("index", "total_mib", "used_mib", "free_mib", "utilization_pct"):
            card[key] = int(card[key])
        cards.append(card)
    return cards


def apps(uuid, own):
    return [{"pid": int(pid), "used_mib": memory, "own": int(pid) in own}
            for gpu, pid, memory in nv("--query-compute-apps=gpu_uuid,pid,used_gpu_memory") if gpu == uuid]


def in_group(pid, group):
    try:
        return os.getpgid(pid) == group
    except ProcessLookupError:
        return False


def children(pid):
    try:
        return {int(value) for value in Path(f"/proc/{pid}/task/{pid}/children").read_text().split()
                if in_group(int(value), pid)}
    except FileNotFoundError:
        return set()


def residues(own):
    prefixes = tuple(prefix for pid in own for prefix in (f"sem.cl870-{pid}-", f"torch_{pid}_"))
    return sorted(name for name in os.listdir("/dev/shm") if name.startswith(prefixes))


def disk_io(own, previous):
    stats = Path("/proc/diskstats").read_text().splitlines()
    device = Path("/home/thsxw/cl722_supp06_20261129/products").stat().st_dev
    major_minor = [str(os.major(device)), str(os.minor(device))]
    selected = next(line.split() for line in stats if line.split()[:2] == major_minor)
    sectors = {"read_bytes": int(selected[5]) * 512, "write_bytes": int(selected[9]) * 512}
    current = {}
    unavailable = 0
    for directory in Path("/proc").iterdir():
        if not directory.name.isdigit():
            continue
        try:
            values = dict(line.split(": ", 1) for line in (directory / "io").read_text().splitlines())
            start_id = (directory / "stat").read_text().rpartition(") ")[2].split()[19]
            current[(directory.name, start_id)] = (int(values["read_bytes"]), int(values["write_bytes"]))
        except (OSError, IndexError, KeyError):
            unavailable += 1
    increments = {"other_read_bytes": 0, "other_write_bytes": 0, "own_read_bytes": 0, "own_write_bytes": 0}
    for key in current.keys() & previous.keys():
        group = "own" if int(key[0]) in own else "other"
        for index, direction in enumerate(("read", "write")):
            increments[f"{group}_{direction}_bytes"] += max(0, current[key][index] - previous[key][index])
    return {"device": selected[2], "device_bytes": sectors, "visible_process_delta": increments,
            "unreadable_or_exited_processes": unavailable, "tracked_live_processes": len(current)}, current


def execute(mode, uuid):
    device = next(card for card in inventory() if card["uuid"] == uuid)
    before = apps(uuid, set())
    event("PHASE_PRE", mode=mode, gpu=device, apps=before, required_free_mib=HEADROOM)
    if device["free_mib"] < HEADROOM:
        raise ValueError("241 selected GPU headroom too low")
    base = os.environ.copy()
    base.update(CUDA_VISIBLE_DEVICES=uuid, CUDA_DEVICE_ORDER="PCI_BUS_ID", CUDA_CACHE_DISABLE="1",
                PYTORCH_CUDA_ALLOC_CONF="expandable_segments:True", OMP_NUM_THREADS="1",
                OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1", MPLBACKEND="Agg", WANDB_MODE="disabled")
    for key in ("TMPDIR", "TMP", "TEMP"):
        base[key] = str(ROOT / "tmp")
    for key in ("XDG_CACHE_HOME", "XDG_CONFIG_HOME", "XDG_DATA_HOME", "MPLCONFIGDIR", "WANDB_DIR",
                "CUDA_CACHE_PATH", "TORCH_EXTENSIONS_DIR"):
        base[key] = str(ROOT / "cache")
    start = time.monotonic()
    base["CL870_DEADLINE"] = str(start + 1800)
    command = [str(PYTHON), "-I", "-B", "operator_fixture.py"] if mode == "operator" else [
        str(PYTHON), "-I", "-B", "run_241_recovered_full.py", mode]
    event("PHASE_LAUNCH", mode=mode, argv=command, cwd=str(ROOT), nice=os.nice(0))
    child = subprocess.Popen(command, cwd=ROOT, env=base, stdin=subprocess.DEVNULL, start_new_session=True)
    tracked = {child.pid}
    previous_io = {}
    next_sample = start
    samples = 0
    seen = False
    try:
        while child.poll() is None:
            tracked.update(children(child.pid))
            now = time.monotonic()
            if now >= next_sample and mode != "operator":
                device = next(card for card in inventory() if card["uuid"] == uuid)
                jobs = apps(uuid, tracked)
                seen |= any(item["own"] for item in jobs)
                details = {}
                if mode == "supply":
                    details, previous_io = disk_io(tracked, previous_io)
                event("TELEMETRY", mode=mode, since_start=now - start, gpu=device, apps=jobs,
                      disk=details, sample=samples)
                samples += 1
                next_sample = start + samples * PERIOD
            if now - start > (1810 if mode == "supply" else 240):
                raise TimeoutError("Foreground phase exceeded its shutdown allowance")
            time.sleep(0.25)
    finally:
        if child.poll() is None and in_group(child.pid, child.pid):
            os.killpg(child.pid, signal.SIGTERM)
            try:
                child.wait(5)
            except subprocess.TimeoutExpired:
                os.killpg(child.pid, signal.SIGKILL)
        rc = child.wait()
        remaining = sorted(pid for pid in tracked if in_group(pid, child.pid))
        leaked = residues(tracked)
        after = apps(uuid, tracked)
        event("PHASE_POST", mode=mode, elapsed_s=time.monotonic() - start, pid=child.pid, pids=sorted(tracked),
              remaining=remaining, shm=leaked, apps=after, child_exit=rc, seen_gpu=seen, samples=samples)
    if rc or remaining or leaked or any(item["own"] for item in after):
        raise RuntimeError("Foreground phase failed its exit or cleanup check")


def main():
    if Path.cwd() != ROOT or os.nice(0) != 19:
        raise ValueError("Task root or nice level differs")
    contract = json.loads((ROOT / "frozen.json").read_text())
    for name, digest in contract["run_files"].items():
        if hashlib.sha256((ROOT / name).read_bytes()).hexdigest() != digest:
            raise ValueError(f"Frozen script differs: {name}")
    candidates = [gpu for gpu in inventory() if gpu["index"] == 0 and gpu["name"] == "NVIDIA GeForce RTX 5090"
                  and gpu["capability"] == "12.0" and gpu["free_mib"] >= HEADROOM]
    if not candidates:
        raise ValueError("No 5090 meets the available-memory floor")
    selected = min(candidates, key=lambda row: (row["utilization_pct"], -row["free_mib"], row["index"]))
    event("CHOSEN", gpu=selected, required_free_mib=HEADROOM, phases=["operator", "compute", "supply"])
    for phase in ("operator", "compute", "supply"):
        execute(phase, selected["uuid"])
    event("COMPLETE", uuid=selected["uuid"])


if __name__ == "__main__":
    main()
