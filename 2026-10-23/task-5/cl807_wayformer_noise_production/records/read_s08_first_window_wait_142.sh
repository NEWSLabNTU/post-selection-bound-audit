#!/usr/bin/env bash
# CL807 seed 08: read-only wait (at most 240 s, polling every 10 s on the server) for shard 0's first committed window
# in s08_gates_r1, then print the shard-0 state. Run with --timeout 300 (240 s wait plus the reads). Writes nothing.
set -u
root='/tmp3/thsxw_wf/cl807/s08_gates_r1'
echo "=== date"; date -Iseconds
waited=0
while [ "$waited" -lt 240 ]; do
    n=$(ls "$root/cpu_windows" 2>/dev/null | grep -c -v '^\.' || true)
    [ "$n" -ge 1 ] && break
    sleep 10
    waited=$((waited + 10))
done
echo "=== waited ${waited}s, committed records: $(ls "$root/cpu_windows" 2>/dev/null | grep -c -v '^\.')"
date -Iseconds
ls -la "$root/cpu_windows" 2>/dev/null | head
echo "=== shard 0"; cat "$root/launch/shard_k0_of_8/exit.txt" 2>/dev/null || echo running
tail -n 3 "$root/launch/shard_k0_of_8/stdout.txt" | cut -c1-330
tail -n 3 "$root/launch/shard_k0_of_8/stderr.txt" | cut -c1-300
ps -u thsxw -o pid,ppid,stat,etimes,rss,args | grep -F 'cpu-shard' | grep -F 's08_gates_r1' | grep -v -F 'grep' | cut -c1-200
grep MemAvailable /proc/meminfo
