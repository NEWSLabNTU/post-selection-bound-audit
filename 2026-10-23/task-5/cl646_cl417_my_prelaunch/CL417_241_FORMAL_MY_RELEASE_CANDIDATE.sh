#!/bin/bash
set -euo pipefail
export LC_ALL=C
gpu=$(nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.free --format=csv,noheader,nounits -i 1)
printf '%s\n' "$gpu"
case "$gpu" in "1, 00000000:04:00.0, GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581, "*) ;; *) exit 3 ;; esac
test "$(hostname -s)" = newslab-server-241
test "$(id -un)" = thsxw
test "$(id -u)" = 1000090
exec /usr/bin/timeout 25s python3 -I -B -S - <<'CL417_FORMAL_WATCHER_PY'
import hashlib
import json
import os
from pathlib import Path
import re
import stat

root = Path("/home/thsxw/cl417_exposure/ctl/watch5")
home = Path("/home/thsxw/cl417_exposure")
uid = 1000090
watcher_name = "watch_241_v5r3.py"
my_ids = ("cl417-my-smokeb2-s20261007-v3", "cl417-my-smokeb3-s20261007-v3", "cl417-my-s20261007-v3")
source_sha = "9b5b5a5a4c3751f9eefc0d03d6dfea362080398f7418a249c090bc683064c3e5"
table_sha = "40faf538eae0d588a9cf0d0cdb32253ee1dc2ef72258a7f566d8e801e598de3c"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def read(path, digest=None, maximum=1048576, readonly=False):
    entry = path.lstat()
    assert (path.resolve(strict=True) == path and entry.st_uid == uid and stat.S_ISREG(entry.st_mode)
            and entry.st_nlink == 1 and entry.st_size <= maximum), str(path)
    assert not readonly or not entry.st_mode & 0o222, str(path)
    raw = path.read_bytes()
    assert digest is None or sha(raw) == digest, str(path)
    return raw


def birth(pid):
    path = Path("/proc") / str(pid)
    assert path.stat().st_uid == uid, "watcher proc owner"
    fields = (path / "stat").read_text().rsplit(") ", 1)[1].split()
    argv = (path / "cmdline").read_bytes().decode().rstrip("\0").split("\0")
    assert argv == ["python3", "-B", "-I", str(root / watcher_name), str(root)], "watcher argv differs"
    assert fields[16] == "0", "watcher nice differs"
    pid_view = os.readlink(path / "ns/pid")
    assert pid_view == os.readlink("/proc/self/ns/pid"), "watcher PID view differs"
    return {"pid": pid, "start_ticks": int(fields[19]), "uid": uid, "niceness": 0, "argv": argv,
            "pid_namespace": pid_view}


assert root.resolve(strict=True) == root and root.stat().st_uid == uid
assert (root / "release").resolve(strict=True) == root / "release" and (root / "release").stat().st_uid == uid
read(root / "release/mx", "7fab27f5526852d49791ec1f3c3aa0e7d5053e36b572b444ccaa5ab12f1272e8")
assert not os.path.lexists(root / "release/my")
for relative in ("my_r3/code", "my_r3/runtime", "smoke/my_r3_b2", "smoke/my_r3_b3"):
    assert not os.path.lexists(home / relative), relative
for alert in ("ALERT_mx_held", "ALERT_my_held"):
    assert not os.path.lexists(root / alert), alert
read(root / watcher_name, source_sha, readonly=True)
pins = json.loads(read(root / "SCRIPT_SHA256.json", table_sha, readonly=True))
parts = ["RELEASE", "my"]
for run_id in my_ids:
    start = f"00000000_04_00.0/{run_id}/start_241.sh"
    digest = pins[start]
    assert re.fullmatch(r"[0-9a-f]{64}", digest), start
    read(root / "scripts" / start, digest, 8388608, readonly=True)
    parts.extend((run_id, digest))
release = (" ".join(parts) + "\n").encode()
pid_text = read(root / "watch.pid", maximum=64).strip()
assert re.fullmatch(rb"[1-9][0-9]*", pid_text)
pid = int(pid_text)
first = birth(pid)
boot = Path("/proc/sys/kernel/random/boot_id").read_text().strip()
state_raw = read(root / "state.json", maximum=32768)
state = json.loads(state_raw)
watch_raw = read(root / "watch.log")
log_rows = [json.loads(line) for line in watch_raw.splitlines() if line]
assert sum(row.get("event") == "watch_start" and row.get("pid") == pid
           and row.get("version") == "v5r3" for row in log_rows) == 1
assert sum(row.get("event") == "gate_ok" and row.get("arm") == "my" and row.get("gate") == "mx_r3"
           and row.get("state") == "completed_finished" for row in log_rows) == 1
assert state["mx"]["phase"] == "launched"
assert state["my"]["phase"] == "waiting_release" and state["my"]["release_expected"] == release.decode().strip()
term = json.loads(read(home / "mx_r3/code/job/terminal.json",
                       "93ff114e4ec731db44c1f4c8ae07762eb1945202e931aa1c222d23096f85ffd0"))
assert term["state"] == "completed_finished" and term["result"]["terminal_state"] == "finished"
assert birth(pid) == first and boot == Path("/proc/sys/kernel/random/boot_id").read_text().strip()
assert boot == "f109deb2-a488-4e80-afaa-480cf6c65d59"
assert (pid, first["start_ticks"]) == (3927280, 591511026)
assert birth(pid) == first and read(root / "state.json", maximum=32768) == state_raw
assert not os.path.lexists(root / "release/my")

import ctypes
import tempfile

directory = root / "release"
target = directory / "my"
fd, staged = tempfile.mkstemp(prefix=".my-release-v3-", dir=directory)
with os.fdopen(fd, "wb") as stream:
    stream.write(release)
    stream.flush()
    os.fsync(stream.fileno())
rename = ctypes.CDLL(None, use_errno=True).renameat2
rename.argtypes = (ctypes.c_int, ctypes.c_char_p, ctypes.c_int, ctypes.c_char_p, ctypes.c_uint)
if rename(-100, os.fsencode(staged), -100, os.fsencode(target), 1):
    raise OSError(ctypes.get_errno(), "exclusive publication refused; preserve staged evidence")
dfd = os.open(directory, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
try:
    os.fsync(dfd)
finally:
    os.close(dfd)
assert read(target) == release
print(json.dumps({"event": "CL417_FORMAL_MY_RELEASE_WRITTEN", "watcher": first,
                  "boot_id": boot, "bytes_sha256": sha(release), "release_line": release.decode(),
                  "my_release_present": True},
                 sort_keys=True), flush=True)
CL417_FORMAL_WATCHER_PY
