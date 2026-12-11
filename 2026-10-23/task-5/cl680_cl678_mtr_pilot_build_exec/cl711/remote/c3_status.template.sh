nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -u
R=/mnt/disk1/thsxw/cl680_mtr_pilot
C=$R/cl711
TAG=__TAG__
ME=$(id -u)
echo "CLOCK $(date -Iseconds) LOADAVG $(cat /proc/loadavg) TAG $TAG"
P=$(cat "$C/runner_$TAG.pid")
if [ -d /proc/$P ]; then
  U=$(stat -c %u /proc/$P); A=$(tr '\0' ' ' < /proc/$P/cmdline)
  if [ "$U" = "$ME" ] && echo "$A" | grep -q "$C/rec_$TAG"; then echo "RUNNER_ALIVE_OWN $P"; else echo "PID_NOT_MINE $P uid=$U"; fi
else
  echo "RUNNER_ENDED $P"
fi
ps -u "$(id -un)" -o pid,ppid,etimes,ni,stat,pcpu,rss,args | grep -E 'run_measured|cl711_map_counts' | grep -v grep | cut -c1-200
echo '== child stdout tail'; tail -n 6 "$C/rec_$TAG/child_stdout.txt" | cut -c1-400
tail -n 1 "$C/rec_$TAG/samples.jsonl" | cut -c1-300
if [ -e "$C/rec_$TAG/measure.json" ]; then echo MEASURE_DONE; cat "$C/rec_$TAG/measure.json"; echo; fi
ls -la "$C/$TAG" 2>&1
echo "CLOCK_END $(date -Iseconds)"
