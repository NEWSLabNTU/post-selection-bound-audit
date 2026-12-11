#!/usr/bin/env bash
# CL123 sandbox on 139: W6 root 0001 integrity (read only)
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
echo "=== cl118 status"; cat /mnt/wd/thsxw/cl118_transfer/STATUS; grep -E 'END data/h5_trainorder/train-s02-batch-0001-autobot-full' /mnt/wd/thsxw/cl118_transfer/events.log
echo "=== expected (first two lines of the CL118 expected_h5.sha256 on 139)"; head -2 /mnt/wd/thsxw/cl118_transfer/expected_h5.sha256; sha256sum /mnt/wd/thsxw/cl118_transfer/expected_h5.sha256
echo "=== sha256sum root 0001 (read only)"
cd /mnt/wd/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0001-autobot-full && sha256sum 0.h5 file_list.pkl
stat -c '%s %Y %n' /mnt/wd/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0001-autobot-full/0.h5 /mnt/wd/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0001-autobot-full/file_list.pkl
echo "=== end"
