#!/usr/bin/env bash
# CL116 status read on 10.4.42.241. Read-only.
set -u
export LC_ALL=C
RUN=/mnt/evo/thsxw/cl116_transfer
DEST=/mnt/evo/thsxw/unitraj_av2_v1
sec() { echo; echo "=== $1"; }
sec "gpu (checked first)"; nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv 2>&1; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv 2>&1
sec "host"; hostname; date -Is
sec "status"; cat "$RUN/STATUS" 2>&1
sec "events"; cat "$RUN/events.log" 2>&1
sec "job_procs"; ps -o pid,pgid,etime,stat,cmd -u "$(id -un)" | grep -E 'job\.sh|rsync' | grep -v grep
sec "current_item_listing"; last=$(grep ' BEGIN ' "$RUN/events.log" 2>/dev/null | tail -1 | awk '{print $3}'); echo "last_begin=$last"; [ -n "$last" ] && ls -la "$DEST/$last" 2>&1 | head -20
sec "dest_sizes"; du -sb "$DEST"/data/h5_trainorder/* 2>/dev/null; du -sb "$DEST/env" "$DEST/repos" "$DEST/isolation" "$DEST/code" 2>/dev/null
sec "evo_df"; df -B1 /mnt/evo
sec "rsync_log_tail"; tail -40 "$RUN/rsync.log" 2>&1
sec "job_out_tail"; tail -20 "$RUN/job.out" 2>&1
sec "verify"; [ -f "$RUN/verify.txt" ] && cat "$RUN/verify.txt" || echo "verify.txt not present"
sec "end"
