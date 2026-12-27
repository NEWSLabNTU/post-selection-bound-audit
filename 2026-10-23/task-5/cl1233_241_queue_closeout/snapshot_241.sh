#!/bin/bash
set -eu
date -Is
nvidia-smi --query-gpu=index,uuid,memory.free,utilization.gpu --format=csv
python3 -IB - <<'PY'
import os,subprocess
for x in subprocess.check_output(['nvidia-smi','--query-compute-apps=gpu_uuid,pid','--format=csv,noheader'],text=True).splitlines():
    gpu,pid=x.split(',')
    try: owned=os.stat('/proc/'+str(int(pid))).st_uid==os.getuid()
    except OSError: owned='unknown'
    print('GPU',gpu,'owned',owned)
PY
tmux list-panes -a -F '#{session_name} #{pane_dead}' || :
cd /home/thsxw/mtr_formal_241/cl1138_gpu1/s08
sha256sum pkg/verify_zero_seg.py pkg/zero_share.py
tail -2 run_s08/queue.log
date -Is
