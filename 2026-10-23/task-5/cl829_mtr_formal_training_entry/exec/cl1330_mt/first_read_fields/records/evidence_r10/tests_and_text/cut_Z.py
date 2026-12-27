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

bare = lambda z: {k: v for k, v in z.items() if k != 'records'}
reads_ok = {'F': d.n, 'second view': d.n, 'C': d.n, 'O_CERT': d.n}
# 1. a fault inside either analysis, in the stream or in the computation, or a wrong number in it
S, X, Z, W = 'projection 20261006', 'item 12b, arm F, 20261006', 'item 12b, arm C, 20261006', 'endpoint 20261006'
REC = {S: 'F_projection', X: 'F_profile', Z: 'C_profile', W: 'F_endpoint'}
a, b, c = d.SEEDS
# 3c. small cells, few neighbours, no C: good files that no earlier made-up seed ever showed. They must be accepted.
for name, first, seeds_there in (('top1', 's06_top1', good[1:]), ('flat', 's06_flat', good[1:]), ('six', 's06_six', good[1:]), ('menus', 's06_menus', good[1:]),
                                 ('still', 's06_still', good[1:]), ('no share', 's06_no_share', good[1:]),
                                 ('top1, one seed passes', 's06_top1', [runs / 's07_refused', runs / 's08_refused']), ('no C', 's06_no_C', good[1:])):
    folders = [runs / first] + seeds_there
    v = check_records40.verdict(folders[0])
    d.check('3c %s: the records of the seed are accepted' % name, v[:4], (3, [], 'not there', ['no journal: not offered']) if name == 'no C' else (0, [], 'accepted', []))
    q, t, _ = joint(folders)
    rc, root, e = write('3c ' + name.replace(',', ''), q, t)
    code, absent, held = accepted(root, folders)
    d.check('3c %s: the joint members are accepted' % name, (rc, code, absent), (0, 3 if name == 'no C' else 2, []))
    if name == 'no C':
        d.check('3c no C: named as not there', held[0], 'C of 20261006 is not there: not offered')
    if name == 'no share':
        d.check('3c no share: the reason of the seed is told beside its blank cells and those of the mean', [x for x in held if x.startswith(N['supplement'])],
                ['%s: %s, 13 blank cells, independent W1' % (N['supplement'], x) for x in (d.SEEDS[0], 'mean')])
    x = J(root / N['projection'])
    print('       held back in the records: %d, of them projection %d; joint, projection: %d' % (len(v[4]), sum(k.startswith('F_projection') for k in v[4]),
          sum(k.startswith('projection') for k in held)), x['site']['reading_text'], x['site']['reason'])

# 3d. finish() whose own writes fail: what is right in memory is not taken for what is sealed
for name, arm in (('paths_compute', 'F_projection'), ('bias_compute', 'F_profile'), ('ends_compute', 'F_endpoint'), ('cert_call', 'C_profile')):
    f = runs / ('s06_%s_unwritten' % name)
    x = J(f / 'finished.json')
    want = [arm] + ['C_profile'] * (name == 'bias_compute')
    d.check('3d %s: the first finish() computes but cannot write: still open and held; the second closes it' % name, (x['refused'], x['left'], x['held']),
            ([['writes of finish() fail', want, True]], [], False))
    q, t, _ = joint([f] + good[1:], state='finished.json')
    rc, root, e = write('3d ' + name, q, t)
    d.check('3d %s: then every member has the content of the good run and is accepted' % name, (rc, four(root) == main, [bare(J(root / N[k])) == bare(body[k]) for k in
            ('projection', 'profile', 'endpoint')], accepted(root, [f] + good[1:], 'finished.json')[:2], check_records40.verdict(f, f / 'later')[:4]),
            (0, True, [True] * 3, (2, []), (0, [], 'accepted', [])))

