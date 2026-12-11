#!/bin/bash
# composition_run_v3 launcher: run.sh <stage name> <command...>
# Starts one command with fixed environment, registers its PID in pids.tsv at once, waits, logs exit code.
# Only PIDs registered here are ever signalled by this run. No retries.
set -u
R=/root/autodl-tmp/composition_run_v3
name=$1; shift
cd "$R" || exit 9
mkdir -p logs
env PYTHONDONTWRITEBYTECODE=1 CUBLAS_WORKSPACE_CONFIG=:4096:8 "$@" > "logs/$name.log" 2>&1 < /dev/null &
pid=$!
printf '%s\t%s\tstart\t%s\t%s\n' "$(date -u +%FT%TZ)" "$pid" "$name" "$*" >> "$R/pids.tsv"
wait "$pid"; rc=$?
printf '%s\t%s\texit=%s\t%s\n' "$(date -u +%FT%TZ)" "$pid" "$rc" "$name" >> "$R/pids.tsv"
exit "$rc"
