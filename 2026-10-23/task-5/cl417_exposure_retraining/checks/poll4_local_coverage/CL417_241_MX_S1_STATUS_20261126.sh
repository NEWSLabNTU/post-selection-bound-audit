nvidia-smi --query-gpu=index,pci.bus_id,uuid --format=csv,noheader -i 1 </dev/null || exit "$?"
test "$(hostname -s)" = newslab-server-241 || exit 3
test "$(id -u)" = 1000090 || exit 3
printf '%s\n' 'BEGIN MX_STATUS'
(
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
hold = read(watch / "ALERT_mx_held", maximum=16384, missing=True)
events = jsonlines(read(watch / "watch.log", maximum=2097152, missing=True))
mx_events = [row for row in events if row.get("arm") == "mx" or row.get("run_id") == run_identity]
watch_end = [{"event": "watch_end", "t": row.get("t")} for row in events if row.get("event") == "watch_end"]
assert Path("/proc/sys/kernel/random/boot_id").read_text().strip() == boot_id
emit({"first": first, "second": second, "boot_id": boot_id, "native_run_id": store.name,
      "terminal": term.get("state"), "terminal_result": (term.get("result") or {}).get("terminal_state"),
      "mx_phase": state["mx"].get("phase"), "mx_why": state["mx"].get("why"),
      "mx_hold": hold is not None, "mx_alert": hold.decode() if hold is not None else None,
      "mx_event_tail": mx_events[-6:], "watch_end": watch_end[-1:]})
CL417_FORMAL_MX_OBSERVE
)
rc=$?
printf '%s\n' 'END MX_STATUS rc='"$rc"
test "$rc" -eq 0 || result=1
printf '%s\n' 'BEGIN MX_CHECKPOINTS'
(
nvidia-smi --query-gpu=index --format=csv,noheader -i 1
set -eu
test "$(hostname -s)" = newslab-server-241
test "$(id -un)" = thsxw
exec /usr/bin/timeout 25s python3 -I -B -S - <<'PY'
from pathlib import Path
import os, json, time, stat
root = Path('/home/thsxw/cl417_exposure/mx_r3/runtime/cl417-mx-s20261007-v3')
p = root / 'RUN_LINEAGE.jsonl'
assert p.resolve(strict=True) == p
with p.open('rb') as f:
    st = os.fstat(f.fileno())
    assert st.st_uid == os.getuid() and stat.S_ISREG(st.st_mode) and st.st_size < 4*1024*1024
    raw = f.read(st.st_size)
rows = [json.loads(line) for line in raw.splitlines(keepends=True) if line.endswith(b'\n')]
assert [r['run_id'] for r in rows if r.get('kind')=='run_start'] == ['a93dde243a8a4fddbdc3ff9f5bb9387b']
records = []
for r in rows:
    if r.get('kind') == 'checkpoint_complete':
        path = Path(r['checkpoint_path'])
        if root not in path.parents:
            exists = None
        else:
            exists = path.is_file() if path.resolve() == path else None
        records.append([r['epoch'], r.get('global_step'), exists, bool(r.get('checkpoint_sha256'))])
print(json.dumps(dict(asof=time.strftime('%Y-%m-%dT%H:%M:%S%z'), epochs_step_exists_digest=records, partial_tail=not raw.endswith(b'\n'))))
PY
)
rc=$?
printf '%s\n' 'END MX_CHECKPOINTS rc='"$rc"
test "$rc" -eq 0 || result=1
printf '%s\n' 'BEGIN S1_STATUS'
(
nvidia-smi --query-gpu=pci.bus_id,uuid --format=csv,noheader -i 1 </dev/null || exit "$?"
set -eu
gpu="$(nvidia-smi --query-gpu=pci.bus_id,uuid --format=csv,noheader -i 1 </dev/null)"
test "$gpu" = '00000000:04:00.0, GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581'
test "$(id -un)" = thsxw
exec python3 -I -B -S - <<'CL417_S1_DIRECT'
from datetime import datetime, timezone, timedelta
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import socket
import stat

ROOT = Path("/home/thsxw/cl417_exposure/s1_v3v2_live_20261125_3022")
MANIFEST_SHA = "6cac2e139420adceb11e2365ec86b88c7acacc106d6137f601131a85ec549d89"
STREAMS = {"stdout.txt": ("comparator", "stdout"), "stderr.txt": ("comparator", "stderr"),
           "judge_stdout.txt": ("judge", "stdout"), "judge_stderr.txt": ("judge", "stderr")}


def check(ok, message):
    if not ok:
        raise RuntimeError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read(path, optional=False, limit=2 * 1024**2):
    try:
        descriptor = os.open(path, os.O_RDONLY | os.O_NOFOLLOW)
    except FileNotFoundError:
        if optional:
            return None
        raise
    with os.fdopen(descriptor, "rb") as stream:
        check(stat.S_ISREG(os.fstat(stream.fileno()).st_mode), f"nonregular file: {path}")
        data = stream.read(limit + 1)
        check(len(data) <= limit, f"read bound exceeded: {path}")
    return data


def optional_json(path):
    data = read(path, optional=True)
    return json.loads(data) if data is not None else None


def process(pid):
    try:
        proc = Path("/proc") / str(pid)
        fields = (proc / "stat").read_text().rsplit(")", 1)[1].split()
        if fields[0] in {"Z", "X"}:
            return None
        return {"pid": pid, "birth_ticks": int(fields[19]), "sid": int(fields[3]),
                "uid": proc.stat().st_uid,
                "argv": (proc / "cmdline").read_bytes().decode().rstrip("\0").split("\0")}
    except (FileNotFoundError, ProcessLookupError):
        return None


def held_lock(root, state):
    if not state:
        return None
    with (root / "owner.lock").open("rb") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_SH | fcntl.LOCK_NB)
        except BlockingIOError:
            return True
        fcntl.flock(lock, fcntl.LOCK_UN)
        return False


