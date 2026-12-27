# Read-only look at the NDPNet T1 241 rehearsal roots r01 and r02 (research 11, 2026-12-23).  Starts, stops and
# writes nothing.  Administrative only: processes, log stage lines (no values), journal record names, exit and result
# presence, sizes, memory.  Never prints a journal record, joint.json or any output file content.
for A in NDPNet-T1-REHEARSAL-r01 NDPNet-T1-REHEARSAL-r02; do
  R=/home/thsxw/cl1330_ndp_t1_$A
  echo "== $A $( [ -d "$R" ] && echo present || echo absent )"
  [ -d "$R" ] || continue
  ps -eo pid,ppid,psr,pcpu,etime,rss,args | grep -F "$R/t1/" | grep -v grep | awk '{print "PROC", $1, "psr="$3, "pcpu="$4, "etime="$5, "rss_kib="$6, $8}'
  if [ -f "$R/admin/log.jsonl" ]; then
    echo "LOG lines=$(wc -l < "$R/admin/log.jsonl")"
    grep -o '"t": "[a-z_]*"' "$R/admin/log.jsonl" | sort | uniq -c | tr '\n' ' '; echo
    tail -n 1 "$R/admin/log.jsonl" | grep -o '"at_ns": [0-9]*\|"peak_bytes": [0-9]*\|"t": "[a-z_]*"\|"seed": [0-9]*' | tr '\n' ' '; echo
  fi
  echo "JOURNAL $(ls -A "$R/journal" 2>/dev/null | grep -v '\.done$' | tr '\n' ' ')"
  if [ -s "$R/admin/exit.json" ]; then echo "EXIT $(cat "$R/admin/exit.json")"; else echo "EXIT none"; fi
  if [ -s "$R/admin/result.json" ]; then echo "RESULT present $(stat -c %s "$R/admin/result.json") bytes"; else echo "RESULT none"; fi
  if [ -d "$R/restricted" ]; then echo "RESTRICTED_BYTES $(du -sb "$R/restricted" | awk '{print $1}') FILES $(find "$R/restricted" -type f | wc -l)"; fi
done
echo "LOAD $(cat /proc/loadavg)"
free -g | head -2 | tail -1
date '+DATE %F %T %z'
