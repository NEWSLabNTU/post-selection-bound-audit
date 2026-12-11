#!/usr/bin/env bash
set -eu
root='/tmp3/thsxw_wf/cl807/r4_20261130_a01'
trace="$root/records/cpu_exec_01"
pid=$(cat "$trace/pid.txt")
printf 'CL807_TIME %s\n' "$(date -Iseconds)"
if test -f "$trace/exit.txt"; then
    printf 'CL807_CPU_EXIT %s\n' "$(cat "$trace/exit.txt")"
    sha256sum "$trace/stdout.txt" "$trace/stderr.txt"
else
    ps -p "$pid" -o pid=,stat=,etimes=,pcpu=,pmem=
fi
tail -n 8 "$trace/stdout.txt"
if test -s "$trace/stderr.txt"; then
    tail -n 16 "$trace/stderr.txt"
fi
df -B1 "$root"
