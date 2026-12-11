nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -u
C=/mnt/disk1/thsxw/cl680_mtr_pilot/cl711
echo "CLOCK $(date -Iseconds) LOADAVG $(cat /proc/loadavg)"
ps -u "$(id -un)" -o pid,ppid,etimes,ni,stat,pcpu,rss,args | grep -E 'cl711_map_counts|run_measured' | grep -v grep | cut -c1-220
ls -la "$C/selftest"
echo '== rc'; cat "$C/selftest/selftest_rc.txt" 2>&1
echo '== stdout'; cat "$C/selftest/selftest_stdout.txt"
echo '== stderr tail'; tail -n 8 "$C/selftest/selftest_stderr.txt" | cut -c1-300
echo "CLOCK_END $(date -Iseconds)"
