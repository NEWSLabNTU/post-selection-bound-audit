#!/usr/bin/env bash
# CL117 sandbox, attempt a02: route imports and environment table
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
echo "=== envcheck (target interpreter, normal site, PYTHONPATH as the launcher sets it; writes nothing)"
cd "$DEV" && env -u PYTHONPATH PYTHONPATH=/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet "$PY" -B "$D/seg_tool.py" envcheck "$P" "$PSHA" < /dev/null 2>&1 | tail -c 60000
echo "envcheck_rc=${PIPESTATUS[0]}"
echo "=== end"
