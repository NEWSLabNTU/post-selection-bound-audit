#!/bin/bash
B=D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build
cd D:/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b
fails=0
for i in $(seq 1 30); do
  sleep 1200
  out=$(python ssh_log.py 10.4.42.243 --script $B/remote/s_d13_v3f.sh --timeout 120 2>&1)
  echo "[$(date -Iseconds)] $out" | cut -c1-400 >> $B/raw/loop_v3f.log
  if echo "$out" | grep -q "rc=0"; then fails=0; else fails=$((fails+1)); [ $fails -ge 3 ] && exit 2; continue; fi
  echo "$out" | grep -q "LAUNCHED_V3F" && exit 0
  echo "$out" | grep -q "STOP_REPORT" && exit 3
done
exit 1
