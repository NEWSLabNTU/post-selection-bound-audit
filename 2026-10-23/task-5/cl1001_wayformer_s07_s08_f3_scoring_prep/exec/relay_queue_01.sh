#!/bin/bash
# CL1001: relays after the 07 formal part, one at a time (142 disk is the bottleneck): 07 certificate, 07 receipts,
# 08 formal, 08 certificate (08 receipts later, when its CL807 production receipts exist). Stops at the first failure.
cd "$(dirname "$0")/.." || exit 1
for job in "20261007 certificate" "20261007 receipts" "20261008 formal" "20261008 certificate"; do
  set -- $job
  tag="s${1: -2}_$2"
  echo "START $tag $(date '+%F %T')"
  python -B exec/relay_seed_r2.py $1 $2 > records/RELAY_${tag}_STDOUT_01.txt 2>&1
  rc=$?
  echo "END $tag rc=$rc $(date '+%F %T')"
  tail -2 records/RELAY_${tag}_STDOUT_01.txt
  [ $rc -eq 0 ] || { echo "QUEUE_STOP $tag"; exit 1; }
done
echo QUEUE_DONE
