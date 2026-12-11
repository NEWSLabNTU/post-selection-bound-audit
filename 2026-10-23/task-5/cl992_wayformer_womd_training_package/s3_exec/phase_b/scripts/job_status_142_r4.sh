set -u
# r4 of job_status_142_r3.sh (which stays as delivered; it reads the steps 6-8 jobs): read-only status of the P10 job
# (logs/jobs/*p10*) and its outputs.  Liveness by /proc/<pid> (owner 2026-12-08: status by /proc; poll output is kept,
# nothing here goes to the null device: absent files are guarded instead).  Writes nothing.  No here-documents.
export LC_ALL=C
W=/tmp3/thsxw_wf/womd_v1
lastn() { [ -e "$2" ] && tail -n "$1" "$2"; return 0; }
echo "CLOCK $(date '+%F %T %z') epoch $(date +%s.%N)"
for J in "$W"/logs/jobs/*p10*/; do
  [ -d "$J" ] || continue
  J=${J%/}
  echo "== JOB $(basename "$J")"
  for f in launch.json start.json exit.json; do [ -e "$J/$f" ] && echo "$f $(cat "$J/$f")"; done
  if [ ! -e "$J/exit.json" ]; then
    p=""; [ -e "$J/pid.txt" ] && p=$(cat "$J/pid.txt")
    if [ -n "$p" ] && [ -d "/proc/$p" ]; then echo "RUNNING pid=$p $(grep '^State:' /proc/$p/status | tr -s ' \t' ' ') etimes=$(ps -o etimes= -p "$p")"; else echo "NO_EXIT pid=$p not running"; fi
  fi
  echo "-- stdout.txt (last 12)"; lastn 12 "$J/stdout.txt"
  echo "-- driver.out (last 5)"; lastn 5 "$J/driver.out" | cut -c1-300
  echo "-- resource_log.txt (last 1)"; lastn 1 "$J/resource_log.txt"
done
echo "== counts p10_files=$(ls $W/logs/p10 2>&1 | wc -l) p10_child_files=$(ls $W/logs/p10_child 2>&1 | wc -l)"
for f in $W/logs/p10/* $W/logs/p10_child/*; do [ -f "$f" ] && echo "FILE $f $(stat -c '%s %y' "$f")"; done
echo "== reader processes"
for p in $(pgrep -f 's3_read_all_wf_r2.py|s3checks_r3.py p10'); do
  [ -e /proc/$p/status ] && echo "$p $(grep -E '^(State|VmRSS|VmHWM)' /proc/$p/status | tr -s ' \t' ' ' | tr '\n' ' ') rchar=$(grep '^rchar' /proc/$p/io 2>&1 | cut -d' ' -f2)"
done
echo "== df/mem/load"; df -B1 /tmp3 | tail -n 1; grep MemAvailable /proc/meminfo; cat /proc/loadavg
echo "CLOCK_END $(date '+%F %T %z')"
