set -euo pipefail
nvidia-smi -L
date -Ins
cd /home/thsxw/cl722_supp06_20261129
pid=$(cat eval_runtime/build.pid)
printf 'SUPP06_EVAL_WRAPPER_PID %s\n' "$pid"
ps -p "$pid" --ppid "$pid" -o pid=,ppid=,ni=,stat=,etime=,args= || true
while read -r child; do
    if [[ -r "/proc/$child/environ" ]]; then
        printf 'SUPP06_EVAL_CHILD_PRIORITY %s ' "$child"
        ionice -p "$child"
        if tr '\0' '\n' < "/proc/$child/environ" | rg -x '^CUDA_VISIBLE_DEVICES=$'; then
            printf 'SUPP06_EVAL_CHILD_GPU_HIDDEN %s\n' "$child"
        fi
    fi
done < <(ps --ppid "$pid" -o pid= | awk '{print $1}')
printf 'SUPP06_EVAL_LOG_TAIL\n'
tail -n 16 eval_runtime/build.log
if [[ -f eval_history_map/INPUT_PROCESS_ACCESS.jsonl ]]; then
    printf 'SUPP06_EVAL_ACCESS_STATUS\n'
    cat eval_history_map/INPUT_PROCESS_ACCESS.jsonl
fi
if [[ -f eval_history_map/eval_build_receipt.json ]]; then
    printf 'SUPP06_EVAL_RESULT_PRESENT\n'
fi
date -Ins
