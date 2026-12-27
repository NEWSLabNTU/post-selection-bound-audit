# Response tables, Wayformer ledger: second read-only probe on 241 (research 11, 2026-12-25).
# Prints: the three ledger paths from F.json (path + '/ledger'), each ledger dir's top-level names and sizes, the
# digests of its HEADER.json/INDEX.json against F.json, the HEADER keys, the first INDEX row's keys and action kinds
# (no values), one shard's member names/shapes/dtypes, the code of wfledger/history.py and wfledger/storage.py.
# Writes nothing; opens no label (paths with a truth word are refused before opening).
set -u
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
echo "STEP host $(date '+%F %T %z')"
env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 OMP_NUM_THREADS=1 nice -n 19 taskset -c 8,11,15,16,17,18,21,22 "$PY" -I -B - <<'PYEOF'
import collections, hashlib, json, os, sys
import numpy as np
BAD = ('converted', 'truth', 'heldout', 'held_out', 'groundtruth', 'ground_truth', 'restricted')
def guard(p):
    if any(w in p.lower() for w in BAD):
        raise SystemExit('STOP refused path ' + p)
    return p
def sha(p):
    h = hashlib.sha256()
    with open(guard(p), 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()
APP = '/home/thsxw/WF-O-CL1307-a01.entry'
F = json.load(open(os.path.join(APP, 'F.json'), encoding='utf-8'))
for s in sorted(F):
    f = F[s]
    d = os.path.join(f['path'], 'ledger')
    print('WF', s, 'path', f['path'], 'ledger', d, 'exists', os.path.isdir(d))
    print('WF', s, 'path entries', sorted(os.listdir(guard(f['path'])))[:20])
    names = os.listdir(guard(d))
    npz = [n for n in names if n.endswith('.npz')]
    other = sorted(n for n in names if not n.endswith('.npz'))
    print('WF', s, 'ledger npz', len(npz), 'other', other)
    hs, xs = sha(os.path.join(d, 'HEADER.json')), sha(os.path.join(d, 'INDEX.json'))
    print('WF', s, 'HEADER ok', hs == f['header']['ledger/HEADER.json'], 'INDEX ok', xs == f['header']['ledger/INDEX.json'])
    hd = json.load(open(os.path.join(d, 'HEADER.json'), encoding='utf-8'))
    print('WF', s, 'HEADER keys', sorted(hd), 'schema', hd.get('schema'), 'store', hd.get('store'), 'K', hd.get('K'),
          'slots', hd.get('slots'), 'packing', hd.get('packing'))
    ix = json.load(open(os.path.join(d, 'INDEX.json'), encoding='utf-8'))
    rows = ix['windows']
    print('WF', s, 'INDEX windows', len(rows), 'row keys', sorted(rows[0]))
    kinds = collections.Counter(a['kind'] for r in rows for a in r['actions'])
    print('WF', s, 'action kinds', dict(kinds), 'first action keys', sorted(rows[0]['actions'][0]))
    tot = sum(os.path.getsize(os.path.join(d, r['window_id'] + '.npz')) for r in rows)
    print('WF', s, 'shard bytes total', tot)
    p = os.path.join(d, rows[0]['window_id'] + '.npz')
    print('WF', s, 'shard sha ok', sha(p) == rows[0]['shard_sha256'])
    with np.load(guard(p), allow_pickle=False) as z:
        print('WF', s, 'shard members', {k: (z[k].shape, str(z[k].dtype)) for k in z.files}, 'actions', len(rows[0]['actions']))
for rel in ('wfledger/history.py', 'wfledger/storage.py', 'wfledger/adapter.py'):
    p = os.path.join(APP, rel)
    b = open(guard(p), 'rb').read()
    print('WF CODE', rel, len(b), hashlib.sha256(b).hexdigest())
    print('BEGIN_CODE', rel)
    sys.stdout.write(b.decode('utf-8'))
    print('\nEND_CODE', rel)
PYEOF
echo "rc $?"
date '+DATE %F %T %z'
