#!/bin/bash
set -euo pipefail
export LC_ALL=C
gpu=$(nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.free --format=csv,noheader,nounits -i 1)
printf '%s\n' "$gpu"
case "$gpu" in "1, 00000000:04:00.0, GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581, "*) ;; *) exit 3 ;; esac
test "$(hostname -s)" = newslab-server-241
test "$(id -un)" = thsxw
test "$(id -u)" = 1000090
test "$(nice)" = 0
if pgrep -u 1000090 -f watch_241 > /dev/null; then
    echo 'STOP: same-account watcher conflict'
    exit 3
else
    test "$?" = 1
fi
exec /usr/bin/timeout 45s python3 -I -B -S - <<'CL417_INSTALL_PRECHECK'
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess

home = Path("/home/thsxw")
base = home / "cl417_exposure"
for file in ("ctl", "mx_r2/inputs", "my_r2/inputs"):
    p = base / file
    assert p.resolve(strict=True) == p and p.is_dir() and p.stat().st_uid == 1000090, file
for file in ("ctl/watch5", "mx_r3", "my_r3", "smoke/my_r3_b2", "smoke/my_r3_b3"):
    assert not os.path.lexists(base / file), file
original = base / "mx_r2/code/job/terminal.json"
assert original.resolve(strict=True) == original and original.stat().st_uid == 1000090
raw = original.read_bytes()
assert hashlib.sha256(raw).hexdigest() == "0105fc461562d03a95837f71df551b4d76f235924e429ae989ec363c40e96ebd"
doc = json.loads(raw)
assert doc["state"] == "completed_finished" and doc["result"]["terminal_state"] == "finished"
pid = int((base / "mx_r2/code/job/job.pid").read_bytes().strip())
assert pid == 3011940
folder = Path("/proc") / str(pid)
try:
    original_argv = (folder / "cmdline").read_bytes().split(b"\0") if folder.stat().st_uid == 1000090 else []
except FileNotFoundError:
    original_argv = []
assert os.fsencode(base / "mx_r2/code/job_formal_local.py") not in original_argv
assert os.fsencode(base / "mx_r2/code/train_entry.py") not in original_argv
du = subprocess.run(["/usr/bin/du", "-s", "-B1", "--apparent-size", str(base / "mx_r2/inputs"),
                     str(base / "my_r2/inputs")], check=True, capture_output=True, text=True, timeout=35)
lines = du.stdout.splitlines()
assert len(lines) == 2
needed = sum(int(line.split("\t")[0]) for line in lines)
available = shutil.disk_usage(home).free
after = available - needed - 2 * 4294967296
assert after >= 150000000000
print(json.dumps({"event": "CL417_FORMAL_INSTALL_PREFLIGHT", "state": "PASS", "niceness": 0,
                  "source_paths": ["mx_r2/inputs", "my_r2/inputs"], "input_bytes": needed,
                  "available_bytes": available, "after_bound_inputs_and_reservations_bytes": after,
                  "existing_watcher_conflict": False, "fresh_targets": True,
                  "v2_recorded_pid_state": "NO_BOUND_V2_INCARNATION",
                  "v2_terminal": [doc["state"], doc["result"]["terminal_state"]]}, sort_keys=True), flush=True)
CL417_INSTALL_PRECHECK
