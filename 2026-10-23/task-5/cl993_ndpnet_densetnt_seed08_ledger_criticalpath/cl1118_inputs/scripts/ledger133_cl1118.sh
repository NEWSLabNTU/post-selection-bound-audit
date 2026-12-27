nvidia-smi --query-gpu=index,name,memory.used,utilization.gpu --format=csv,noheader
# CL1118 D-1, only reads on 133, one ledger per call: listing, size and time before and after, whole-file digest,
# receipt bytes, then one pass over every row of the closed ledger opened read-only and immutable (no side file).
# The pass compares the identity columns of each row with the shared action table; coordinates and scores are not read.
set -eu
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
case "$1" in
20261006|20261007) D=$W/ledger_densetnt_$1;;
20261008) D=/var/tmp/thsxw_dense08_root_20261211/ledger_densetnt_$1;;
*) exit 2;;
esac
F=$D/predictions.sqlite
echo "NOW $(date -Is) HOST $(hostname) SEED $1"
ls -la --time-style=full-iso "$D" | sed 's/^/BEFORE_LS /'
echo "BEFORE $(stat -c '%s %y %n' "$F")"
echo "RECEIPT_STAT $(stat -c '%s %y %n' "$D/receipt.json")"
echo "RECEIPT_SHA $(sha256sum "$D/receipt.json")"
echo "RECEIPT_B64 $(base64 -w 0 "$D/receipt.json")"
echo "HASH_START $(date -Is)"
echo "SHA $(nice -n 19 sha256sum "$F")"
echo "HASH_END $(date -Is)"
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=
cd "$W/entry"
nice -n 19 "$W/venv/bin/python" -B - "$F" "$1" <<'PY'
import collections, datetime, hashlib, itertools, json, sqlite3, sys
from pathlib import Path
from shared_actions import actions
W = Path('/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203')
db, seed = Path(sys.argv[1]), int(sys.argv[2])
now = lambda: datetime.datetime.now().astimezone().isoformat(timespec='seconds')
print('SCAN_START', now())
print('ACTION_CODE_SHA', hashlib.sha256((W / 'entry/shared_actions.py').read_bytes()).hexdigest())
raw = (W / 'native_v1/windows.jsonl').read_bytes()
print('TABLE_SHA', hashlib.sha256(raw).hexdigest())
table = {r['window_id']: r for r in map(json.loads, raw.decode().splitlines())}
c = sqlite3.connect(db.as_uri() + '?mode=ro&immutable=1', uri=True)
for k, sql in c.execute("select name,sql from sqlite_master order by name").fetchall():
    print('SCHEMA', json.dumps([k, sql]))
meta = {k: json.loads(v) for k, v in c.execute('select key,value from metadata')}
print('METADATA', json.dumps(meta))
kinds = collections.Counter(); seen = 0; rows = 0; wrong = collections.Counter(); examples = []; unknown = []
seen_ids = set()
cur = c.execute('select window_id,action,consumed_ids,outgoing,incoming,sdc_id,anchor,model,seed,checkpoint_sha256 from predictions order by window_id,action')
for wid, group in itertools.groupby(cur, key=lambda x: x[0]):
    seen += 1; seen_ids.add(wid); got = {}
    for x in group:
        rows += 1; kinds[x[1].split(':')[0]] += 1; got[x[1]] = (x[2], x[3], x[4])
        r = table.get(wid)
        if r is None: continue
        if x[5] != r['sdc_id'] or x[6] != 20: wrong['sdc or anchor'] += 1
        if x[7] != 'densetnt' or x[8] != seed or x[9] != meta['checkpoint_sha256']: wrong['model, seed or weight digest'] += 1
    r = table.get(wid)
    if r is None: unknown.append(wid); continue
    want = {k: (json.dumps(ids), o, i) for k, ids, o, i in actions(r)}
    if len(got) != r['actions']: wrong['window row count differs from the table'] += 1
    miss = set(want) - set(got); extra = set(got) - set(want); diff = [k for k in want if k in got and want[k] != got[k]]
    wrong['missing action'] += len(miss); wrong['extra action'] += len(extra); wrong['ids, outgoing or incoming differ'] += len(diff)
    if (miss or extra or diff) and len(examples) < 5: examples.append([wid, sorted(miss)[:3], sorted(extra)[:3], diff[:3]])
c.close()
print('ROWS', rows); print('WINDOWS', seen); print('KINDS', json.dumps(dict(sorted(kinds.items()))))
print('TABLE_WINDOWS', len(table)); print('TABLE_ACTIONS', sum(r['actions'] for r in table.values()))
print('WINDOWS_NOT_IN_TABLE', len(unknown)); print('TABLE_WINDOWS_NOT_IN_LEDGER', len(set(table) - seen_ids))
print('WRONG', json.dumps({k: v for k, v in sorted(wrong.items())})); print('EXAMPLES', json.dumps(examples))
print('SCAN_END', now())
PY
echo "AFTER $(stat -c '%s %y %n' "$F")"
ls -la --time-style=full-iso "$D" | sed 's/^/AFTER_LS /'
echo "END $(date -Is)"
