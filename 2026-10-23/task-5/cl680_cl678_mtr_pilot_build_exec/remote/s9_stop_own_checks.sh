nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -u
R=/mnt/disk1/thsxw/cl680_mtr_pilot
ME=$(id -u)
echo "CLOCK $(date -Iseconds) LOADAVG $(cat /proc/loadavg)"
check() { # pid pattern
  [ -d /proc/$1 ] || { echo "PID $1 GONE"; return 1; }
  U=$(stat -c %u /proc/$1); A=$(tr '\0' ' ' < /proc/$1/cmdline)
  echo "PID $1 uid=$U args=$(echo "$A" | cut -c1-200)"
  [ "$U" = "$ME" ] && echo "$A" | grep -q -- "$2"
}
# python first must match p1_keys of this task; bash parent must be a bash whose child is that python
if check 961309 "$R/code/p1_keys.py"; then
  PP=$(awk '{print $4}' /proc/961309/stat); echo "PPID_NOW $PP"
  if [ "$PP" = "959987" ] && check 959987 "bash"; then kill -TERM 959987 && echo "TERM_SENT 959987"; fi
  sleep 2
  kill -TERM 961309 && echo "TERM_SENT 961309"
else
  echo "NO_MATCH_NOT_SIGNALLED"
fi
sleep 5
for p in 959987 961309; do [ -d /proc/$p ] && echo "STILL_ALIVE $p $(awk '{print $3}' /proc/$p/stat)" || echo "ENDED $p"; done
ps -u "$(id -un)" -o pid,ppid,etimes,stat,args | grep -E 'p1_keys|p5_count|mtr_build' | grep -v grep | cut -c1-200
echo "CLOCK_END $(date -Iseconds)"
