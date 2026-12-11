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
exec /usr/bin/timeout 40s python3 -I -B -S - <<'CL417_R6_EXIT_PY'
import hashlib
import json
import os
from pathlib import Path
import stat

root = Path("/home/thsxw/cl417_exposure/ab_shadow/cl417-ab-rehearsal-20261125-exit-r6")
python = "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python"
lock_sha = "00c948904c9b3215591bb37a0ff04c91e01eb1f5e5cf3033ea314747eb83ff82"
approval_sha = "e1856962aa97b83e7a82504c9aaf0636675abbf60933ccdd12c8a4a380aa76ef"
ready_sha = "e01381952e1d9429e5fa7e853834d993e4678c12d21fb3aa2b8a59b6e4f52b0f"
boot = "f109deb2-a488-4e80-afaa-480cf6c65d59"


def checked(name, expected=None):
    path = root / name
    item = path.lstat()
    assert path.resolve(strict=True) == path and stat.S_ISREG(item.st_mode) and item.st_uid == 1000090
    assert item.st_nlink == 1 and item.st_size <= 262144
    raw = path.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    assert expected is None or digest == expected, name
    return raw, digest


assert root.resolve(strict=True) == root and root.stat().st_uid == 1000090
assert Path("/proc/sys/kernel/random/boot_id").read_text().strip() == boot
checked("control/site_lock.json", lock_sha)
checked("control/approval.json", approval_sha)
checked("records/controller_ready.json", ready_sha)
checked("records/attempt_started.json", "c84c4f2b51ff1dc49132dd1eb314d9bc3afcb57e180ee3ee3c8558b01044d82f")
role = "control/host_evidence.py"
checked(role, "56fea8c1cf50e849ac785781f884fba27eef87fbaf2887cdb7cd83ca6b9487d3")
raw, exit_sha = checked("records/exit_births.json")
terminal = json.loads(checked("records/controller_terminal.json")[0])
assert terminal["attempt_id"] == root.name and terminal["attempt_handoff"] is True
record = json.loads(raw)
assert (record["attempt_id"], record["lock_sha256"], record["approval_sha256"], record["ready_sha256"]) == (
    root.name, lock_sha, approval_sha, ready_sha)
actual = {(value["pid"], value["ticks"]) for value in record["births"].values()}
assert {(3704140, 591403718), (3789544, 591444185), (3789723, 591444231)} <= actual

for pid, ticks in ((3704135, 591403680), (3704138, 591403713), (3704140, 591403718),
                   (3789544, 591444185), (3789723, 591444231)):
    try:
        seen = int((Path("/proc") / str(pid) / "stat").read_text().rsplit(") ", 1)[1].split()[19])
    except FileNotFoundError:
        seen = None
    assert seen != ticks, (pid, ticks)

print(json.dumps({"event": "R6_EXIT_BOUND", "scope_terminal": terminal, "exit_births_sha256": exit_sha,
                  "bound_roles": sorted(record["births"])}, sort_keys=True), flush=True)
os.execv(python, [python, "-I", "-B", "-S", str(root / role), "independent-readback", str(root),
                  "--lock-sha256", lock_sha, "--approval-sha256", approval_sha, "--receipt-sha256", exit_sha,
                  "--query-seconds", "30"])
CL417_R6_EXIT_PY
