# NDPNet WOMD T1, main board note d814078a item 2: non-finite N6_threshold of seed 20261008 by kind and by fold.
# Coordinator 12-25: read only /home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01/restricted/20261008/actions.jsonl, counts only, no per-window value, no truth,
# nothing written in the original root.  Embedded program: count609_01.py sha256 abf1046028bfc645341d79e4eda3de2ad21e559d658b7b0e94fcd8f88cd0c2ba
set -u
umask 077
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
ENVV="env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 USER=thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1"
echo "STEP host $(hostname) $(date '+%F %T %z')"
cd /home/thsxw || exit 3
nice -n 19 taskset -c 8,11,15,16,17,18,21,22 $ENVV "$PY" -I -B - "/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01/restricted/20261008/actions.jsonl" "/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01" <<'PYEOF'
"""Item 2 of the main board note d814078a: the non-finite N6_threshold of seed 20261008, counted by kind and by fold
(research 11, 2026-12-25).  Order: coordinator 12-25 (ORDER_TONGCHOU_ITEM2_RULER_ORDER_20261225.md section 2):
"只读 restricted/20261008/actions.jsonl 这一个文件，只按种类和按折计数，不出逐窗的值，不读真值，原目录不写".

Opens that one file read-only (O_NOFOLLOW), parses each row, and counts, from row['F0-29']['N6_threshold'] and
row['fold'] only:
  COUNT  rows, None, finite numbers, and the strings 'inf', '-inf', 'nan' (win35._num), any other string, any other type;
  FOLD   per fold id the same counts, and the number of distinct finite values in that fold (a count, the values are
         not printed; win35 writes one tau per outer fold, so it should be 1 where a fold has finite values).
No window id, no value, no row is printed.  Before the file: a self-test on synthetic rows must give its known counts,
and a mutant (one 'inf' turned into 'nan') must be told apart.  A Python audit hook records every open under the given
root prefix; exactly the one file must appear.  The file's size, inode and mtime are taken before and after; its
SHA-256 is computed from the bytes read.  Writes nothing.
usage: python -I -B count609_01.py <actions.jsonl path> <root prefix for the open record>"""
import hashlib
import json
import math
import os
import sys
from collections import Counter, defaultdict

PATH, PREFIX = sys.argv[1], sys.argv[2]
VIEW, FIELD = 'F0-29', 'N6_threshold'
KINDS = ('inf', '-inf', 'nan')
CLASSES = ('none', 'finite') + KINDS + ('other_string', 'other')
opened = []


def hook(event, args):
    if event == 'open' and args and isinstance(args[0], (str, bytes)):
        p = os.fsdecode(args[0])
        if p.startswith(PREFIX):
            opened.append(p)


sys.addaudithook(hook)


def classify(v):
    if v is None:
        return 'none'
    if isinstance(v, str):
        return v if v in KINDS else 'other_string'
    if type(v) in (int, float) and math.isfinite(v):
        return 'finite'
    return 'other'


def count(lines):
    total = Counter()
    byfold = defaultdict(Counter)
    distinct = defaultdict(set)
    for line in lines:
        if not line.strip():
            continue
        row = json.loads(line)
        f = row['fold']
        f = f if type(f) is int else 'non_int'
        c = classify(row[VIEW][FIELD])
        total['rows'] += 1
        total[c] += 1
        byfold[f][c] += 1
        if c == 'finite':
            distinct[f].add(float(row[VIEW][FIELD]))
    return total, byfold, {f: len(s) for f, s in distinct.items()}


def synth(kinds):
    rows = []
    for i, (fold, v) in enumerate(kinds):
        rows.append(json.dumps({'id': 'x%d' % i, 'fold': fold, VIEW: {FIELD: v, 'N6_projection': 0.1}}))
    return rows


def selftest():
    base = [(0, 0.5), (0, 0.5), (0, None), (1, 'inf'), (1, 'inf'), (1, None), (2, 0.25), (2, '-inf'), (3, 'nan'),
            (3, 'x'), (3, True)]
    t, b, d = count(synth(base))
    want = Counter(rows=11, none=2, finite=3, inf=2, **{'-inf': 1}, nan=1, other_string=1, other=1)
    ok = (t == want and b[1] == Counter(inf=2, none=1) and b[0] == Counter(finite=2, none=1) and d == {0: 1, 2: 1})
    mutant = list(base)
    mutant[3] = (1, 'nan')
    t2, b2, _ = count(synth(mutant))
    told = t2 != t and b2[1] != b[1]
    return ok, told


def stat(p):
    s = os.stat(p, follow_symlinks=False)
    return '%d %d %d' % (s.st_size, s.st_ino, s.st_mtime_ns)


ok, told = selftest()
print('SELFTEST', 'PASS' if ok else 'FAIL', flush=True)
print('MUTANT', 'DETECTED' if told else 'MISSED', flush=True)
if not (ok and told):
    sys.exit(2)
before = stat(PATH)
h = hashlib.sha256()
fd = os.open(PATH, os.O_RDONLY | getattr(os, 'O_NOFOLLOW', 0) | getattr(os, 'O_CLOEXEC', 0) | getattr(os, 'O_BINARY', 0))
with os.fdopen(fd, 'rb') as fh:
    def lines():
        for line in fh:
            h.update(line)
            yield line
    total, byfold, distinct = count(lines())
after = stat(PATH)
print('FILE_SHA256 %s' % h.hexdigest(), flush=True)
print('STAT_SAME %s' % ('yes' if before == after else 'no'), flush=True)
print('OPENED %d %s' % (len(opened), ' '.join(opened)), flush=True)
print('COUNT ' + ' '.join('%s=%d' % (k, total[k]) for k in ('rows',) + CLASSES), flush=True)
for f in sorted(byfold, key=lambda x: (type(x) is not int, x if type(x) is int else 0)):
    c = byfold[f]
    print('FOLD %s %s distinct_finite=%d' % (f, ' '.join('%s=%d' % (k, c[k]) for k in CLASSES), distinct.get(f, 0)),
          flush=True)
print('FOLDS %d' % len(byfold), flush=True)
print('END', flush=True)
PYEOF
echo "RC $?"
date '+DATE %F %T %z'
