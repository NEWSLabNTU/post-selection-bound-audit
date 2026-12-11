#!/usr/bin/env bash
set -euo pipefail
nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.free --format=csv,noheader,nounits
src=/home/thsxw/cl799_train_cache_20261130_01
job=/home/thsxw/cl826_pc_train_scoring_20261201_02
py=/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
date --iso-8601=seconds
sha256sum -- "$src/training_route.h5" "$src/cache/HEADER.json" "$src/cache/WINDOWS.jsonl" "$src/cache.pass.json"
stat --format='%n %s' -- "$src/training_route.h5"
df --output=target,avail -B1 -- "$src"
awk '/^MemAvailable:/ {print}' /proc/meminfo
nproc
if test -e "$job" || test -L "$job"; then printf 'CL826_ROOT OCCUPIED %s\n' "$job"; else printf 'CL826_ROOT ABSENT %s\n' "$job"; fi
"$py" -I -B - "$src/training_route.h5" <<'PY'
import collections
import json
import sys
import h5py
import numpy
links = collections.Counter()
with h5py.File(sys.argv[1], "r") as f:
    for alias in f.keys():
        link = f.get(alias, getlink=True)
        if not isinstance(link, h5py.ExternalLink) or link.path != "/" + alias:
            raise ValueError("not a training route link: " + alias)
        links[link.filename] += 1
print("CL826_ENV", sys.executable, numpy.__version__, h5py.__version__)
print("CL826_ROUTE_LINKS", json.dumps(dict(links), sort_keys=True))
print("CL826_ROUTE_WINDOWS", sum(links.values()))
PY
