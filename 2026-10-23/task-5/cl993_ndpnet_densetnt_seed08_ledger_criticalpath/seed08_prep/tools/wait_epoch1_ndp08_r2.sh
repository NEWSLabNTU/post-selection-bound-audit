#!/bin/bash
# wait_epoch1_ndp08_r2.sh - supersedes wait_epoch1_ndp08.sh (5f4fec11), whose run (task blf1fkgkd) was killed at
# about 21:3x-22:1x when the desktop app closed, before its first reading. Changes: the record number starts at the
# first free status_ndp08_NN.txt (03 is taken by the 22:16 manual reading); no 22:30 reading (the 22:16 reading
# already gives the rate); first reading at 00:15.
# PC side, read-only on 118: release step-3 status readings with the bound scripts/status_ndp08.sh through
# tools/remote118.py (which never overwrites a record), every 20 minutes from 00:15 until gpu_memory.jsonl shows
# the first "event": "epoch_end" line, or the cap at 04:30.
# Basis: seed 08 reached update 3000 at 22:11:38, 43.95 min after its 21:27:41 start (about 4,096 updates/h with
# start-up included); epoch = 12,122 updates, so epoch 1 should end near 00:25 (estimate); seeds 06/07 on GPU0 alone
# took 3.015 and 2.973 h/epoch. The cap (start + 7 h) covers a slowdown.
# Exit codes: 0 epoch_end seen; 2 cap reached; 3 a reading with SSH_EXIT 0 shows no compute process on GPU1.
# It sends no signal and writes nothing on 118. It needs this PC and the app to stay on.
set -u
cd "$(dirname "$0")/.." || exit 9
GPU1='GPU-911e7491-9515-5b40-860a-2a3e24c60be8'
nn=1
while [ -e "$(printf 'records/status_ndp08_%02d.txt' "$nn")" ]; do nn=$((nn + 1)); done

reading() {  # one reading into the next free record; returns 0 if SSH_EXIT 0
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

t=$(date -d '2026-12-08 00:15:00' +%s); n=$(date +%s); [ "$t" -gt "$n" ] && sleep $((t - n))
cap=$(date -d '2026-12-08 04:30:00' +%s)
while :; do
  if reading; then check; else echo "SSH_FAILED $name"; fi
  if [ $(( $(date +%s) + 1200 )) -gt "$cap" ]; then echo "CAP_REACHED $(date '+%F %T')"; exit 2; fi
  sleep 1200
done
