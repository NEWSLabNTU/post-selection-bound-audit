#!/usr/bin/env bash
# CL123 sandbox on 139: S4/S5 configs through rev11 entry_config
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
if [ "$AVAIL" -lt 150000000000 ]; then echo "STOP: /mnt/wd available below 150,000,000,000 B, no new content"; echo "=== end"; exit 3; fi
echo "=== run configs through the unchanged rev11 entry_config (seg_tool config); S4/S5 are expected to be refused by check_seed"
cd "$SBX" || exit 3
echo "--- s4"
"$PY" -B -I -S "$D/seg_tool.py" config "$SBX/payload/p_s4_139.json" 12e7bf7dfe975f552b40b19081b942bffdf8ca22f52eab98456858f1d94e0e6e 0 < /dev/null 2>&1 | tail -12
echo "config_s4_rc=${PIPESTATUS[0]}"
echo "--- s5"
"$PY" -B -I -S "$D/seg_tool.py" config "$SBX/payload/p_s5_139.json" 98affb163cac4ba65dde894d6bf00b748b8a1cd8563d713262dcaf8d182a30a4 0 < /dev/null 2>&1 | tail -12
echo "config_s5_rc=${PIPESTATUS[0]}"
ls -la "$D/configs"
echo "=== end"
