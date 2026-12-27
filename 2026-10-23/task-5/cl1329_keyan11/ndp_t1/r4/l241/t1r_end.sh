# Read-only end readout of the NDPNet T1 rehearsal roots on 241 (research 11, 2026-12-23).  Prints for r01, r02 and
# the recovery root (if present): exit record, the worker's result file (status fields only by construction: stages,
# handoff states, judge status lines, file sizes, peak memory, label-guard lists), log stage counts, disk use; and
# the export status lines.  Prints no output value of any seed.  Writes nothing, stops nothing.
set -u
A1=NDPNet-T1-REHEARSAL-r01
A2=NDPNet-T1-REHEARSAL-r02
R1=/home/thsxw/cl1330_ndp_t1_$A1
R2=/home/thsxw/cl1330_ndp_t1_$A2
RX=${R1}_rejoin_r01
RF=/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01
for R in "$R1" "$R2"; do
  echo "== $R"
  ps -eo pid,psr,pcpu,etime,rss,args | grep -F "$R/" | grep -v grep | awk '{printf "PROC %s psr=%s pcpu=%s etime=%s rss_kib=%s\n",$1,$2,$3,$4,$5}'
  echo "EXIT $(cat "$R/admin/exit.json" 2>/dev/null || echo none)"
  echo "LOG_STAGES $(grep -o '"t": "[a-z0-9 _-]*"' "$R/admin/log.jsonl" 2>/dev/null | sort | uniq -c | tr '\n' ' ')"
  echo "JOURNAL $(ls -A "$R/journal" 2>/dev/null | grep -v '\.done$' | tr '\n' ' ')"
  echo "DU restricted=$(du -sb "$R/restricted" 2>/dev/null | awk '{print $1}') journal=$(du -sb "$R/journal" 2>/dev/null | awk '{print $1}') root=$(du -sb "$R" 2>/dev/null | awk '{print $1}')"
  if [ -s "$R/admin/result.json" ]; then echo "RESULT"; head -c 12000 "$R/admin/result.json"; echo; else echo "RESULT none"; fi
  echo "NDPX_OUT $(head -c 200 "$R/admin/ndpx.out" 2>/dev/null | tr '\n' ' ')"
  echo "NDPX_FILE $(stat -c %s "$R/admin/ndpx.json" 2>/dev/null || echo none)"
done
if [ -d "$RX" ]; then
  echo "== $RX"
  ps -eo pid,psr,pcpu,etime,rss,args | grep -F "$RX/" | grep -v grep | awk '{printf "PROC %s psr=%s pcpu=%s etime=%s rss_kib=%s\n",$1,$2,$3,$4,$5}'
  echo "RC $(cat "$RX/admin/rc.txt" 2>/dev/null || echo none) START_NS $(cat "$RX/admin/start_ns" 2>/dev/null) END_NS $(cat "$RX/admin/end_ns" 2>/dev/null)"
  echo "JOURNAL $(ls -A "$RX/journal" 2>/dev/null | grep -v '\.done$' | tr '\n' ' ')"
  echo "DU restricted=$(du -sb "$RX/restricted" 2>/dev/null | awk '{print $1}') root=$(du -sb "$RX" 2>/dev/null | awk '{print $1}')"
  if [ -s "$RX/admin/result.json" ]; then echo "RESULT"; head -c 6000 "$RX/admin/result.json"; echo; else echo "RESULT none"; fi
  tail -c 1500 "$RX/admin/child.txt" 2>/dev/null
fi
echo "REAL_ROOT $( [ -e "$RF" ] && echo EXISTS || echo ABSENT )"
echo "LOAD $(cat /proc/loadavg)"
free -g | head -2
date '+DATE %F %T %z'
