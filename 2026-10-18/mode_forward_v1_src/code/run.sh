#!/bin/bash
# mode_forward_v1 launcher: run.sh <stage name> <command...>; fixed environment, PID registered, exit code logged. No retries.
set -u
R=/root/autodl-tmp/mode_forward_v1
name=$1; shift
cd "$R" || exit 9
mkdir -p logs
env PYTHONDONTWRITEBYTECODE=1 CUBLAS_WORKSPACE_CONFIG=:4096:8 OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 "$@" > "logs/$name.log" 2>&1 < /dev/null &
pid=$!
printf '%s\t%s\tstart\t%s\t%s\n' "$(date -u +%FT%TZ)" "$pid" "$name" "$*" >> "$R/pids.tsv"
wait "$pid"; rc=$?
printf '%s\t%s\texit=%s\t%s\n' "$(date -u +%FT%TZ)" "$pid" "$rc" "$name" >> "$R/pids.tsv"
exit "$rc"
