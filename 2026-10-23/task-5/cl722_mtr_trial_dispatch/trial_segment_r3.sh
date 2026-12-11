#!/usr/bin/env bash
set -euo pipefail
umask 077

task=/tmp3/thsxw_cl722_mtr_trial_20261128
cd "$task"
case "${1:-}" in
    smoke) test "$#" -eq 2; cap=600s ;;
    R1|R2|R3|R4|R5) test "$#" -eq 6; cap=1200s ;;
    *) printf 'invalid CL722 segment\n' >&2; exit 2 ;;
esac
segment=$1
export TMPDIR="$task/tmp" XDG_CACHE_HOME="$task/cache" XDG_CONFIG_HOME="$task/cache"
export MPLCONFIGDIR="$task/cache" TORCH_EXTENSIONS_DIR="$task/cache" CUDA_CACHE_DISABLE=1
export PYTHONDONTWRITEBYTECODE=1 WANDB_MODE=disabled

set -C
set +e
timeout -k 10s "$cap" /home/thsxw/cl464/venv310/bin/python -B "$task/trial_run_r3.py" "$@" \
    > "$task/trial_${segment}_stdout.log" 2> "$task/trial_${segment}_stderr.log"
status=$?
printf '%s rc=%s\n' "$(date -Ins)" "$status" > "$task/trial_${segment}_terminal.txt"
exit "$status"
