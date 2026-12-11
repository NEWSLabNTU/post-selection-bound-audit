#!/bin/bash
# Local poller (PC): runs the read-only s_243_prod_status.sh on 243 through ssh_log.py every INTERVAL seconds, keeps each
# console under records/s243_poll/, appends one summary line per poll, and exits when job_end.txt is among the markers,
# the job process is gone, or MAXPOLLS is reached. usage: bash poll_243_prod.sh INTERVAL MAXPOLLS
set -u
cd /d/Codex/2026-10-23/task-5 || exit 9
S=cl999_heldout_protected_build_prep/exec_build; O=$S/records/s243_poll; mkdir -p "$O"
for i in $(seq 1 "$2"); do
  sleep "$1"
  f=$O/poll_$(date +%m%d_%H%M%S).txt
  PYTHONIOENCODING=utf-8 timeout 300 python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.243 --script $S/scripts/s_243_prod_status.sh --timeout 200 > "$f" 2>&1
  echo "$(date '+%F %T') $(grep -h '^== extraction\|^== job process' "$f" | tr '\n' ' ') $(grep -o 'job_end.txt\|job_stopped_at.txt' "$f" | sort -u | tr '\n' ' ') $(tail -1 "$f")" >> "$O/summary.txt"
  grep -q 'job_end.txt' "$f" && { echo "JOB_END seen in $f"; exit 0; }
  grep -q '== job process alive: no' "$f" && { echo "PROCESS GONE in $f"; exit 0; }
done
echo "MAXPOLLS reached"
