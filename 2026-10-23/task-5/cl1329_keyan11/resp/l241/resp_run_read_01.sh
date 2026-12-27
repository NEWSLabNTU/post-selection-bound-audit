# Read-only (research 11, 2026-12-25): state of the AutoBot (r03, reader r2) and Wayformer (r02, reader r1) response
# runs on 241.  AutoBot and Wayformer values are not restricted; prints the runs' own output files.  Writes nothing.
set -u
echo "STEP host $(date '+%F %T %z')"
for W in /home/thsxw/cl1329_resp_r03 /home/thsxw/cl1329_resp_r02; do
  echo "== $W"
  for F in start_ns ab_end_ns end_ns ab_rc.txt wf_rc.txt; do
    if [ -f "$W/admin/$F" ]; then echo "$F $(cat "$W/admin/$F")"; fi
  done
  ps -eo pid,psr,ni,etime,rss,args | grep -F "$W/resp_run.py" | grep -v grep | cut -c1-160
done
echo "== AutoBot r03"
grep -v '^SELFTEST PASS' /home/thsxw/cl1329_resp_r03/admin/ab.txt
echo "== Wayformer r02"
grep -v '^SELFTEST PASS' /home/thsxw/cl1329_resp_r02/admin/wf.txt
date '+DATE %F %T %z'
