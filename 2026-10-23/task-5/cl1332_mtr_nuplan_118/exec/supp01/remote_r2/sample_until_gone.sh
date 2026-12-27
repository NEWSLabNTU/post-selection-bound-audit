nvidia-smi --query-gpu=index,memory.free,memory.used,utilization.gpu --format=csv,noheader
# read-only: every 5 s until the running attempt of seed 06 is gone, at most 45 minutes, memory of my two runs, of the host, and the out-of-memory counters (host, all users, my user)
U=/sys/fs/cgroup/user.slice
D=$(ps -u thsxw -o pid=,args= | awk "/diag_full_s06\\.py/ && !/awk/{print \$1; exit}"); echo "attempt PID $D"
for i in $(seq 1 540); do
  A=$(ps -C python -o rss=,args= | awk '/diag_full_s07/{a+=$1} /diag_full_s06/{b+=$1} END{printf "s07_GiB %.1f s06_GiB %.1f", a/1048576, b/1048576}')
  M=$(awk '/MemAvailable|MemFree/{printf "%s %.1f ", $1, $2/1048576}' /proc/meminfo)
  echo "$(date +%T) $A $M oom_kill host $(awk '/^oom_kill /{print $2}' /proc/vmstat) users $(awk '/^oom_kill /{print $2}' $U/memory.events) mine $(awk '/^oom_kill /{print $2}' $U/user-1000090.slice/memory.events)"
  [ -n "$D" ] && [ ! -d /proc/$D ] && { echo "GONE $(date -Is)"; break; }
  sleep 5
done
tail -n 2 /home/thsxw/mtr_eval_118_20261212/prod_r1/cause_full_s06/RUN.log | cut -c1-160
echo READ_DONE
