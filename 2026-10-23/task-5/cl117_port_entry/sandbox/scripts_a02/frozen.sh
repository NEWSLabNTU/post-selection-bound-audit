#!/usr/bin/env bash
# CL117 sandbox, attempt a02: frozen inputs
set -u
export LC_ALL=C
DEV=/mnt/evo/thsxw/cl117_dev
D=$DEV/code/rev11_a02
P=$DEV/payload/p_seg_241_a02.json
PSHA=07bdcb18e032b7519162db83eb7565138d5a26c74e93b7210efdf271654b05bf
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
echo "=== gpu (checked first)"; nvidia-smi 2>&1 | head -40
echo "=== df"; df -B1 /mnt/evo
AVAIL=$(df -B1 --output=avail /mnt/evo | tail -1 | tr -d ' ')
echo "avail=$AVAIL"
if [ "$AVAIL" -lt 50000000000 ]; then echo "STOP: /mnt/evo available below 50 GB, no new content"; echo "=== end"; exit 3; fi
echo "=== frozen"
"$PY" -B -I -S "$D/seg_tool.py" frozen "$P" "$PSHA" < /dev/null
echo "frozen_rc=$?"
ls -la "$D/frozen"; (cd "$D/frozen" && sha256sum *)
echo "=== end"
