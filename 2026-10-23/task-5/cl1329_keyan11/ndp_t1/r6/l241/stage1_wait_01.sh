# Stage 1 wait (research 11, 2026-12-25): read-only; waits on 241 up to 75 min for the r08 rejoin chain started by
# stage1_01.sh (rejoin, compare, ties) to write admin/end_ns, then prints the same read block as stage 1.  Writes nothing.
set -u
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
R=/home/thsxw/cl1330_ndp_t1_NDPNet-T1-REHEARSAL-r08
RX=${R}_rejoin_r01
echo "STEP wait $(date '+%F %T')"
for i in $(seq 1 300); do
  if [ -s "$RX/admin/end_ns" ]; then break; fi
  sleep 15
done
for F in start_ns end_ns; do echo "$F $(cat "$RX/admin/$F" 2>/dev/null)"; done
echo "STEP read $(date '+%F %T')"
for F in rc compare_rc ties_rc; do echo "$F $(cat "$RX/admin/$F.txt" 2>/dev/null)"; done
if [ ! -s "$RX/admin/end_ns" ]; then echo "STILL_RUNNING"; ps -eo pid,etime,rss,args | grep -F "$RX/t1r" | grep -v grep | cut -c1-200; fi
"$PY" -I -B - "$RX/admin/result.json" <<'PYEOF'
import json, sys
try:
    r = json.load(open(sys.argv[1]))
except Exception as e:
    print('RESULT_JSON unreadable', type(e).__name__); sys.exit(0)
for k in ('status', 'error', 'journal', 'consumers', 'same_bytes_as_original', 'label_guard', 'peak_bytes'):
    print('R', k, json.dumps(r.get(k)))
j = r.get('judge') or {}
print('R judge ok', j.get('ok'), 'lines', len(j.get('lines') or []))
d = r.get('done') or {}
for k in ('primary', 'supplement', 'side21_error', 'files', 'blocks', 'projection', 'posthoc'):
    print('D', k, json.dumps(d.get(k)))
print('FILES', json.dumps({k: v[0] for k, v in (r.get('files') or {}).items()}))
PYEOF
tail -c 1200 "$RX/admin/child.txt"
echo "== compare"; cat "$RX/admin/compare.txt"
echo "== ties"; cat "$RX/admin/ties.txt"
date '+DATE %F %T %z'
