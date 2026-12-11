#!/bin/bash
# CL999D read-only: host load and the running cache entry's CPU and IO counters (no arguments, no file contents).
set -u
export LC_ALL=C
echo "clock $(date '+%F %T'); cpus $(nproc); load $(cut -d' ' -f1-3 /proc/loadavg)"
for p in $(pgrep -u "$(id -u)" -f 'ho7b_cache_entry.py'); do
  echo "pid $p elapsed $(ps -o etime= -p "$p" | tr -d ' ') cpu $(ps -o time= -p "$p" | tr -d ' ') pcpu $(ps -o pcpu= -p "$p" | tr -d ' ') nice $(ps -o ni= -p "$p" | tr -d ' ') state $(ps -o stat= -p "$p" | tr -d ' ') threads $(ps -o nlwp= -p "$p" | tr -d ' ') read_bytes $(awk '/^read_bytes/{print $2}' /proc/$p/io 2>/dev/null)"
done
echo "top cpu users (user, pcpu, nice):"; ps -eo user:12,pcpu,ni --sort=-pcpu | head -8
