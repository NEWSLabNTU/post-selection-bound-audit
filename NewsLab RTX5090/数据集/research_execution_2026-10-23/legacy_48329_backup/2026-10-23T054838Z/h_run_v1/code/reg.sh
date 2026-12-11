#!/bin/bash
# h_run_v1 launcher: reg.sh <log name under logs/> <command...>
# Starts the command in the background with PYTHONDONTWRITEBYTECODE=1 set explicitly on the
# launch command, registers its PID in pids.tsv immediately, then waits for it.
# Only PIDs registered here are ever signalled by this run.
R=/root/autodl-tmp/h_run_v1
log="$R/logs/$1"; shift
env PYTHONDONTWRITEBYTECODE=1 CUBLAS_WORKSPACE_CONFIG=:4096:8 "$@" > "$log" 2>&1 &
pid=$!
printf '%s\t%s\tstart\t%s\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$pid" "$*" >> "$R/pids.tsv"
wait "$pid"; rc=$?
printf '%s\t%s\texit=%s\t%s\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$pid" "$rc" "$*" >> "$R/pids.tsv"
exit $rc
