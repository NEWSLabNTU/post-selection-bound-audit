#!/bin/bash
# local loop: wait for the old driver to exit, then run deploy 5 once
B=/d/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build
cd /d/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b
fails=0
for i in $(seq 1 16); do
  sleep 1800
  out=$(python ssh_log.py 10.4.42.243 --script $B/remote/s_alive.sh --timeout 120 2>&1)
  echo "[$(date -Iseconds)] $out" >> $B/raw/loop_relaunch.log
  if echo "$out" | grep -q "rc=0"; then fails=0; else fails=$((fails+1)); [ $fails -ge 3 ] && { echo "3 ssh failures" >> $B/raw/loop_relaunch.log; exit 2; }; continue; fi
  if echo "$out" | grep -q "^GONE"; then
    python ssh_log.py 10.4.42.243 --script $B/remote/s_d5_relaunch.sh --timeout 300 > $B/raw/d5_relaunch.txt 2>&1
    cat $B/raw/d5_relaunch.txt >> $B/raw/loop_relaunch.log
    exit 0
  fi
done
exit 1
