#!/usr/bin/env bash
# CL123: every 600 s, one read-only GPU check of 139 through the sandbox wrapper; exit when GPU0 is idle or the deadline passes.
cd "/d/Codex/2026-10-23/task-5/cl123_seed2_139_prep" || exit 2
deadline=$(( $(date +%s) + ${1:-13800} ))
while true; do
  sleep 600
  out=$(python sandbox_tool/sandbox_ssh.py 10.4.42.139 --script scripts_139/w8_gpucheck.sh --timeout 120 2>&1)
  used=$(echo "$out" | sed -n 's/^0, \([0-9]*\) MiB.*/\1/p' | head -1)
  apps=$(echo "$out" | grep -c '^GPU-')
  log=$(echo "$out" | sed -n 's/.*log=\([0-9_.]*\).*/\1/p')
  echo "$(date +%H:%M:%S) used=$used apps=$apps log=$log"
  if [ -n "$used" ] && [ "$used" -lt 1000 ] && [ "$apps" -eq 0 ]; then echo "IDLE"; exit 0; fi
  if [ "$(date +%s)" -ge "$deadline" ]; then echo "DEADLINE"; exit 3; fi
done
