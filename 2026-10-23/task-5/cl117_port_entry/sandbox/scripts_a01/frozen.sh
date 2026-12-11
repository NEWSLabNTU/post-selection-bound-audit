#!/usr/bin/env bash
# CL117 sandbox, attempt a01: frozen inputs
set -u
export LC_ALL=C
DEV=/mnt/evo/thsxw/cl117_dev
D=$DEV/code/rev11_a01
P=$DEV/payload/p_seg_241_a01.json
PSHA=cd2753b0810dde3d4e3ab02960bf2a4fc60c5c12be0f30550c492c25317884d0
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
