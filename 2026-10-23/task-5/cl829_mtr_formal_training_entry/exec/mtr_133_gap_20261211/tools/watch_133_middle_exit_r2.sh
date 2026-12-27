#!/usr/bin/env bash
# CL1017-07 local watcher (r2 replaces r1, never run: r1's pgrep pattern matched its own remote shell and printed no
# line when nothing matched). Every INTERVAL s, one read-only SSH to 133 asking only the process table whether the
# seed-06 certificate middle runner and its segment processes are alive. Opens no file of the 06 run.
# Exit 0 when neither is alive, 2 after 3 consecutive SSH failures, 4 after MAX polls. Log lines go to $LOG.
INTERVAL=${1:-1800}; MAX=${2:-40}; LOG=${3:?log}
fails=0
for i in $(seq 1 "$MAX"); do
  out=$(timeout 60 ssh -o BatchMode=yes -o ConnectTimeout=20 thsxw@10.4.42.133 \
    'date -Iseconds; m=$(pgrep -u thsxw -f "certificate_middle_20261210/[r]un_middle.py" | tr "\n" " "); echo "MIDDLE_PIDS=$m"; s=$(pgrep -u thsxw -f "certificate_tail_5109_5858_20261210/[s]egment.py" | tr "\n" " "); echo "SEGMENT_PIDS=$s"; nvidia-smi --query-gpu=memory.free,utilization.gpu --format=csv,noheader' 2>&1)
  rc=$?
  printf 'POLL %s pc %s rc %s | %s\n' "$i" "$(date -Iseconds)" "$rc" "$(echo "$out" | tr '\n' '|')" >> "$LOG"
  if [ "$rc" -ne 0 ]; then fails=$((fails + 1)); [ "$fails" -ge 3 ] && exit 2; else fails=0
    if echo "$out" | grep -qx 'MIDDLE_PIDS= *' && echo "$out" | grep -qx 'SEGMENT_PIDS= *'; then echo "MIDDLE_GONE $(date -Iseconds)" >> "$LOG"; exit 0; fi
  fi
  sleep "$INTERVAL"
done
exit 4
