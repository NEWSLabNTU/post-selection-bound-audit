#!/usr/bin/env bash
# CL123 sandbox on 139: route imports and environment table
set -u
export LC_ALL=C
SBX=/mnt/wd/thsxw/cl123_sbx
D=$SBX/code_rev11
T=$SBX/tools
PY=/mnt/wd/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
echo "=== gpu (checked first)"; nvidia-smi 2>&1 | head -30
nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.used --format=csv 2>&1; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv 2>&1
echo "=== host"; hostname; date -Is
echo "=== df"; df -B1 /mnt/wd
AVAIL=$(df -B1 --output=avail /mnt/wd | tail -1 | tr -d ' ')
echo "avail=$AVAIL"
if [ ! -d "$SBX" ]; then echo "STOP: $SBX missing"; echo "=== end"; exit 3; fi
echo "=== envcheck (target interpreter, normal site, PYTHONPATH as the launcher sets it; writes nothing)"
cd "$SBX" && env -u PYTHONPATH PYTHONPATH=/mnt/wd/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/wd/thsxw/unitraj_av2_v1/repos/ScenarioNet "$PY" -B "$D/seg_tool.py" envcheck "$SBX/payload/p_s1_139.json" c0429c7cc849036bb51a0d55a856fdd08e925d7c4c192d64353067b799972fe4 < /dev/null 2>&1 | tail -c 60000
echo "envcheck_rc=${PIPESTATUS[0]}"
echo "=== PYTHONPATH components exist"; ls -d /mnt/wd/thsxw/unitraj_av2_v1/repos/MetaDrive /mnt/wd/thsxw/unitraj_av2_v1/repos/ScenarioNet
echo "=== end"
