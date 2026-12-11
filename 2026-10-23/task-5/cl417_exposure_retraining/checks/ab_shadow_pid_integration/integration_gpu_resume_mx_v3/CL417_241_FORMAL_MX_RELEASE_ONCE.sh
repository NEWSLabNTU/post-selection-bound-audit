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
mx_start = "00000000_04_00.0/cl417-mx-s20261007-v3/start_241.sh"
source_sha = "9b5b5a5a4c3751f9eefc0d03d6dfea362080398f7418a249c090bc683064c3e5"
table_sha = "40faf538eae0d588a9cf0d0cdb32253ee1dc2ef72258a7f566d8e801e598de3c"
mx_sha = "06ecde0dd250890df2f48910a9ce98534f0616edb0d1236d271dbdcc4926356b"
release = f"RELEASE mx cl417-mx-s20261007-v3 {mx_sha}\n".encode()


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
assert not os.path.lexists(root / "release/mx") and not os.path.lexists(root / "release/my")
assert not os.path.lexists(root / "ALERT_mx_held") and not os.path.lexists(home / "mx_r3/code")
read(root / watcher_name, source_sha, readonly=True)
pins = json.loads(read(root / "SCRIPT_SHA256.json", table_sha, readonly=True))
assert pins[mx_start] == mx_sha
read(root / "scripts" / mx_start, mx_sha, 8388608, readonly=True)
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
assert sum(row.get("event") == "gate_ok" and row.get("arm") == "mx" and row.get("gate") == "mx_r2"
           and row.get("state") == "completed_finished" for row in log_rows) == 1
assert state["mx"]["phase"] == "waiting_release" and state["mx"]["release_expected"] == release.decode().strip()
assert state["my"]["phase"] == "waiting_mx_v3"
term = json.loads(read(home / "mx_r2/code/job/terminal.json",
                       "0105fc461562d03a95837f71df551b4d76f235924e429ae989ec363c40e96ebd"))
assert term["state"] == "completed_finished" and term["result"]["terminal_state"] == "finished"
assert birth(pid) == first and boot == Path("/proc/sys/kernel/random/boot_id").read_text().strip()
evidence = {"event": "CL417_FORMAL_WATCHER_WAITING_MX", "boot_id": boot, "watcher": first, "state": state,
            "state_sha256": sha(state_raw), "watch_log_sha256": sha(watch_raw), "watch_source_sha256": source_sha,
            "script_table_sha256": table_sha, "mx_start_sha256": mx_sha,
            "mx_release_sha256": sha(release), "mx_release_line": release.decode(),
            "mx_release_present": False, "my_release_present": False}
expected = {'boot_id': 'f109deb2-a488-4e80-afaa-480cf6c65d59', 'watcher': {'argv': ['python3', '-B', '-I', '/home/thsxw/cl417_exposure/ctl/watch5/watch_241_v5r3.py', '/home/thsxw/cl417_exposure/ctl/watch5'], 'niceness': 0, 'pid': 3927280, 'pid_namespace': 'pid:[4026531836]', 'start_ticks': 591511026, 'uid': 1000090}, 'state_sha256': '629414f5402843460b656590611ccf435e4769f7f35a7272a85006d8cb5fa7d3', 'watch_log_sha256': '87f14aef2f1017742076fad3e991efa870f5f329d3631ff8d322f7ed849785b8', 'mx_release_sha256': '7fab27f5526852d49791ec1f3c3aa0e7d5053e36b572b444ccaa5ab12f1272e8', 'mx_release_line': 'RELEASE mx cl417-mx-s20261007-v3 06ecde0dd250890df2f48910a9ce98534f0616edb0d1236d271dbdcc4926356b\n'}
assert all(evidence[key] == want for key, want in expected.items()), "signed watcher identity or state changed"
assert sha(release) == expected["mx_release_sha256"]
assert birth(pid) == first and not os.path.lexists(root / "release/my")

import ctypes
import tempfile

directory = root / "release"
target = directory / "mx"
fd, staged = tempfile.mkstemp(prefix=".mx-release-v3-", dir=directory)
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
print(json.dumps({"event": "CL417_FORMAL_MX_RELEASE_WRITTEN", "watcher": first,
                  "boot_id": boot, "bytes_sha256": sha(release), "release_line": release.decode(),
                  "my_release_present": os.path.lexists(directory / "my")},
                 sort_keys=True), flush=True)
CL417_FORMAL_WATCHER_PY
