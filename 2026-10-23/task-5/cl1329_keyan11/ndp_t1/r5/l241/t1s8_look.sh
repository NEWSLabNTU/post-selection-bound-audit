# Read-only look at the NDPNet T1 241 rehearsal chain r08 (and r09 if its supervisor ever starts it) (research 11,
# 2026-12-24; owner ruling ORDER_OWNER_R07_NOW_20261224.md).  Starts, stops and writes nothing.  Administrative only, as
# t1s7_look.sh: the supervisor process and the last lines of its record (its S5 readings and decisions; the supervisor
# itself stops the chain by the rule, this look never does), own chain processes (pid, core, allowed cores, cpu, rss),
# progress stage counts and the last progress line (stage names, counters, seconds, memory; the log holds no values),
# each seed's main progress lines, journal record names, the early-seal folder's file names, sizes and times (never
# their content), exit and result presence, sizes, memory, the processes on S5's cores 0, 1 and 3.
set -u
date '+LOOK %F %T %z'
echo "SUP alive=$(pgrep -f 'cl1330_ndp_t1_NDPNet-T1-REHEARSAL-r08/launch/sup\.sh' | paste -sd' ')"
for A in NDPNet-T1-REHEARSAL-r08 NDPNet-T1-REHEARSAL-r09; do
  R=/home/thsxw/cl1330_ndp_t1_$A
  echo "== $A $( [ -d "$R" ] && echo present || echo absent )"
  [ -d "$R" ] || continue
  if [ -f "$R/launch/sup.txt" ]; then
    echo "SUPLINES $(wc -l < "$R/launch/sup.txt")"
    grep -E ' (ATTEMPT|WAIT|WAIT_CORES|WAIT_CORES_AFTER_BASE|S5_BASE|CPUS|SESSION|REFUSAL|AFTER_REFUSALS|DRY|DRY_OK|AFTER_DRY|LAUNCHED|CHILD|CHECK|LANEMEAN|S5_SLOWER_TWICE|S5_SLOWER_OWN_RUN_STOPPED|OWN|EXIT|NO_MORE_CONTENTION|S5_ALL_EXITED|CHAIN_END|STOP|SUP_END|UNPACK_OK) ' "$R/launch/sup.txt" | tail -n 14 | cut -c1-400
  fi
  for p in $(pgrep -f "$R/t1/"); do
    echo "PROC $p comm=$(cat /proc/$p/comm 2>/dev/null) psr=$(awk '{print $39}' /proc/$p/stat 2>/dev/null) allowed=$(awk '/Cpus_allowed_list/{print $2}' /proc/$p/status 2>/dev/null) threads=$(ls /proc/$p/task 2>/dev/null | wc -l) $(ps -o pcpu=,etime=,rss= -p $p 2>/dev/null | awk '{print "pcpu="$1, "etime="$2, "rss_kib="$3}')"
  done
  if [ -f "$R/admin/log.jsonl" ]; then
    echo "LOG lines=$(wc -l < "$R/admin/log.jsonl")"
    grep -o '"t": "[a-z_ ]*"' "$R/admin/log.jsonl" | sort | uniq -c | tr '\n' ' '; echo
    echo "LAST $(tail -n 1 "$R/admin/log.jsonl" | grep -o '"at_ns": [0-9]*\|"VmHWM": [0-9]*\|"VmRSS": [0-9]*\|"t": "[a-z_ ]*"\|"seed": [0-9a-z]*\|"fit": [0-9]*\|"tag": "[A-Za-z0-9_]*"\|"policy": "[A-Za-z_]*"\|"seconds": [0-9.]*' | tr '\n' ' ')"
    grep '"t": "seed start"\|"t": "seed written"\|"t": "timing"\|"t": "policies end"\|"t": "seed scored"\|"t": "policies start"' "$R/admin/log.jsonl" | cut -c1-600
  fi
  echo "JOURNAL $(ls -A "$R/journal" 2>/dev/null | grep -v '\.done$' | tr '\n' ' ')"
  if [ -d "$R/restricted/early_seal" ]; then
    find "$R/restricted/early_seal" -type f -printf 'SEALFILE %s %TY-%Tm-%Td %TH:%TM:%TS %P\n' | sort -k5
  else
    echo "SEALFOLDER none"
  fi
  if [ -s "$R/admin/exit.json" ]; then echo "EXIT $(cat "$R/admin/exit.json")"; else echo "EXIT none"; fi
  if [ -s "$R/admin/result.json" ]; then echo "RESULT present $(stat -c %s "$R/admin/result.json") bytes"; else echo "RESULT none"; fi
done
echo "ON_S5_CORES"
ps -eo pid,user,psr,ni,pcpu,comm --sort=-pcpu | awk 'NR>1 && ($3==0||$3==1||$3==3) && $5>1.0' | head -12
echo "LOAD $(cat /proc/loadavg)"
free -g | head -2 | tail -1
date '+DATE %F %T %z'
