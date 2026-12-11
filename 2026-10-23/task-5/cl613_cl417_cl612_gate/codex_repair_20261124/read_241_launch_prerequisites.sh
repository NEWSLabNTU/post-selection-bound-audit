#!/bin/bash
set -eu
export LC_ALL=C
gpu=$(nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.free --format=csv,noheader,nounits -i 1)
printf '%s\n' "$gpu"
case "$gpu" in "1, 00000000:04:00.0, GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581, "*) ;; *) exit 3 ;; esac
test "$(hostname -s)" = newslab-server-241
test "$(id -un)" = thsxw
test "$(id -u)" = 1000090
python3 -I -B -S - <<'PY'
import os, stat
from pathlib import Path
for path in ("/usr/bin/bwrap", "/usr/bin/nsenter", "/usr/bin/unshare", "/bin", "/sbin", "/lib", "/lib64",
             "/etc/ld.so.cache", "/dev/nvidiactl", "/dev/nvidia-uvm", "/dev/nvidia1",
             "/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive", "/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet",
             "/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch",
             "/home/thsxw/cl417_exposure/ctl/watch5", "/home/thsxw/cl417_exposure/mx_r3",
             "/home/thsxw/cl417_exposure/my_r3", "/home/thsxw/cl417_exposure/smoke/my_r3_b2",
             "/home/thsxw/cl417_exposure/smoke/my_r3_b3"):
    try:
        s = os.lstat(path)
        print(path, stat.filemode(s.st_mode), s.st_uid, os.readlink(path) if stat.S_ISLNK(s.st_mode) else "")
    except FileNotFoundError:
        print(path, "ABSENT")
PY
