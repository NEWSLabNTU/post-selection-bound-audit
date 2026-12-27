# Stage 1 look (research 11, 2026-12-25): read-only.  The r08 rejoin process (my own, root ..._r08_rejoin_r01): alive,
# elapsed, RSS, CPU; files in its admin/journal/restricted (names, sizes, times); child.txt tail (stage words only).
# For timing, the original r08 run's log.jsonl: stage name, time and seconds fields only, from the last seed's
# 'written' on (no value field printed).  Writes nothing.
set -u
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
R=/home/thsxw/cl1330_ndp_t1_NDPNet-T1-REHEARSAL-r08
RX=${R}_rejoin_r01
echo "STEP host $(date '+%F %T %z')"
ps -eo pid,ppid,psr,ni,etime,time,rss,args | grep -F "$RX/" | grep -v grep | cut -c1-220
for D in admin journal restricted restricted/endpoint_aggregates launch; do
  echo "== $D"; ls -la --time-style=+%T "$RX/$D" 2>/dev/null | awk 'NR>1{print $5, $6, $7}'
done
echo "== child tail"; tail -c 800 "$RX/admin/child.txt" 2>/dev/null | tr -d '0-9' | tail -5
echo "== original r08 log after the last seed"
"$PY" -I -B - "$R/admin/log.jsonl" <<'PYEOF'
import json, sys
rows = []
for line in open(sys.argv[1], encoding='utf-8'):
    try:
        d = json.loads(line)
    except Exception:
        continue
    rows.append(d)
keep = ('time', 'stage', 'seed', 'seconds', 'tag', 'policy')
start = 0
for i, d in enumerate(rows):
    if d.get('stage') in ('seed written', 'written') or 'written' in str(d.get('stage', '')):
        start = i
for d in rows[max(0, start - 1):]:
    print(' '.join('%s=%s' % (k, d.get(k)) for k in keep if k in d))
print('rows', len(rows))
PYEOF
date '+DATE %F %T %z'
