#!/usr/bin/env bash
set -euo pipefail
nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.free --format=csv,noheader,nounits
src=/home/thsxw/cl417_exposure/cl799_train_20261130_01
job=/home/thsxw/cl417_exposure/cl826_pc_train_scoring_20261201_02
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
date --iso-8601=seconds
sha256sum -- "$src/windows.csv" "$src/cache/HEADER.json" "$src/cache/WINDOWS.jsonl" \
  "$src/M_X/ledger/HEADER.json" "$src/M_X/ledger/LEDGER.jsonl" \
  "$src/M_Y/ledger/HEADER.json" "$src/M_Y/ledger/LEDGER.jsonl"
stat --format='%n %s' -- "$src/ledgers.pass.json" "$src/M_X/ledger/LEDGER.jsonl" "$src/M_Y/ledger/LEDGER.jsonl"
du -sb -- "$src/M_X/ledger/w" "$src/M_Y/ledger/w"
df --output=target,avail -B1 -- "$src"
awk '/^MemAvailable:/ {print}' /proc/meminfo
nproc
if test -e "$job" || test -L "$job"; then printf 'CL826_ROOT OCCUPIED %s\n' "$job"; else printf 'CL826_ROOT ABSENT %s\n' "$job"; fi
"$py" -I -B -c 'import sys,numpy,h5py; print("CL826_ENV",sys.executable,numpy.__version__,h5py.__version__)'
