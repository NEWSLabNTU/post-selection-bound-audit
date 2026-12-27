#!/usr/bin/env bash
# CL1017-07 local watcher: every INTERVAL s, one read-only SSH to 133 that only asks the process table whether the seed-06
# certificate middle runner (run_middle.py) and its segment processes are still alive. Opens no file of the 06 run.
# Exit 0 when neither is alive, 2 after 3 consecutive SSH failures, 4 after MAX polls. Log lines go to $LOG.
INTERVAL=${1:-1800}; MAX=${2:-40}; LOG=${3:?log}
fails=0
for i in $(seq 1 "$MAX"); do
  out=$(timeout 60 ssh -o BatchMode=yes -o ConnectTimeout=20 thsxw@10.4.42.133 \
    'date -Iseconds; pgrep -u thsxw -f "mtr_womd06_certificate_middle_20261210/run_middle.py" | tr "\n" " " | sed "s/^/MIDDLE_PIDS /"; echo; pgrep -u thsxw -f "certificate_tail_5109_5858_20261210/segment.py" | tr "\n" " " | sed "s/^/SEGMENT_PIDS /"; echo; nvidia-smi --query-gpu=memory.free,utilization.gpu --format=csv,noheader' 2>&1)
  rc=$?
  printf 'POLL %s pc %s rc %s | %s\n' "$i" "$(date -Iseconds)" "$rc" "$(echo "$out" | tr '\n' '|')" >> "$LOG"
  if [ "$rc" -ne 0 ]; then fails=$((fails + 1)); [ "$fails" -ge 3 ] && exit 2; else fails=0
    if echo "$out" | grep -q '^MIDDLE_PIDS *$' && echo "$out" | grep -q '^SEGMENT_PIDS *$'; then echo "MIDDLE_GONE $(date -Iseconds)" >> "$LOG"; exit 0; fi
  fi
  sleep "$INTERVAL"
done
exit 4
