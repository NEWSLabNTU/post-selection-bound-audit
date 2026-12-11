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


assert Path("/proc/sys/kernel/random/boot_id").read_text().strip() == boot_id
assert sha(read(watch / "release/mx")) == "7fab27f5526852d49791ec1f3c3aa0e7d5053e36b572b444ccaa5ab12f1272e8"
assert not os.path.lexists(watch / "release/my")
wp = int(read(watch / "watch.pid").strip())
watcher = process(wp, watch / "watch_241_v5r3.py")
assert watcher and (wp, watcher["ticks"]) == (3927280, 591511026)
state = json.loads(read(watch / "state.json"))
events = jsonlines(read(watch / "watch.log"))
relevant = [row for row in events if row.get("arm") == "mx" or row.get("run_id") == run_identity]
alert = read(watch / "ALERT_mx_held", missing=True)
summary = {"event": "CL417_FORMAL_MX_PROGRESS", "watcher": watcher, "mx_state": state["mx"], "my_state": state["my"],
           "mx_events": relevant, "mx_alert": alert.decode() if alert else None, "my_release_present": False}
if alert or not os.path.lexists(code / "job/job.pid"):
    emit(summary)
    raise SystemExit

jobpid = int(read(code / "job/job.pid").strip())
job = process(jobpid, code / "job_formal_local.py")
terminal = read(code / "job/terminal.json", missing=True)
summary.update(job=job, terminal=json.loads(terminal) if terminal else None)
if job is None:
    emit(summary)
    raise SystemExit
payload = read(code / "job/job_payload.json")
outer = read(code / "job/job.json")
assert sha(payload) == "0222e45b45b7b4171eabe550bd67e3d4eeefb632d48b275071b962ce046d79f4"
assert sha(outer) == "c049bf78e6c1e06098c3c09c46ca762d41f5a5d52c8132d23c4dfda991c54376"
summary["job_payload_sha256"] = sha(payload)
summary["job_outer_sha256"] = sha(outer)
target = json.loads(payload)["gpu_target"]
assert (target["index"], target["bus_id"], target["logical"], target["visible"]) == (1, bdf, 0, "1")
summary["payload_gpu_target"] = target
children = (Path("/proc") / str(jobpid) / "task" / str(jobpid) / "children").read_text().split()
assert len(children) <= 16
entries = [actual for child in children if (actual := process(int(child), code / "train_entry.py")) is not None]
if not entries:
    emit(summary)
    raise SystemExit
assert len(entries) == 1 and entries[0]["ppid"] == job["pid"]
entry = entries[0]
summary["entry"] = entry
entry_path = Path("/proc") / str(entry["pid"])
proc_fields = (entry_path / "stat").read_text().rsplit(") ", 1)[1].split()
summary["bootstrap_proc"] = dict(state=proc_fields[0], user_ticks=int(proc_fields[11]), system_ticks=int(proc_fields[12]))
io_raw = (entry_path / "io").read_text()
summary["bootstrap_proc"]["io"] = {key: int(value) for line in io_raw.splitlines()
                                      for key, value in [line.split(":", 1)]
                                      if key in ("rchar", "syscr", "read_bytes")}
bootstrap = {}
for suffix in ("stdout", "stderr"):
    path = code / "logs" / (run_identity + "." + suffix)
    try:
        info = path.lstat()
    except FileNotFoundError:
        continue
    assert path.resolve(strict=True) == path and info.st_uid == 1000090 and info.st_nlink == 1
    assert stat.S_ISREG(info.st_mode)
    with path.open("rb") as f:
        f.seek(max(0, info.st_size - 4096))
        data = f.read(8192)
    bootstrap[suffix] = {"bytes": info.st_size, "tail_sha256": sha(data),
                         "tail": data.decode("utf-8", errors="replace")}
summary["bootstrap_output"] = bootstrap
nvml = subprocess.run(["/usr/bin/nvidia-smi", "--query-compute-apps=pid,gpu_uuid,used_memory",
                       "--format=csv,noheader,nounits"], check=True, capture_output=True, text=True, timeout=6)
assert not nvml.stderr
exact = [line for line in nvml.stdout.splitlines() if line.split(",", 1)[0].strip() == str(entry["pid"])]
summary["entry_nvml_raw"] = exact
assert all(line.split(",")[1].strip() == uuid for line in exact)
env = (Path("/proc") / str(entry["pid"]) / "environ").read_bytes().split(b"\0")
variables = {item.split(b"=", 1)[0].decode(): item.split(b"=", 1)[1].decode()
             for item in env if b"=" in item and item.split(b"=", 1)[0] in (b"CUDA_VISIBLE_DEVICES", b"CUDA_DEVICE_ORDER")}
assert variables == {"CUDA_VISIBLE_DEVICES": "1", "CUDA_DEVICE_ORDER": "PCI_BUS_ID"}
summary["cuda_env"] = variables
directory = arm / "runtime" / run_identity
starts = [row["run_id"] for row in jsonlines(read(directory / "RUN_LINEAGE.jsonl", 1048576, True))
          if row.get("kind") == "run_start"]
if len(starts) == 1 and re.fullmatch(r"[0-9a-f]{32}", starts[0]):
    store = directory / "runs" / starts[0]
    summary["native_run_id"] = starts[0]
    run = json.loads(read(store / "run_record.json"))
    conf = entry["argv"][entry["argv"].index("--config-sha256") + 1]
    assert run["run_identity"] == run_identity and run["config_file_sha256"] == conf
    summary["config_sha256"] = conf
    native = jsonlines(read(store / "run_events.jsonl", 1048576, True))
    summary["device_and_forward_events"] = [line for line in native if line.get("kind") in
                                           ("gpu_bus_checked", "initial_state_recorded", "initial_state_first_forward")]
    forward = read(store / "initial_state_first_forward.json", 1048576, True)
    if forward:
        rec = json.loads(forward)
        summary["first_forward"] = {k: rec[k] for k in ("position", "at_first_step", "equal_to_batch_start")}
        summary["first_forward"]["sha256"] = sha(forward)
    summary["latest_steps"] = step_tail(store / "step_log_rank0.jsonl")
    for row in summary["device_and_forward_events"]:
        if row["kind"] == "gpu_bus_checked":
            assert (row["device"], row["bus_id"], row["bound_bus_id"]) == (0, bdf, bdf)

assert process(entry["pid"], code / "train_entry.py") == entry
assert process(job["pid"], code / "job_formal_local.py") == job
assert Path("/proc/sys/kernel/random/boot_id").read_text().strip() == boot_id
emit(summary)
CL417_FORMAL_MX_OBSERVE
