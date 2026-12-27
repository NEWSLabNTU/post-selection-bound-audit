"""What must be refused, and what a fault must not touch. Starts from sealed made-up seeds; nothing is read again.
Usage: run_refuse40.py <new folder> <folder that holds the seed folders>"""
import copy
import json
import sys
from pathlib import Path

import made40 as d
import numpy as np
import check_extra40
import check_records40
import check_statistics31
import fields31
import projection39
import profile39
import endpoint40
import staged_r10 as staged
import mtr_sink40 as sink
import mtr_parent29
import paper29
import run_sink_r1 as base
from fit29 import dual, executed29

out, runs = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(parents=True)
J = lambda p: json.loads(Path(p).read_bytes())
N = sink.NAMES
good = [runs / x for x in ('s06', 's07', 's08')]
ARMS = ('F', 'F_product', 'F_statistics', 'C', 'C_product')
ALL = ARMS + ('F_acted', 'F_projection', 'F_profile', 'F_endpoint', 'C_profile')


def joint(folders, change=lambda f, arm, b: b, state='receipts.json'):
    """state='finished.json': a seed that the parent finished later; its new records stand in <folder>/later."""
    parts = {}
    for f in folders:
        done = state if (f / state).exists() else 'receipts.json'
        place = lambda arm: f / arm if (f / arm).exists() or done == 'receipts.json' else f / 'later' / arm
        x = staged.restore(J(f / done)['handed'], lambda arm: change(f, arm, place(arm).read_bytes()), d.index)
        parts[x.seed] = x
    r = staged.combined(parts, d.ids, d.draws, d.index)
    staged.beside(r, parts, d.ids)
    return r, staged.paired(r, parts, d.draws), parts


def write(name, r, p, refuse=(), interrupt=(), fail=(), offered=d.SEEDS):
    origin = base.Origin(out / name, refuse=refuse, interrupt=interrupt)
    ticks = iter(range(1000, 2000))
    try:
        rc = sink.finish(r, dual.COLUMNS, paper29, mtr_parent29, origin, base.Store(fail), lambda: next(ticks),
                         offered=offered, paired=p)[0]
    except KeyboardInterrupt:
        rc = 'interrupt passed on'
    return rc, origin.root, J(origin.root / N['exit'])


HAVE = {}


def accepted(root, folders, state='receipts.json'):
    """check_extra40 on one folder. The repeated joint step of the same three seeds is kept."""
    seeds = []
    for f in folders:
        done = state if (f / state).exists() else 'receipts.json'
        seeds.append((J(f / done)['handed'], [f] + [f / 'later'] * (done == 'finished.json')))
    offered = json.loads((root / N['certificate']).read_bytes())['seeds'] if (root / N['certificate']).exists() else {}
    key = str((sorted(offered), seeds))
    if key not in HAVE:
        try:
            HAVE[key] = check_extra40.rebuild(seeds, [int(x) for x in offered])
        except Exception:
            HAVE[key] = None
    return check_extra40.verdict(root, seeds, HAVE[key])


four = lambda root: [d.H((root / N[k]).read_bytes()) for k in ('primary', 'supplement', 'certificate', 'statistics')]
r, p, parts = joint(good)
rc, root, e = write('ok', r, p)
main = four(root)
d.check('0 good: status, acceptance', (rc, accepted(root, good)[:2]), (0, (2, [])))
body = {k: J(root / N[k]) for k in ('projection', 'profile', 'endpoint')}
exit_ok = e
a, b, c = d.SEEDS
s6, s7 = str(a), str(b)
ends = lambda f: json.loads((f / 'F_endpoint').read_bytes().partition(b'\n')[0])['document']
# 3b. two seeds passed, the endpoint record of the third is absent: the pooled values stay, the document is not complete
docs = {a: ends(good[0]), b: ends(good[1]), c: ends(good[2])}
# supplement 06, 2: passing seeds whose ordered window lists differ give no pooled point and no pooled band
swapped = projection39.C.ids_digest([d.ids[1], d.ids[0], *d.ids[2:]])
together = lambda docs, ids=d.ids, passers=(a, b, c): endpoint40.together(docs, ids, passers)
same = together(docs)
d.check('4c one window list: five pooled points and five bands', (same['status'], [same['pooled'][k]['ci95'] is not None for k in endpoint40.NATIVE + endpoint40.PAIRS], same['reason']),
        ('complete', [True] * 5, None))
WHY = ('failed', None, {'stage': 'joint', 'category': 'window_lists_differ'},
       'the passing seeds and the joint step do not have one ordered window list: no pooled point and no pooled band')
fewer = {**docs[b], 'windows': d.n - 1, 'cells': {k: dict(v, support=d.n - 1) for k, v in docs[b]['cells'].items()}}
for name, x in (('two windows exchanged in one passing seed, the same number of windows', together({**docs, b: {**docs[b], 'order_sha256': swapped}})),
                ('the three seeds agree on a list that is not that of the joint step', together({s: {**x, 'order_sha256': swapped} for s, x in docs.items()})),
                ('the joint step has two windows exchanged', together(docs, [d.ids[1], d.ids[0], *d.ids[2:]])),
                ('no seed states its list', together({s: {**x, 'order_sha256': None} for s, x in docs.items()})),
                ('one window fewer in one passing seed', together({**docs, b: fewer}))):
    d.check('4c %s: no pooled point, no pooled band, status and reason, the values of each seed stay' % name, (x['status'], x['pooled'], x['failure'], x['reason']), WHY)
    d.check('4c %s: no value of the pooled part is left anywhere' % name, [json.dumps(v['point']) for v in same['pooled'].values() if json.dumps(v['point']) in json.dumps(x)]
            + [k for v in x['seeds'].values() for k in v if k == 'replicates'], [])
refused_docs = {**docs, b: {**ends(runs / 's07_refused'), 'order_sha256': swapped}}
x = together(refused_docs, passers=(a, c))
d.check('4c the list of a seed that did not pass is not asked: two seeds pooled', (x['status'], x['pooled'] is not None), ('complete', True))
docs = {a: ends(good[0]), b: ends(runs / 's07_refused'), c: ends(good[2])}
whole, less, none = (endpoint40.together({**docs, **x}, d.ids, [a, c]) for x in ({}, {b: None}, {a: None}))
d.check('3b record of the refused seed absent: pooled values unchanged, document failed, the seed named',
        (whole['status'], less['status'], less['pooled'] == whole['pooled'], less['failure']),
        ('complete', 'failed', True, dict(stage='joint', category='seed_record_absent', seeds=[s7])))
d.check('3b record of a passing seed absent: nothing pooled', (none['status'], none['pooled'], none['failure']['seeds']), ('failed', None, [s6]))
sys.exit(d.done())
