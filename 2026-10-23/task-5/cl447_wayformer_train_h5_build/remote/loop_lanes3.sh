#!/bin/bash
B=/d/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build
cd /d/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b
fails=0
for i in $(seq 1 12); do
  sleep 1800
  out=$(python ssh_log.py 10.4.42.243 --script $B/remote/s_lanes3_if_gone.sh --timeout 120 2>&1)
  echo "[$(date -Iseconds)] $out" >> $B/raw/loop_lanes3.log
  if echo "$out" | grep -q "rc=0"; then fails=0; else fails=$((fails+1)); [ $fails -ge 3 ] && exit 2; continue; fi
  echo "$out" | grep -q "OLD_GONE" && exit 0
done
exit 1
