#!/bin/bash
set -u
root=/root/autodl-tmp/matching_subset_v1
name=$1; shift
cd "$root/work" || exit 9
export PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
printf '%s WRAPPER pid=%s ppid=%s name=%s\n' "$(date -u +%FT%TZ)" "$$" "$PPID" "$name" >> "$root/pids.txt"
nice -n 19 "$@" > "$root/logs/$name.log" 2>&1 &
stage_pid=$!
printf '%s START pid=%s name=%s command=%s\n' "$(date -u +%FT%TZ)" "$stage_pid" "$name" "$*" >> "$root/pids.txt"
wait "$stage_pid"; stage_rc=$?
printf '%s END pid=%s name=%s exit=%s\n' "$(date -u +%FT%TZ)" "$stage_pid" "$name" "$stage_rc" >> "$root/pids.txt"
exit "$stage_rc"