def read_receipt(root, location, owner, config):
    path = Path(location)
    check(path.parent == root / "records" and re.fullmatch(r"after_\d{3}", path.name)
          and path.resolve() == path, f"unexpected receipt path: {path}")
    raw_receipt = read(path / "receipt.json")
    receipt = json.loads(raw_receipt)
    check(receipt["owner"] == owner and receipt["manifest_sha256"] == MANIFEST_SHA
          and receipt["run_ids"] == {k: v["id"] for k, v in config["runs"].items()},
          f"unbound receipt: {path}")
    hashes = {"receipt.json": sha(raw_receipt)}
    evidence = {}
    for name, (stage, stream) in STREAMS.items():
        raw = read(path / name)
        hashes[name] = sha(raw)
        check(hashes[name] == receipt[stage][stream + "_sha256"], f"stream digest differs: {path / name}")
        if name == "stdout.txt":
            lines = raw.decode().splitlines()
            evidence["stdout_head_tail"] = [line for line in lines if
                                            line.startswith(("R_BEGIN ", "B_PAIR|", "R_END|"))]
        if name == "judge_stdout.txt":
            lines = raw.decode().splitlines()
            evidence["judge_summaries"] = [line for line in lines if line.startswith(("SUMMARY ", "JUDGE "))]
    output = {key: receipt[key] for key in ("previous_verified_epoch", "target_epochs",
              "trigger_publications", "run_ids", "comparator", "judge", "saved_at")}
    output["verdict"] = {key: val for key, val in receipt["verdict"].items() if key != "checkpoint_sha256"}
    return {"path": location, "sha256": hashes, "receipt": output, **evidence}


def inspect(root):
    check(root.resolve() == root and root.is_dir(), "unexpected path for control directory")
    manifest = read(root / "MANIFEST.json")
    check(sha(manifest) == MANIFEST_SHA, "manifest differs")
    config = json.loads(manifest)
    check(config["root"] == str(root), "root differs from manifest")
    observed = {"host": socket.gethostname(), "uid": os.getuid(),
                "boot_id": Path("/proc/sys/kernel/random/boot_id").read_text().strip()}
    check(observed == config["host_identity"], "host or boot differs")
    pins = {name: sha(read(root / name)) for name in config["files"]}
    check(pins == config["files"], "installed pins differ")
    state = optional_json(root / "state.json")
    act = optional_json(root / "ACTIVATION.json")
    spawn = optional_json(root / "SPAWN.json")
    owner = state["owner"] if state else None
    from_state = {k: v for k, v in owner.items() if k != "boot_id"} if owner else None
    tagged = from_state or (spawn["process"] if spawn else None)
    live = process(tagged["pid"]) if tagged else None
    matches = bool(owner and act and spawn and live == from_state == spawn["process"]
                   and live["pid"] == live["sid"] and live["uid"] == observed["uid"]
                   and owner["boot_id"] == observed["boot_id"] and live["argv"] == act["argv"]
                   and act["manifest_sha256"] == spawn["manifest_sha256"] == state["manifest_sha256"] == MANIFEST_SHA)
    receipts = {}
    if state:
        for key in ("first_receipt", "last_receipt"):
            if state.get(key) not in (None, *receipts):
                receipts[state[key]] = read_receipt(root, state[key], owner, config)
    log = read(root / "observer.log", optional=True)
    return {"root": str(root), "site": observed, "pins": pins, "manifest_sha256": MANIFEST_SHA,
            "observed_at": datetime.now(timezone(timedelta(hours=8))).isoformat(timespec="seconds"),
            "activation": act, "spawn": spawn, "state": state, "owner_readback": live,
            "owner_matches": matches, "lock_held": held_lock(root, state), "receipts": receipts,
            "observer_log_tail": log.decode(errors="replace").splitlines()[-10:] if log is not None else None}


if __name__ == "__main__":
    print("S1_DIRECT " + json.dumps(inspect(ROOT), sort_keys=True), flush=True)
CL417_S1_DIRECT
)
rc=$?
printf '%s\n' 'END S1_STATUS rc='"$rc"
test "$rc" -eq 0 || result=1
exit "${result:-0}"
