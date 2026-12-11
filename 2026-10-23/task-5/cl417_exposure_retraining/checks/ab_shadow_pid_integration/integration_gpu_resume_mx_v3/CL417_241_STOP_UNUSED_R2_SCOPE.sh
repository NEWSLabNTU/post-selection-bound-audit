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
exec /usr/bin/timeout 20s python3 -I -B -S - <<'CL417_R2_STOP_PY'
import hashlib
import json
import os
from pathlib import Path
import stat

root = Path("/home/thsxw/cl417_exposure/ab_shadow/cl417-ab-rehearsal-20261125-exit-r2")
python = "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python"
supervisor = root / "control/supervise_private_scope.py"
prep_sha = "5f67671d727f3d030f3d8c5246a8d142ddee29863a0637531bd15fca8e386756"
ready = root / "records/controller_ready.json"
assert root.resolve(strict=True) == root and root.stat().st_uid == 1000090
assert Path("/proc/sys/kernel/random/boot_id").read_text().strip() == "f109deb2-a488-4e80-afaa-480cf6c65d59"

for path, want in ((root / "control/prepare_scope.json", prep_sha),
                   (supervisor, "34abf25ab01685b8392a71cf0dd136a56e35f7b123b3699d2edc7bf06a9f812b"),
                   (ready, "78244d80b4c1197b474741d37ac3b00d07cc0e7d1270d6f0a602177a8eb2ffd4")):
    item = path.lstat()
    assert path.resolve(strict=True) == path and stat.S_ISREG(item.st_mode) and item.st_uid == 1000090
    assert item.st_nlink == 1 and item.st_size <= 65536 and hashlib.sha256(path.read_bytes()).hexdigest() == want

for relative in ("records/attempt_started.json", "records/controller_terminal.json", "control/launch_hold.json",
                 "control/watcher/release/mx", "mx_shadow/code/job/job.pid"):
    assert not os.path.lexists(root / relative), relative
current = json.loads(ready.read_bytes())
assert current["attempt_id"] == root.name
for pid, ticks in ((2467976, 591198438), (2469336, 591198477), (2469606, 591198485)):
    path = Path(f"/proc/{pid}/stat")
    assert int(path.read_text().rsplit(") ", 1)[1].split()[19]) == ticks
argv = [python, "-I", "-B", "-S", str(supervisor), "request-stop", str(root), "--preparation-sha256", prep_sha]
print(json.dumps({"event": "REQUEST_STOP_UNUSED_R2", "argv": argv}), flush=True)
os.execv(python, argv)
CL417_R2_STOP_PY
