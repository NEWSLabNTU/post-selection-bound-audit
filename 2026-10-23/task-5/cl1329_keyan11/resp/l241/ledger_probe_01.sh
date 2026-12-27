# Response tables, AutoBot and Wayformer ledgers: read-only probe on 241 (research 11, 2026-12-25).
# Order: 统筹 12-25 part 2 "各账本在哪、什么格式、读一遍多久，开工时报一行".  Prints names, sizes, digests, JSON key
# structure and array names/shapes/dtypes only; no array value, no label.  Opens only:
#   AutoBot: the three ledger dirs named in the CL436 formal config (FORMAL_CONFIG.json 1eca6e2d), their HEADER.json,
#            INDEX.json (first row's keys), ACTION_IDENTITIES.jsonl (first line's keys), one shard (member names).
#   Wayformer: the run's entry dir named in wf16/receipts.py (APP), its FILES.json and F.json (keys and short strings),
#            the code files wfledger/ledger.py and wayformer/sources.py (printed: code), the action-cache dir named in
#            wf16/physical.py (top-level names only).
# Writes nothing.  The label words are never opened: a path holding converted/truth/held-out is skipped, not opened.
set -u
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
echo "STEP host $(date '+%F %T %z')"
env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 OMP_NUM_THREADS=1 nice -n 19 taskset -c 8,11,15,16,17,18,21,22 "$PY" -I -B - <<'PYEOF'
import hashlib, json, os, sys, zipfile
import numpy as np
BAD = ('converted', 'truth', 'heldout', 'held_out', 'groundtruth', 'ground_truth', 'restricted')
def guard(p):
    low = p.lower()
    if any(w in low for w in BAD):
        raise SystemExit('STOP refused path ' + p)
    return p
def sha(p):
    h = hashlib.sha256()
    with open(guard(p), 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()
def shape(x, depth=0):
    if isinstance(x, dict):
        return {k: shape(v, depth + 1) for k, v in list(x.items())[:40]} if depth < 4 else '{%d keys}' % len(x)
    if isinstance(x, list):
        return ['list %d' % len(x), shape(x[0], depth + 1) if x else None]
    if isinstance(x, str):
        return x if len(x) <= 160 and ('/' in x or len(x) == 64) else 'str %d' % len(x)
    return type(x).__name__

print('== AutoBot')
AB = {'20261006': ('/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261006', '54f2277a5b8521217dc2f8d066ecbfa7f2c8d6f6ec33746932b5260d4e841fe1', 'a540ac6f084f4ca96a01b39f148b343a2d430fea234e9d567174e7492bb9dba9'),
      '20261007': ('/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261007', 'd1a0bd25ac81db95f7bac65dc919f5a87805a1f3e3580cb7baffa8eafca1f307', 'e312c05e1b2de6e4a1e1592887542d2357003989f69e6018c898ab6938b682eb'),
      '20261008': ('/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ledger_20261008', 'f9878fb40e41ceb8e990df0908bfb97f5c5599b08c2340ed969604a24d98165c', '377c0ffb857496769b7cd9d25ab4eb2c0deb10ac4451ff3859ffc6a93bdfa616')}
for s, (d, hh, ih) in AB.items():
    names = sorted(os.listdir(guard(d)))
    print('AB', s, 'dir', d, 'entries', names[:20], 'n', len(names))
    for n in names:
        p = os.path.join(d, n)
        if os.path.isfile(p):
            print('AB', s, 'file', n, os.path.getsize(p))
        else:
            sub = os.listdir(guard(p))
            print('AB', s, 'subdir', n, 'entries', len(sub))
    h = os.path.join(d, 'HEADER.json'); x = os.path.join(d, 'INDEX.json')
    print('AB', s, 'HEADER sha ok', sha(h) == hh, 'INDEX sha ok', sha(x) == ih)
    hd = json.load(open(h, encoding='utf-8'))
    print('AB', s, 'HEADER', json.dumps(shape(hd), sort_keys=True)[:1500])
    rows = json.load(open(x, encoding='utf-8'))
    print('AB', s, 'INDEX rows', len(rows), 'keys', sorted(rows[0]), 'actions_sum', sum(int(r['actions']) for r in rows))
    ai = os.path.join(d, 'ACTION_IDENTITIES.jsonl')
    if os.path.exists(ai):
        with open(ai, encoding='utf-8') as f:
            first = json.loads(f.readline())
        print('AB', s, 'ACTION_IDENTITIES first keys', json.dumps(shape(first), sort_keys=True)[:600])
    p = os.path.join(d, rows[0]['file'])
    with np.load(guard(p), allow_pickle=False) as z:
        print('AB', s, 'shard', rows[0]['file'], 'members', {k: (z[k].shape, str(z[k].dtype)) for k in z.files})
    tot = 0
    for r in rows:
        tot += os.path.getsize(os.path.join(d, r['file']))
    print('AB', s, 'shard_bytes_total', tot)

print('== Wayformer')
RUN = 'WF-O-CL1307-a01'
APP = '/home/thsxw/' + RUN + '.entry'
print('WF app entries', sorted(os.listdir(APP))[:60])
FP = os.path.join(APP, 'FILES.json')
print('WF FILES.json sha', sha(FP), 'want b1579d569a96ab3f9cebd90c76db4246ea9ef9dedeb45386dca5bab41be1173b')
files = json.load(open(FP, encoding='utf-8'))
print('WF FILES', json.dumps({k: v[:12] for k, v in sorted(files.items())}))
F = os.path.join(APP, 'F.json')
print('WF F.json sha', sha(F), 'want 02a50f672f30d8b7a92e2a2db90cf532145707a75098df613c78bb734248464e')
f = json.load(open(F, encoding='utf-8'))
print('WF F', json.dumps(shape(f), sort_keys=True)[:4000])
for rel in ('wfledger/ledger.py', 'wayformer/sources.py'):
    p = os.path.join(APP, rel)
    b = open(guard(p), 'rb').read()
    print('WF CODE', rel, len(b), hashlib.sha256(b).hexdigest(), 'manifest', files.get(rel))
    print('BEGIN_CODE', rel)
    sys.stdout.write(b.decode('utf-8'))
    print('\nEND_CODE', rel)
C = '/mnt/evo/thsxw/womd_eval/wf_p7_cl1020/action_cache'
names = sorted(os.listdir(guard(C)))
print('WF action_cache entries', len(names), names[:30])
PYEOF
echo "rc $?"
date '+DATE %F %T %z'
