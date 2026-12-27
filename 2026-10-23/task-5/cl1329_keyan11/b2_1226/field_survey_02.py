"""Group 4 field survey (research 11, 2026-12-26; 241 only).  Prints key names, column names, types and lengths only;
no number, string value or identifier from any record is printed.  Reads: NDPNet T1 restricted/20261006/actions.jsonl
(first line only) and seed.json; AutoBot seed 20261006 ARM_GAINS.csv and window_quantities.csv (header lines only),
SEED_AGGREGATES.json (key paths under arms.per_fold), store_20261006.npz (array names, dtypes, shapes); Wayformer seed
06 REDUCED.bin through deep_02.wf_reduced (part names, the arm column names deep_02 assigns, row tuple lengths).
DenseTNT is not read (its records have the NDPNet layout; deep_sec4_01 reads both with one function).
Paths and pins come from deep_02.py (72d391a8..., loaded by digest from <W>).
usage: python -I -B field_survey_02.py <W>"""
import hashlib
import importlib.util
import json
import os
import sys

import numpy as np

DEEP_SHA = '72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2'
SEED = '20261006'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def shape_of(x, depth=0):
    if isinstance(x, dict):
        return 'dict[%d]' % len(x)
    if isinstance(x, list):
        return 'list[%d]' % len(x)
    return type(x).__name__


def walk(prefix, x, depth, out, maxd=3):
    out.append('%s %s' % (prefix, shape_of(x)))
    if depth >= maxd:
        return
    if isinstance(x, dict) and len(x) > 40:
        k = sorted(x, key=str)[0]
        walk(prefix + '.<one of %d keys>' % len(x), x[k], depth + 1, out, maxd)
    elif isinstance(x, dict):
        for k in sorted(x, key=str):
            walk(prefix + '.' + str(k), x[k], depth + 1, out, maxd)
    elif isinstance(x, list) and x and all(isinstance(v, dict) for v in x[:3]):
        walk(prefix + '[0]', x[0], depth + 1, out, maxd)


def main(W):
    p = os.path.join(W, 'deep_02.py')
    b = open(p, 'rb').read()
    assert sha(b) == DEEP_SHA
    spec = importlib.util.spec_from_file_location('deep02', p)
    D = importlib.util.module_from_spec(spec)
    sys.modules['deep02'] = D
    spec.loader.exec_module(D)
    cfg = D.CFG
    print('DEEP_02', DEEP_SHA)
    with open(os.path.join(cfg['NDP_ROOT'], 'restricted', SEED, 'actions.jsonl'), 'rb') as f:
        d = json.loads(f.readline())
    out = []
    walk('T1A', d, 0, out, 3)
    for line in out:
        print(line)
    if isinstance(d.get('F0-29'), dict):
        ot = d['F0-29'].get('other_totals')
        print('T1A_OTHER_TOTALS_KEYS', ','.join(sorted(ot)) if isinstance(ot, dict) else 'absent')
    with open(os.path.join(cfg['NDP_ROOT'], 'restricted', SEED, 'seed.json'), encoding='utf-8') as f:
        sj = json.load(f)
    out = []
    for k in ('profiles', 'summary', 'projection', 'controls'):
        if k in sj:
            walk('T1S.' + k, sj[k], 0, out, 3)
    for line in out[:400]:
        print(line)
    pa, pw, pg, ps = D.ab_files(cfg['AB_ROOT'], SEED)
    for path, tag in ((pa, 'AB_ARM_GAINS'), (pw, 'AB_WQ')):
        with open(path, encoding='utf-8') as f:
            head = f.readline().strip().split(',')
        print(tag, 'columns', len(head))
        for i in range(0, len(head), 8):
            print(tag, ','.join(head[i:i + 8]))
    with open(pg, encoding='utf-8') as f:
        agg = json.load(f)
    out = []
    walk('ABG', agg, 0, out, 2)
    for line in out:
        print(line)
    pf = agg.get('arms', {}).get('per_fold', {})
    for arm in sorted(pf):
        v = pf[arm]
        x = v[0] if isinstance(v, list) and v else v
        o2 = []
        walk('ABPF.' + arm, x, 0, o2, 3)
        for line in o2:
            print(line)
    with np.load(ps, allow_pickle=False) as z:
        for k in sorted(z.files):
            print('AB_STORE', k, z[k].dtype, z[k].shape)
    z = D.wf_reduced(cfg['WF_ROOT'], SEED)
    names = ('s', 'draw', 'prelog', 'zv', 'loss', 'pair', 'stats', 'mu', 'receipt', 'rows', 'arms', 'b7')
    for nm, part in zip(names, z):
        print('WF_PART', nm, shape_of(part) if not isinstance(part, np.ndarray) else 'ndarray %s %s' % (part.dtype, part.shape))
    print('WF_ARM_COLUMNS', ','.join(list(D.WF_ARMS) + list(D.WF_PAIRED)))
    rows = z[9]
    if rows is not None and len(rows):
        print('WF_ROW_TUPLE_LEN', len(rows[0]), 'types', ','.join(type(x).__name__ for x in rows[0]))
    stats = z[6]
    if isinstance(stats, dict):
        print('WF_STATS_KEYS', ','.join(sorted(map(str, stats))))
    zv = z[3]
    if isinstance(zv, dict):
        print('WF_ZV_KEYS', ','.join(sorted(map(str, zv))))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
