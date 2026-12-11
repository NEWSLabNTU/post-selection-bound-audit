#!/usr/bin/env bash
set -eu
nvidia-smi --query-gpu=index,pci.bus_id,memory.used,memory.total --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader,nounits
date -Is
uname -r
python3 -I -B -c 'import os,signal,sys; print(sys.version.split()[0],hasattr(os,"pidfd_open"),hasattr(signal,"pidfd_send_signal"))'
base=/home/thsxw/cl417_exposure
for item in mx_r2/code/job/job.pid mx_r2/code/job/terminal.json ctl/watch5 mx_r3 my_r3; do
    if test -e "$base/$item"; then echo "present $item"; else echo "absent $item"; fi
done
if test -f "$base/mx_r2/code/job/job.pid"; then
    p=$(cat "$base/mx_r2/code/job/job.pid")
    if test -r "/proc/$p/cmdline" && tr '\0' '\n' <"/proc/$p/cmdline" | grep -Fxq "$base/mx_r2/code/job_formal_local.py"; then echo "v2 job identity alive pid=$p"; fi
fi
