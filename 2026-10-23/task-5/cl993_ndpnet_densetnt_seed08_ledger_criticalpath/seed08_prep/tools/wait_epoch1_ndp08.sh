#!/bin/bash
# wait_epoch1_ndp08.sh - PC side, read-only on 118. Takes release step-3 status readings with the bound
# scripts/status_ndp08.sh (through tools/remote118.py, which never overwrites a record) at fixed times:
#   one reading at 22:30 (rate of seed 20261008 one hour after its 21:27:41 start), then from 00:30 every 20 minutes
#   until gpu_memory.jsonl shows the first "event": "epoch_end" line, or the cap at 04:30.
# Basis of the times: on GPU0 alone seed 06 took 3.015 h/epoch over 32 epochs and seed 07 2.952 h/epoch over its
# first 3 epochs (dense07_concurrency/records/ndp07_end_by_06_01.txt), so epoch 1 of 08 should end near 00:25-00:35
# if 08 runs as fast; the cap (start + 7 h, about 2.3 epoch times) covers a slowdown from sharing the stores with 07.
# Exit codes: 0 epoch_end seen; 2 cap reached; 3 a reading with SSH_EXIT 0 shows no compute process on GPU1.
# It sends no signal and writes nothing on 118.
set -u
cd "$(dirname "$0")/.." || exit 9
GPU1='GPU-911e7491-9515-5b40-860a-2a3e24c60be8'
nn=3

reading() {  # one reading; sets $name; returns 0 if SSH_EXIT 0
  name=$(printf 'status_ndp08_%02d.txt' "$nn"); nn=$((nn + 1))
  echo "READING $name at $(date '+%F %T')"
  PYTHONIOENCODING=utf-8 python -B tools/remote118.py scripts/status_ndp08.sh "$name" 120
  grep -q '^SSH_EXIT 0$' "records/$name"
}

check() {  # after a good reading: trainer present? epoch_end present?
  if ! grep -q "^$GPU1, " "records/$name"; then echo "NO_COMPUTE_ON_GPU1 $name $(date '+%F %T')"; exit 3; fi
  grep -o '"updates": [0-9]*' "records/$name" | tail -1
  if grep -q '"event": "epoch_end"' "records/$name"; then echo "EPOCH1_SEEN $name $(date '+%F %T')"; exit 0; fi
}

sleep_until() { local t; t=$(date -d "$1" +%s); local n; n=$(date +%s); [ "$t" -gt "$n" ] && sleep $((t - n)); return 0; }

sleep_until '2026-12-07 22:30:00'
if reading; then check; else echo "SSH_FAILED $name"; fi

sleep_until '2026-12-08 00:30:00'
cap=$(date -d '2026-12-08 04:30:00' +%s)
while :; do
  if reading; then check; else echo "SSH_FAILED $name"; fi
  if [ $(( $(date +%s) + 1200 )) -gt "$cap" ]; then echo "CAP_REACHED $(date '+%F %T')"; exit 2; fi
  sleep 1200
done
