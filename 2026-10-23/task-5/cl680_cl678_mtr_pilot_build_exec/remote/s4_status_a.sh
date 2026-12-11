nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -u
R=/mnt/disk1/thsxw/cl680_mtr_pilot
echo "CLOCK $(date -Iseconds) LOADAVG $(cat /proc/loadavg)"
P=$(cat "$R/a/runner.pid")
ps -o pid,ppid,etimes,ni,stat,pcpu,rss,args -p "$P" --ppid "$P" | cut -c1-200
tail -n 2 "$R/a/rec/samples.jsonl"
ls -la "$R/a/out"
if [ -e "$R/a/rec/measure.json" ]; then echo BUILD_DONE; cat "$R/a/rec/measure.json"; cat "$R/a/rec/child_stdout.txt"; else echo BUILD_RUNNING; fi
