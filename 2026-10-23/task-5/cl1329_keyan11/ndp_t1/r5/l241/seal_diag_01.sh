# Read-only diagnosis of the r07 early-seal refusal on 241 (research 11, 2026-12-24); body = seal_diag_01.py verbatim.
# Production interpreter, nice 19, idle I/O, cores 4-7; prints key paths, kinds, lengths/shapes and counts only; writes nothing.
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
R=/home/thsxw/cl1330_ndp_t1_NDPNet-T1-REHEARSAL-r07
date "+START %F %T %z"
nice -n 19 ionice -c3 taskset -c 4-7 env -i OMP_NUM_THREADS=1 "$PY" -I -B - "$R" <<'PYEOF' 2>&1 | cut -c1-300
"""Read-only diagnosis of the r07 early-seal refusal (research 11, 2026-12-24).  seal36.write_seal refused all three
seeds with 'truth coordinates or per-frame errors in an item' (seal_why_01_call01.txt, #11416).  The seal's content is,
by design, the final private files without 'controls'.  This script walks r07's final private files with the same rule
as seal36.clean (BAD_KEYS; a list of exactly 30 numbers or 30 number pairs; an array with a 30-long axis) and prints
only WHERE it trips: the key path with list positions replaced by [*], the kind of hit, the container length or array
shape, and how many rows hit it.  No value, no key value, no window id is printed.  Writes nothing.
usage: <interpreter> -I -B seal_diag_01.py <root>"""
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

BAD_KEYS = frozenset({'gt', 'target', 'targets', 'paths', 'Y', 'M6', 'history', 'residual', 'xy'})
FRAMES = 30
SEEDS = ('20261006', '20261007', '20261008')


def num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def shape(x):
    """Shape of a rectangular nested list of numbers, else None."""
    if num(x):
        return ()
    if isinstance(x, list) and x:
        subs = [shape(v) for v in x]
        if subs[0] is not None and all(s == subs[0] for s in subs):
            return (len(x),) + subs[0]
    return None


def kname(k):
    """A field name as is; anything that may be an id (long, or with 4+ digits) as <key>."""
    k = str(k)
    return k if len(k) <= 20 and sum(c.isdigit() for c in k) < 4 else '<key>'


def walk(x, path, hits):
    if isinstance(x, dict):
        for k, v in x.items():
            if str(k) in BAD_KEYS:
                hits[(path + '.' + kname(k), 'bad key', '')] += 1
            walk(v, path + '.' + kname(k), hits)
    elif isinstance(x, list):
        if len(x) == FRAMES and all(num(v) for v in x):
            hits[(path, 'list of 30 numbers', '')] += 1
        elif len(x) == FRAMES and all(isinstance(v, list) and len(v) == 2 and all(map(num, v)) for v in x):
            hits[(path, 'list of 30 pairs', '')] += 1
        else:
            s = shape(x)
            if s is not None and FRAMES in s and len(s) > 1:
                hits[(path, 'nested list with a 30 axis', 'shape ' + 'x'.join(map(str, s)))] += 1
        for v in x:
            walk(v, path + '[*]', hits)


def main(root):
    out = Path(root) / 'restricted'
    for seed in SEEDS:
        d = out / seed
        hits = Counter()
        rows = 0
        with (d / 'actions.jsonl').open('rb') as f:
            for line in f:
                walk(json.loads(line), 'row', hits)
                rows += 1
        meta = json.loads((d / 'seed.json').read_bytes())
        walk({k: v for k, v in meta.items() if k != 'controls'}, 'seed.json', hits)
        ctl = Counter()
        walk(meta.get('controls'), 'seed.json.controls', ctl)
        with np.load(d / 'components.npz', allow_pickle=False) as z:
            for name in z.files:
                a = z[name]
                if FRAMES in a.shape:
                    hits[('components.' + name, 'array with a 30 axis', 'shape ' + 'x'.join(map(str, a.shape)))] += 1
        print('SEED', seed, 'rows', rows, 'hit_patterns', len(hits), 'controls_hit_patterns (not sealed)', len(ctl))
        for (path, kind, extra), n in sorted(hits.items()):
            print('HIT', seed, path, '|', kind, '|', extra, '| count', n)
    print('DIAG_END')


if __name__ == '__main__':
    main(sys.argv[1])
PYEOF
date "+DATE %F %T %z"
