# Read-only look at the NDPNet T1 241 short-step chains r03 and r04 (research 11, 2026-12-23).  Starts, stops and
# writes nothing.  Administrative only: processes, progress stage counts and the last progress line (stage names,
# counters, seconds, memory; the log holds no values), each seed's 'seed written' line, journal record names, exit and
# result presence, sizes, memory.  Never prints a journal record, joint.json or any output file content.
for A in NDPNet-T1-REHEARSAL-r03 NDPNet-T1-REHEARSAL-r04; do
  R=/home/thsxw/cl1330_ndp_t1_$A
  echo "== $A $( [ -d "$R" ] && echo present || echo absent )"
  [ -d "$R" ] || continue
  ps -eo pid,ppid,psr,pcpu,etime,rss,nlwp,args | grep -F "$R/t1/" | grep -v grep | awk '{print "PROC", $1, "psr="$3, "pcpu="$4, "etime="$5, "rss_kib="$6, "threads="$7, $9}'
  if [ -f "$R/admin/log.jsonl" ]; then
    echo "LOG lines=$(wc -l < "$R/admin/log.jsonl")"
    grep -o '"t": "[a-z_ ]*"' "$R/admin/log.jsonl" | sort | uniq -c | tr '\n' ' '; echo
    echo "LAST $(tail -n 1 "$R/admin/log.jsonl" | grep -o '"at_ns": [0-9]*\|"VmHWM": [0-9]*\|"VmRSS": [0-9]*\|"t": "[a-z_ ]*"\|"seed": [0-9a-z]*\|"fit": [0-9]*\|"tag": "[A-Za-z0-9_]*"\|"policy": "[A-Za-z_]*"\|"seconds": [0-9.]*' | tr '\n' ' ')"
    grep '"t": "seed start"\|"t": "seed written"\|"t": "timing"\|"t": "policies end"\|"t": "seed scored"' "$R/admin/log.jsonl" | cut -c1-900
  fi
  echo "JOURNAL $(ls -A "$R/journal" 2>/dev/null | grep -v '\.done$' | tr '\n' ' ')"
  if [ -s "$R/admin/exit.json" ]; then echo "EXIT $(cat "$R/admin/exit.json")"; else echo "EXIT none"; fi
  if [ -s "$R/admin/result.json" ]; then echo "RESULT present $(stat -c %s "$R/admin/result.json") bytes"; else echo "RESULT none"; fi
  if [ -d "$R/restricted" ]; then echo "RESTRICTED_BYTES $(du -sb "$R/restricted" | awk '{print $1}') FILES $(find "$R/restricted" -type f | wc -l)"; fi
done
echo "LOAD $(cat /proc/loadavg)"
free -g | head -2 | tail -1
date '+DATE %F %T %z'
