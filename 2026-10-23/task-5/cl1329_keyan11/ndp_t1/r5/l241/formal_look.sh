# Read-only look at the NDPNet T1 first read, attempt NDPNet-CL1330-T1-a01 (research 11, 2026-12-24).  Prints the
# processes of the root, the child's allowed cores and CPU, each log line's time, stage and seed only (no other field),
# the journal names with their times, exit.json if present, free space and memory.  Writes nothing, signals nothing.
set -u
A=NDPNet-CL1330-T1-a01
R=/home/thsxw/cl1330_ndp_t1_$A
say() { echo "$(date '+%F %T') $*"; }
say "LOOK start $A"
ps -eo pid,ppid,psr,ni,pcpu,etime,rss,args | grep -F "$R/" | grep -v grep | cut -c1-150
for p in $(pgrep -f "$R/t1/t1_run.py"); do say "CHILD $p allowed=$(awk '/Cpus_allowed_list/{print $2}' /proc/$p/status) threads=$(ls /proc/$p/task | wc -l) vmhwm=$(awk '/VmHWM/{print $2}' /proc/$p/status)"; done
if [ -f "$R/admin/log.jsonl" ]; then
  say "LOG lines=$(wc -l < "$R/admin/log.jsonl")"
  sed -E 's/^.*"at_ns": ([0-9]+).*"t": "([A-Za-z0-9_-]+)".*$/\1 \2/' "$R/admin/log.jsonl" | while read -r ns st; do
    sd=$(grep -F "\"at_ns\": $ns" "$R/admin/log.jsonl" | grep -o '"seed": [0-9]*' | head -1 | awk '{print $2}')
    echo "  $(date -d @$((ns / 1000000000)) '+%F %T') $st ${sd:-}"
  done | uniq -c -f 2 | awk '{c=$1; $1=""; print c "x" $0}'
else
  say "LOG none"
fi
for f in $(ls -tr "$R/journal"); do echo "  JOURNAL $(stat -c '%y' "$R/journal/$f" | cut -c1-19) $f"; done
[ -s "$R/admin/exit.json" ] && say "EXIT $(cat "$R/admin/exit.json")" || say "EXIT none"
say "HOME_AVAIL_KIB $(df -Pk /home | awk 'NR==2{print $4}') MEM_AVAIL_KIB $(awk '/MemAvailable/{print $2}' /proc/meminfo) LOAD $(cut -d' ' -f1-3 /proc/loadavg)"
say "LOOK end"
