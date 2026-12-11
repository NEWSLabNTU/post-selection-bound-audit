#!/usr/bin/env bash
# Same read-only S4 status as read_s08_s4_status_142.sh, after a 150 s wait on the server (run with --timeout 300:
# 150 s wait plus the reads, which took under 2 s at #2186).
sleep 150
set -u
T=/tmp3/thsxw_wf/cl807/s08_shard_test_r1
echo "=== date"; date -Iseconds
echo "=== job processes"; ps -u thsxw -o pid,ppid,stat,etimes,rss,args | grep -F 's08_shard_test_r1' | grep -v -F 'grep' | cut -c1-220
echo "=== s4 files"; ls -la "$T/s4"
for f in "$T"/s4/*.rc "$T"/s4/*.start "$T"/s4/*.end "$T/s4/JOB_DONE.json"; do [ -f "$f" ] && printf '%s: %s\n' "$(basename "$f")" "$(cat "$f")"; done
echo "=== r3 test tail"; tail -n 8 "$T/s4/r3_test.stdout" 2>/dev/null; tail -n 5 "$T/s4/r3_test.stderr" 2>/dev/null
for n in shard_k0_of_2 shard_k1_of_2 single merge_2 restart_k0_of_1; do
    echo "=== $n stdout tail"; tail -n 4 "$T/s4/$n.stdout" 2>/dev/null | cut -c1-400
    echo "=== $n stderr tail"; tail -n 6 "$T/s4/$n.stderr" 2>/dev/null | cut -c1-400
done
echo "=== compare"; cat "$T/s4/compare.stdout" 2>/dev/null; tail -n 6 "$T/s4/compare.stderr" 2>/dev/null
echo "=== cpu_windows"; ls -la "$T/cpu_windows" 2>/dev/null
echo "=== cpu_shards"; ls -la "$T/cpu_shards" 2>/dev/null
echo "=== records"; ls -la "$T/records" "$T/single/records" 2>/dev/null
echo "=== load"; cat /proc/loadavg; grep MemAvailable /proc/meminfo
