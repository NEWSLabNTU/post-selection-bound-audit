# Read-only look at the NDPNet T1 first read, attempt NDPNet-CL1330-T1-a01 (research 11, 2026-12-24).  Version 02 of
# formal_look.sh (393eb3a1...): 01 printed a whole progress line when the stage name had a space ('seed start'); 02 takes
# only named fields from each log line: time, stage, seed, fit, seconds, tag, policy, steps (t1_prog36 writes stage
# names, counters, seconds and memory only).  'fit stage' and 'policy fit' lines are counted per seed, the rest listed.
# Also: processes of the root, the child's allowed cores, journal names with times, exit.json, free space, memory.
# Writes nothing, signals nothing.
set -u
A=NDPNet-CL1330-T1-a01
R=/home/thsxw/cl1330_ndp_t1_$A
L="$R/admin/log.jsonl"
say() { echo "$(date '+%F %T') $*"; }
say "LOOK2 start $A"
ps -eo pid,ppid,psr,ni,pcpu,etime,rss,args | grep -F "$R/" | grep -v grep | cut -c1-150
for p in $(pgrep -f "$R/t1/t1_run.py"); do say "CHILD $p allowed=$(awk '/Cpus_allowed_list/{print $2}' /proc/$p/status) threads=$(ls /proc/$p/task | wc -l) vmhwm_kib=$(awk '/VmHWM/{print $2}' /proc/$p/status)"; done
if [ -f "$L" ]; then
  say "LOG lines=$(wc -l < "$L")"
  awk '
  function val(s, k,   i, r) {
    i = index(s, "\"" k "\": "); if (!i) return "-"
    r = substr(s, i + length(k) + 4)
    if (substr(r, 1, 1) == "\"") { r = substr(r, 2); return substr(r, 1, index(r, "\"") - 1) }
    if (match(r, /^[-0-9.eE+]+/)) return substr(r, 1, RLENGTH)
    return "?"
  }
  { t = val($0, "t"); gsub(/ /, "_", t); tag = val($0, "tag"); gsub(/ /, "_", tag); pol = val($0, "policy"); gsub(/ /, "_", pol)
    print val($0, "at_ns"), t, val($0, "seed"), val($0, "fit"), val($0, "seconds"), tag, pol, val($0, "steps") }' "$L" |
  awk '$2 == "fit_stage" || $2 == "policy_fit" { k = $2 " seed=" $3; n[k]++; last[k] = $1; next }
       { print }
       END { for (k in n) print last[k], "COUNT", k, "lines=" n[k] }' |
  while read -r ns st sd ft sc tg pl stp; do
    if [ "$st" = COUNT ]; then echo "  last $(date -d @$((ns / 1000000000)) '+%F %T') $sd $ft $sc"; continue; fi
    echo "  $(date -d @$((ns / 1000000000)) '+%F %T') $st seed=$sd fit=$ft seconds=$sc tag=$tg policy=$pl steps=$stp"
  done
else
  say "LOG none"
fi
for f in $(ls -tr "$R/journal"); do echo "  JOURNAL $(stat -c '%y' "$R/journal/$f" | cut -c1-19) $f"; done
[ -s "$R/admin/exit.json" ] && say "EXIT $(cat "$R/admin/exit.json")" || say "EXIT none"
say "HOME_AVAIL_KIB $(df -Pk /home | awk 'NR==2{print $4}') MEM_AVAIL_KIB $(awk '/MemAvailable/{print $2}' /proc/meminfo) LOAD $(cut -d' ' -f1-3 /proc/loadavg)"
say "LOOK2 end"
