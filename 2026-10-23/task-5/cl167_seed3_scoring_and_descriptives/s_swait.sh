N=/home/thsxw/cl131/formal_s20261008/cl167/scoring; n=0; while ps -p $(cat $N/run.pid) > /dev/null && [ $n -lt 160 ]; do sleep 15; n=$((n+1)); done
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Iseconds
N=/home/thsxw/cl131/cl151_scoring
if ps -p $(cat $N/run.pid) > /dev/null; then echo RUNNING; ps -eo pid,etime,rss,args | grep "cl131.scoring --ledger" | grep -v grep | cut -c1-40; else echo NOT_RUNNING; cat $N/scoring.rc; grep -E "Elapsed|Maximum resident|Exit status|signal" $N/scoring.time; fi
echo "stderr_bytes=$(wc -c < $N/scoring.stderr)"; tail -c 1500 $N/scoring.stderr
ls -la $N/out 2>/dev/null | cut -c30-
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Iseconds
N=/home/thsxw/cl131/formal_s20261008/cl167/scoring
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
cat $N/scoring.rc
nice -n 19 $PY -I -B - <<'PY'
import csv, json, collections, sys
csv.field_size_limit(sys.maxsize)
N='/home/thsxw/cl131/formal_s20261008/cl167/scoring/out'
with open(N + '/windows.csv', newline='') as f:
    r = csv.DictReader(f)
    rows = [(x['window_id'], x['scorable']) for x in r]
bad = [w for w, s in rows if s != 'True']
print('windows_rows', len(rows), 'unique', len({w for w, _ in rows}), 'scorable_not_true', len(bad), bad[:20])
led = {json.loads(l)['window_id']: json.loads(l)['n_actions'] for l in open('/home/thsxw/cl131/formal_s20261008/ledger/LEDGER.jsonl')}
cnt = collections.Counter()
with open(N + '/actions.csv', newline='') as f:
    r = csv.reader(f)
    head = next(r)
    k = head.index('window_id')
    for x in r:
        cnt[x[k]] += 1
tot = sum(cnt.values())
diff = [w for w in set(led) | set(cnt) if led.get(w) != cnt.get(w)]
print('actions_rows', tot, 'windows_in_actions', len(cnt), 'ledger_windows', len(led), 'ledger_actions', sum(led.values()), 'per_window_mismatch', len(diff), diff[:10])
PY
sha256sum $N/out/actions.csv $N/out/windows.csv $N/out/SUMMARY.json; stat -c '%s %n' $N/out/actions.csv; wc -l < $N/out/actions.csv
echo === end
