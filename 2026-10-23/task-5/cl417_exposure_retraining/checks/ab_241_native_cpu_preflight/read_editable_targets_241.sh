#!/bin/sh
set -eu
nvidia-smi --query-gpu=index,pci.bus_id,uuid --format=csv,noheader -i 1
test "$(hostname -s)" = newslab-server-241
test "$(id -un)" = thsxw
test "$(id -u)" = 1000090
date -Is
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
"$P" -I -B -S - <<'PY'
import json
import os
import stat

prefix = "/mnt/disk1/thsxw/unitraj_av2_v1/repos"
targets = [
    "/mnt/disk1",
    prefix + "/MetaDrive",
    prefix + "/MetaDrive/metadrive",
    prefix + "/MetaDrive/metadrive/__init__.py",
    prefix + "/ScenarioNet",
    prefix + "/ScenarioNet/scenarionet",
    prefix + "/ScenarioNet/scenarionet/__init__.py",
    "/home/thsxw/cl417_exposure/ab_cpu_preflight_241_r2/fixtures",
]
for path in targets:
    result = {"path": path, "canonical": os.path.realpath(path)}
    for label, query in (("lstat", os.lstat), ("stat", os.stat)):
        try:
            info = query(path)
            result[label] = {"mode": stat.filemode(info.st_mode), "uid": info.st_uid}
        except OSError as exc:
            result[label] = {"errno": exc.errno, "reason": exc.strerror}
    print(json.dumps(result, sort_keys=True))
PY
set +e
findmnt -n -M /mnt/disk1 -o SOURCE,FSTYPE,TARGET
printf 'EXACT_DISK1_MOUNT_RC %s\n' "$?"
