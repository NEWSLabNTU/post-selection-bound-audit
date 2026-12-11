#!/usr/bin/env bash
# CL123 W8 on 139: stat
set -u
export LC_ALL=C
SBX=/mnt/wd/thsxw/cl123_sbx
PY=/mnt/wd/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
echo "=== gpu (checked first)"; nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.used,utilization.gpu --format=csv 2>&1; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv 2>&1
echo "=== host"; hostname; date -Is; uptime
echo "=== df"; df -B1 /mnt/wd
AVAIL=$(df -B1 --output=avail /mnt/wd | tail -1 | tr -d ' ')
echo "avail=$AVAIL"
echo "=== cl118 STATUS"; cat /mnt/wd/thsxw/cl118_transfer/STATUS
echo "=== cl118 processes of this account (job.sh / rsync / sha256sum)"; ps -o pid,etime,cmd -u "$(id -un)" | grep -E 'job\.sh|rsync|sha256sum' | grep -v grep || echo none
echo "=== verify.txt (full text)"; cat /mnt/wd/thsxw/cl118_transfer/verify.txt; echo "verify_ok_lines=$(grep -c ': OK$' /mnt/wd/thsxw/cl118_transfer/verify.txt) verify_lines=$(wc -l < /mnt/wd/thsxw/cl118_transfer/verify.txt)"
echo "=== stat (size mtime name) of the 40 files of expected_h5.sha256"
cd /mnt/wd/thsxw/unitraj_av2_v1/data/h5_trainorder || exit 3
stat -c '%s %Y %n' train-s02-batch-0001-autobot-full/0.h5 train-s02-batch-0001-autobot-full/file_list.pkl train-s02-batch-0002-autobot-full/0.h5 train-s02-batch-0002-autobot-full/file_list.pkl train-s02-batch-0003-autobot-full-r2/0.h5 train-s02-batch-0003-autobot-full-r2/file_list.pkl train-s02-batch-0004-autobot-full/0.h5 train-s02-batch-0004-autobot-full/file_list.pkl train-s02-batch-0005-autobot-full/0.h5 train-s02-batch-0005-autobot-full/file_list.pkl train-s02-batch-0006-autobot-full-r2/0.h5 train-s02-batch-0006-autobot-full-r2/file_list.pkl train-s02-batch-0007-autobot-full/0.h5 train-s02-batch-0007-autobot-full/file_list.pkl train-s02-batch-0008-autobot-full/0.h5 train-s02-batch-0008-autobot-full/file_list.pkl train-s02-batch-0009-autobot-full/0.h5 train-s02-batch-0009-autobot-full/file_list.pkl train-s02-batch-0010-autobot-full/0.h5 train-s02-batch-0010-autobot-full/file_list.pkl train-s02-batch-0011-autobot-full/0.h5 train-s02-batch-0011-autobot-full/file_list.pkl train-s02-batch-0012-autobot-full/0.h5 train-s02-batch-0012-autobot-full/file_list.pkl train-s02-batch-0013-autobot-full/0.h5 train-s02-batch-0013-autobot-full/file_list.pkl train-s02-batch-0014-autobot-full/0.h5 train-s02-batch-0014-autobot-full/file_list.pkl train-s02-batch-0015-autobot-full/0.h5 train-s02-batch-0015-autobot-full/file_list.pkl train-s02-batch-0016-autobot-full/0.h5 train-s02-batch-0016-autobot-full/file_list.pkl train-s02-batch-0017-autobot-full/0.h5 train-s02-batch-0017-autobot-full/file_list.pkl train-s02-batch-0018-autobot-full/0.h5 train-s02-batch-0018-autobot-full/file_list.pkl train-s02-batch-0019-autobot-full/0.h5 train-s02-batch-0019-autobot-full/file_list.pkl train-s02-batch-0020-autobot-full/0.h5 train-s02-batch-0020-autobot-full/file_list.pkl
echo "=== end"