# 4. gates: one seed passes, none passes
refused = [runs / x for x in ('s06_refused', 's07_refused', 's08_refused')]
for name, folders, k, reason in (('one passes', [good[0]] + refused[1:], 1, "only that seed's values are reported"),
                                 ('none passes', refused, 0, 'no seed passed')):
    q, t, z = joint(folders)
    rc, root, e = write('4 ' + name, q, t)
    x = J(root / N['projection'])
    code, absent, held = accepted(root, folders)
    d.check('4 %s: complete, no reading, the reason given, item 12b of all three there and marked' % name,
            (x['status'], x['n_passing'], x['site']['reading_text'], reason in x['site']['reason'], absent,
             [(v['status'], v['gate']) for v in J(root / N['profile'])['seeds'].values()]), ('complete', k, None, True, [],
             [('complete', 'passed' if j < k else 'failed: archived, not interpreted') for j in range(3)]))
    y = J(root / N['endpoint'])
    d.check('4 %s: three endpoint fields of every seed, W4 and W2 only of a passing one, nothing pooled, the reason given' % name,
            ([len(v['cells']) for v in y['seeds'].values()], y['pooled'], bool(y['reason'])), ([5 if j < k else 3 for j in range(3)], None, True))
    d.check('4 %s: nothing left in the process of a refused seed' % name, J(refused[1] / 'receipts.json')['unfinished'], [])

# 4b. an exit record that does not name these bytes, or notes that a member was not bound
for key in ('projection', 'profile', 'endpoint'):
    rc, root, e = write('4b %s not bound' % key, r, p, refuse=[N[key]])
    d.check('4b %s written but not bound: acceptance refuses' % key, accepted(root, good)[0], 1)

# 5. positions and raw IDs. One deletion returns its six in another order; every raw ID stays.
K = projection39.ready()
m, raw, y, cv, _ = d.window(d.SEEDS[0], 12, 6, True, 'six')
kinds = [t[0] for t in m.physical]
q, prob, keep = raw['traj'].astype(np.float64), raw['probs'], raw['kept_ids'].copy()
swap = keep.copy()
swap[5] = [3, 0, 5, 1, 2, 4]
by_id = lambda keep: projection39.window(K, m.sid, 2, kinds, q, keep, prob, y)
row = np.arange(len(q))[:, None]
by_place = lambda keep: projection39.window(K, m.sid, 2, kinds, q[row, keep], np.tile(np.arange(6), (len(q), 1)), prob[row, keep], y)
same = lambda u, v: all(np.array_equal(getattr(u.fields[k], a), getattr(v.fields[k], a)) for k in u.fields for a in ('d', 'delta', 'switched', 'error')) \
    and all(np.array_equal(getattr(u, a), getattr(v, a)) for a in ('entered', 'left', 'top_outside'))
d.check('5 ours: a new order of the six changes nothing', same(by_id(keep), by_id(swap)), True)
d.check('5 the wrong way, comparing places: agrees while the order is fixed, then changes "switched"',
        (same(by_place(keep), by_id(keep)), same(by_place(swap), by_id(swap))), (True, False))

# 6. the tie rule. Window 2: two equal best paths, the higher ID is the most probable.
m, raw, y, cv, _ = d.window(d.SEEDS[0], 2, 6, True, 'raw')
q, keep, prob = raw['traj'].astype(np.float64), raw['kept_ids'], raw['probs']
ade = K.ref.C.ade_mm(q[0], y)
tied = sorted(int(k) for k in keep[0] if ade[k] == ade[keep[0]].min())
place = {int(k): j for j, k in enumerate(keep[0])}
old = keep[0][K.ref.best_mode(ade[keep[0]][None], np.array([place[int(prob[0].argmax())]]))[0]]
w = projection39.window(K, m.sid, 2, [t[0] for t in m.physical], q, keep, prob, y)
have = [{int(k) for k in keep[j]} for j in range(1, 32)]
first = [min((k for k in h if K.ref.C.ade_mm(q[j + 1, k], y) == min(K.ref.C.ade_mm(q[j + 1, i], y) for i in h))) for j, h in enumerate(have)]
d.check('6 two equal best paths: the older rule keeps the winner, the higher ID', (len(tied), int(old)), (2, tied[1]))
d.check('6 ours takes the lowest ID: "switched" is counted from it', w.fields['min6'].switched.tolist(), [k != tied[0] for k in first])
d.check('6 and the two rules differ on this window', [k != tied[0] for k in first] != [k != tied[1] for k in first], True)
sys.exit(d.done())
