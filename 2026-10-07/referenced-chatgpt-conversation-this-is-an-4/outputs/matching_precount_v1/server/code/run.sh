#!/bin/bash
# usage: run.sh <name> <python> <script> [args...]; registers the PID of the directly started process.
OUT=/root/autodl-tmp/matching_precount_v1
name=$1; shift; py=$1; shift
cd $OUT/work || exit 9
export PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
nice -n 19 "$py" "$@" > "$OUT/logs/$name.log" 2>&1 &
pid=$!
echo "$(date -u +%FT%TZ) START pid=$pid name=$name cmd=$py $*" >> $OUT/pids.txt
wait $pid; rc=$?
echo "$(date -u +%FT%TZ) END pid=$pid name=$name exit=$rc" >> $OUT/pids.txt
exit $rc
