#!/bin/bash
set -u
root=/root/autodl-tmp/matching_subset_v1
py=/root/autodl-tmp/envs/confirmation/bin/python
export PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
printf '%s DRIVER pid=%s ppid=%s\n' "$(date -u +%FT%TZ)" "$$" "$PPID" >> "$root/pids.txt"
step() {
  name=$1; shift
  printf '%s STAGE %s RUNNING\n' "$(date -u +%FT%TZ)" "$name" >> "$root/logs/stage_status.txt"
  bash "$root/code/run.sh" "$name" "$@"
  rc=$?
  if [ "$rc" -ne 0 ]; then
    printf '%s STOPPED stage=%s exit=%s\n' "$(date -u +%FT%TZ)" "$name" "$rc" >> "$root/logs/stage_status.txt"
    exit "$rc"
  fi
  printf '%s STAGE %s DONE\n' "$(date -u +%FT%TZ)" "$name" >> "$root/logs/stage_status.txt"
}
step env_pre "$py" "$root/code/env.py"
step preflight "$py" "$root/code/subset.py" preflight
step tests "$py" "$root/code/subset.py" tests
step scalar_SF "$py" "$root/code/subset.py" model --model SF
step scalar_WF "$py" "$root/code/subset.py" model --model WF
step finish "$py" "$root/code/subset.py" finish
step env_post "$py" "$root/code/env.py"
step finalize "$py" "$root/code/finalize.py"
printf '%s CPU_COMPLETE_ONLY DONE\n' "$(date -u +%FT%TZ)" >> "$root/logs/stage_status.txt"
