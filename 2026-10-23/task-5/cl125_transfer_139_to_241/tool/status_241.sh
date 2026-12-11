#!/usr/bin/env bash
# CL125 status read on 10.4.42.241. Read-only. Derived from CL118 status_139.sh (d09d273f...).
set -u
export LC_ALL=C
# --- header (local tests replace only this block) ---
EVO=/mnt/evo
RUN=/mnt/evo/thsxw/cl125_transfer
DEST=/mnt/evo/thsxw/unitraj_av2_v1
# --- end header ---
sec() { echo; echo "=== $1"; }
sec "gpu (checked first)"; nvidia-smi --query-gpu=index,pci.bus_id,memory.used,memory.total,utilization.gpu --format=csv < /dev/null 2>&1; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv < /dev/null 2>&1
sec "host"; hostname < /dev/null; date -Is < /dev/null
sec "status"; cat "$RUN/STATUS" < /dev/null 2>&1
sec "events"; cat "$RUN/events.log" < /dev/null 2>&1
sec "job_procs"; ps -o pid,pgid,etime,stat,ni,cmd -u "$(id -un)" < /dev/null | grep -E 'job\.sh|rsync' | grep -v grep
sec "current_item_listing"; last=$(grep ' BEGIN ' "$RUN/events.log" < /dev/null 2>/dev/null | tail -1 | awk '{print $3}'); echo "last_begin=$last"; [ -n "$last" ] && ls -la "$DEST/$last" < /dev/null 2>&1 | head -20
sec "dest_sizes"; du -sb "$DEST"/data/h5_trainorder/* < /dev/null 2>/dev/null
sec "evo_df"; df -B1 "$EVO" < /dev/null
sec "io_pressure"; cat /proc/pressure/io < /dev/null 2>&1; cat /proc/loadavg < /dev/null 2>&1
sec "rsync_log_tail"; tail -40 "$RUN/rsync.log" < /dev/null 2>&1
sec "job_out_tail"; tail -20 "$RUN/job.out" < /dev/null 2>&1
sec "verify"; if [ -f "$RUN/verify.txt" ]; then cat "$RUN/verify.txt" < /dev/null; echo "ok_lines=$(grep -c ': OK$' "$RUN/verify.txt" < /dev/null)"; else echo "verify.txt not present"; fi
sec "h5_stat_241"; if [ -f "$RUN/h5_stat_241.txt" ]; then cat "$RUN/h5_stat_241.txt" < /dev/null; else echo "h5_stat_241.txt not present"; fi
sec "end"
