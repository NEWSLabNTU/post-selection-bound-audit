# Read-only (research 11, 2026-12-25): free space on /home, and the state of the Wayformer (r02) and DenseTNT (dt01)
# response runs on 241.  DenseTNT's log prints no values by design (resp_dt.py 3665120b); only its last lines are shown.
set -u
echo "STEP host $(date '+%F %T %z')"
df -B1 /home /mnt/evo | cut -c1-120
W=/home/thsxw/cl1329_resp_r02
echo "== Wayformer r02"
for F in end_ns wf_rc.txt; do if [ -f "$W/admin/$F" ]; then echo "$F $(cat "$W/admin/$F")"; fi; done
ps -eo pid,psr,ni,etime,rss,args | grep -F "$W/resp_run.py" | grep -v grep | cut -c1-120
grep -E '^(SEED [0-9]+ seconds|OPENED_COUNT|OPENED_OUTSIDE|FILE |rc |STOP|Traceback)' "$W/admin/wf.txt" | cut -c1-200
D=/home/thsxw/cl1329_resp_dt01
echo "== DenseTNT dt01"
ls "$D/admin" 2>&1 | tr '\n' ' '; echo
for F in end_ns rc.txt dt_rc.txt; do if [ -f "$D/admin/$F" ]; then echo "$F $(cat "$D/admin/$F")"; fi; done
ps -eo pid,psr,ni,etime,rss,args | grep -F "$D/" | grep -v grep | cut -c1-120
tail -n 12 "$D/admin/dt.txt" | cut -c1-200
date '+DATE %F %T %z'
