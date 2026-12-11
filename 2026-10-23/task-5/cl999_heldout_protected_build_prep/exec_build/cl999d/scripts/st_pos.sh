#!/bin/bash
# CL999D read-only: progress of the running positive control entry (elapsed, CPU time, bytes read) and the dev H5 size.
# Prints no file contents; process arguments are not printed.
set -u
export LC_ALL=C
echo "clock $(date '+%F %T')"
echo "dev h5 bytes $(stat -c %s /mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5)"
for p in $(pgrep -u "$(id -u)" -f 'ho7b_cache_entry.py'); do
  echo "pid $p elapsed $(ps -o etime= -p "$p" | tr -d ' ') cpu $(ps -o time= -p "$p" | tr -d ' ') state $(ps -o stat= -p "$p" | tr -d ' ') rchar $(awk '/^rchar/{print $2}' /proc/$p/io 2>/dev/null) read_bytes $(awk '/^read_bytes/{print $2}' /proc/$p/io 2>/dev/null)"
done
echo "control cache dir exists: $([ -e /home/thsxw/cl999_ho7b_decision/ctl/cache_dev20 ] && echo yes || echo no)"
