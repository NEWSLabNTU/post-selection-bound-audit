# Read-only state of the B-ledger DenseTNT response run (research 11, 2026-12-25).  Prints the process line, the exit code
# file and the program's own stdout (stage names, times, digests only by its design); writes nothing.
W=/home/thsxw/cl1329_resp_dt_b02
date '+DATE %F %T %z'
ps -eo pid,ppid,psr,ni,etime,rss,args | grep -F "$W/resp_dt_b_02.py" | grep -v grep | cut -c1-160
echo "rc $(cat "$W/admin/dt_rc.txt" 2>/dev/null)"
if [ -s "$W/admin/end_ns" ]; then echo "ENDED"; else echo "STILL_RUNNING"; fi
grep -v '^SELFTEST\|^PROBE' "$W/admin/dt.txt"
ls -l "$W/densetnt" | grep -v '^total' | awk '{print "OUT", $1, $5, $9}'
