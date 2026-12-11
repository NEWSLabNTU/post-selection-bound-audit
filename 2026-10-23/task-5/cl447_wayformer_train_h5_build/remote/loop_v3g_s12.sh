#!/bin/bash
# CL447 supplement 12: launch v3g only after 0011 PASS, no older driver, and the three-file SHA check (made fresh each round)
B=D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build
fails=0
for i in $(seq 1 72); do
  (cd $B && python code/make_launch_v3g.py raw/launch_v3g_generated.sh) >> $B/raw/loop_v3g_s12.log 2>&1 || exit 5
  out=$(cd D:/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b && python ssh_log.py 10.4.42.243 --script $B/raw/launch_v3g_generated.sh --timeout 120 2>&1)
  echo "[$(date -Iseconds)] $out" | cut -c1-400 >> $B/raw/loop_v3g_s12.log
  echo "$out" | grep -q "CODE3_MISMATCH_STOP" && exit 4
  echo "$out" | grep -q "STOP_REPORT" && exit 3
  if echo "$out" | grep -q "LAUNCHED_V3G"; then echo "$out" > $B/raw/v3g_launch_output.txt; exit 0; fi
  if echo "$out" | grep -q "rc=0"; then fails=0; else fails=$((fails+1)); [ $fails -ge 3 ] && exit 2; fi
  sleep 900
done
exit 1
