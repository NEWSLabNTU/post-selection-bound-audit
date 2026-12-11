#!/usr/bin/env bash
set -euo pipefail
set -C
umask 077

task=/tmp3/thsxw_cl722_mtr_trial_20261128
cd "$task"
label=${1:?missing segment label}
shift
case "$label" in
    C1|C2|C3)
        unset PYTORCH_ALLOC_CONF
        export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
        ;;
    C4m1|C4m4|C4m8|C4w1|C4w4|C4w8)
        unset PYTORCH_ALLOC_CONF PYTORCH_CUDA_ALLOC_CONF
        ;;
    *) printf 'invalid CL722 Phase C segment label\n' >&2; exit 2 ;;
esac
export TMPDIR="$task/tmp" XDG_CACHE_HOME="$task/cache" XDG_CONFIG_HOME="$task/cache"
export MPLCONFIGDIR="$task/cache" TORCH_EXTENSIONS_DIR="$task/cache" CUDA_CACHE_DISABLE=1
export PYTHONDONTWRITEBYTECODE=1 WANDB_MODE=disabled

date +%s%N > "$task/trial_${label}_started_ns.txt"
set +e
timeout -k 10s 1200s /home/thsxw/cl464/venv310/bin/python -B "$task/phase_c_run.py" run "$label" "$@" \
    > "$task/trial_${label}_stdout.log" 2> "$task/trial_${label}_stderr.log"
status=$?
printf '%s rc=%s\n' "$(date -Ins)" "$status" > "$task/trial_${label}_terminal.txt"
exit "$status"
