# Read-only (research 11, 2026-12-25): state of the Wayformer (r02) and DenseTNT (dt01) response runs, as state_all_01,
# plus the digests of two code files of the NDPNet T1 first-read root (code/FILES.json and the package projected.py)
# for the rejoin report's diff disclosure.  Opens no data file; writes nothing.
set -u
echo "STEP host $(date '+%F %T %z')"
C=/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01/code
sha256sum "$C/FILES.json" "$C/tree/cl436_womd_reader_implementation/k31_cl1027/cl1114_h/projection/projected.py" 2>&1
W=/home/thsxw/cl1329_resp_r02
echo "== Wayformer r02"
for F in end_ns wf_rc.txt; do if [ -f "$W/admin/$F" ]; then echo "$F $(cat "$W/admin/$F")"; fi; done
ps -eo pid,psr,ni,etime,rss,args | grep -F "$W/resp_run.py" | grep -v grep | cut -c1-120
grep -E '^(SEED [0-9]+ seconds|OPENED_COUNT|OPENED_OUTSIDE|FILE |rc |STOP|Traceback)' "$W/admin/wf.txt" | cut -c1-200
D=/home/thsxw/cl1329_resp_dt01
echo "== DenseTNT dt01"
for F in end_ns dt_rc.txt; do if [ -f "$D/admin/$F" ]; then echo "$F $(cat "$D/admin/$F")"; fi; done
ps -eo pid,psr,ni,etime,rss,args | grep -F "$D/" | grep -v grep | cut -c1-120
grep -E '^(SEED|CROSS|OPENED|FILE|ERROR|STOP)' "$D/admin/dt.txt" | cut -c1-200
date '+DATE %F %T %z'
