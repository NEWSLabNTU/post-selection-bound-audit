# Read-only look at the NDPNet T1 241 whole chain with the early seal, attempt r06 (research 11, 2026-12-24; SUPP03
# 43ab8a21 section 2).  Starts, stops and writes nothing.  Administrative only, as t1s_look.sh (12-23): own processes
# (pid, core, allowed cores, cpu, rss), progress stage counts and the last progress line (stage names, counters,
# seconds, memory; the log holds no values), each seed's progress lines, journal record names, the early-seal folder's
# file names, sizes and times (never their content), exit and result presence, sizes, memory.  Then S5: each lane's CPU
# share over 20 s; if the lane mean is below 0.70 of the before-launch mean given as $1, once more after 60 s, and
# SLOW_CONFIRMED if still below (the PC waiter then sends the separate stop script; this look stops nothing).  Then
# which processes sit on S5's cores 0, 1 and 3 now.
set -u
MB="${1:-1.000}"
A=NDPNet-T1-REHEARSAL-r06
R=/home/thsxw/cl1330_ndp_t1_$A
S5=/home/thsxw/cl1330_ndp_s5_E9-S5-125705-p01
HZ=$(getconf CLK_TCK)
date '+LOOK %F %T %z'
echo "== $A $( [ -d "$R" ] && echo present || echo absent )"
if [ -d "$R" ]; then
  for p in $(pgrep -f "$R/t1/"); do
    echo "PROC $p comm=$(cat /proc/$p/comm 2>/dev/null) psr=$(awk '{print $39}' /proc/$p/stat 2>/dev/null) allowed=$(awk '/Cpus_allowed_list/{print $2}' /proc/$p/status 2>/dev/null) threads=$(ls /proc/$p/task 2>/dev/null | wc -l) $(ps -o pcpu=,etime=,rss= -p $p 2>/dev/null | awk '{print "pcpu="$1, "etime="$2, "rss_kib="$3}')"
  done
  if [ -f "$R/admin/log.jsonl" ]; then
    echo "LOG lines=$(wc -l < "$R/admin/log.jsonl")"
    grep -o '"t": "[a-z_ ]*"' "$R/admin/log.jsonl" | sort | uniq -c | tr '\n' ' '; echo
    echo "LAST $(tail -n 1 "$R/admin/log.jsonl" | grep -o '"at_ns": [0-9]*\|"VmHWM": [0-9]*\|"VmRSS": [0-9]*\|"t": "[a-z_ ]*"\|"seed": [0-9a-z]*\|"fit": [0-9]*\|"tag": "[A-Za-z0-9_]*"\|"policy": "[A-Za-z_]*"\|"seconds": [0-9.]*' | tr '\n' ' ')"
    grep '"t": "seed start"\|"t": "seed written"\|"t": "timing"\|"t": "policies end"\|"t": "seed scored"\|"t": "policies start"' "$R/admin/log.jsonl" | cut -c1-900
  fi
  echo "JOURNAL $(ls -A "$R/journal" 2>/dev/null | grep -v '\.done$' | tr '\n' ' ')"
  if [ -d "$R/restricted/early_seal" ]; then
    find "$R/restricted/early_seal" -type f -printf 'SEALFILE %s %TY-%Tm-%Td %TH:%TM:%TS %P\n' | sort -k5
  else
    echo "SEALFOLDER none"
  fi
  if [ -s "$R/admin/exit.json" ]; then echo "EXIT $(cat "$R/admin/exit.json")"; else echo "EXIT none"; fi
  if [ -s "$R/admin/result.json" ]; then echo "RESULT present $(stat -c %s "$R/admin/result.json") bytes"; else echo "RESULT none"; fi
  if [ -d "$R/restricted" ]; then echo "RESTRICTED_BYTES $(du -sb "$R/restricted" | awk '{print $1}') FILES $(find "$R/restricted" -type f | wc -l)"; fi
fi
s5snap() { for p in $(pgrep -f "$S5/code/entry5.py"); do echo "$p $(awk '{print $14+$15, $39}' /proc/$p/stat 2>/dev/null)"; done; }
lanecpu() {
  local X Y
  X="$(s5snap | sort)"; sleep "$2"; Y="$(s5snap | sort)"
  join <(echo "$X") <(echo "$Y") | awk -v hz="$HZ" -v s="$2" -v tag="$1" '($5==0||$5==1||$5==3) && NF==5 {f=($4-$2)/hz/s; printf "LANECPU %s pid=%s core=%s share=%.3f\n", tag, $1, $5, f; t+=f; n++} END {printf "LANEMEAN %s n=%d mean=%.3f\n", tag, n, (n ? t/n : 0)}'
}
L1="$(lanecpu now 20)"
echo "$L1"
M1=$(echo "$L1" | awk '/^LANEMEAN/{sub("mean=","",$4); print $4}')
S=$(awk -v a="$M1" -v b="$MB" 'BEGIN{print (b > 0 && a < 0.70 * b) ? 1 : 0}')
if [ "$S" = 1 ]; then
  sleep 60
  L2="$(lanecpu again 20)"
  echo "$L2"
  M2=$(echo "$L2" | awk '/^LANEMEAN/{sub("mean=","",$4); print $4}')
  S=$(awk -v a="$M2" -v b="$MB" 'BEGIN{print (b > 0 && a < 0.70 * b) ? 1 : 0}')
  if [ "$S" = 1 ]; then echo "SLOW_CONFIRMED before=$MB now=$M1 again=$M2"; else echo "S5_RECOVERED before=$MB now=$M1 again=$M2"; fi
else
  echo "S5_OK before=$MB now=$M1"
fi
echo "ON_S5_CORES"
ps -eo pid,user,psr,ni,pcpu,comm --sort=-pcpu | awk 'NR>1 && ($3==0||$3==1||$3==3) && $5>1.0' | head -12
echo "LOAD $(cat /proc/loadavg)"
free -g | head -2 | tail -1
date '+DATE %F %T %z'
