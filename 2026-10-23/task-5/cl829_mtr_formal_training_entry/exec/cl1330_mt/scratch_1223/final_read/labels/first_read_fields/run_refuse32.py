"""What must be refused, and what a fault must not touch. Starts from sealed made-up seeds; nothing is read again.
Usage: run_refuse32.py <new folder> <folder that holds the seed folders>"""
import copy
import json
import sys
from pathlib import Path

import made32 as d
import numpy as np
import check_extra32
import check_statistics31
import fields31
import projection32
import profile32
import staged_r4 as staged
import mtr_sink32 as sink
import mtr_parent29
import paper29
import run_sink_r1 as base
from fit29 import dual

out, runs = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(parents=True)
J = lambda p: json.loads(Path(p).read_bytes())
N = sink.NAMES
good = [runs / x for x in ('s06', 's07', 's08')]
ARMS = ('F', 'F_product', 'F_statistics', 'C', 'C_product')


def joint(folders, change=lambda f, arm, b: b):
    parts = {}
    for f in folders:
        x = staged.restore(J(f / 'receipts.json')['handed'], lambda arm: change(f, arm, (f / arm).read_bytes()), d.index)
        parts[x.seed] = x
    r = staged.combined(parts, d.ids, d.draws, d.index)
    staged.beside(r, parts, d.ids)
    return r, staged.paired(r, parts, d.draws), parts


def write(name, r, p, refuse=(), interrupt=(), fail=()):
    origin = base.Origin(out / name, refuse=refuse, interrupt=interrupt)
    ticks = iter(range(1000, 2000))
    try:
        rc = sink.finish(r, dual.COLUMNS, paper29, mtr_parent29, origin, base.Store(fail), lambda: next(ticks),
                         offered=d.SEEDS, paired=p)[0]
    except KeyboardInterrupt:
        rc = 'interrupt passed on'
    return rc, origin.root, J(origin.root / N['exit'])


four = lambda root: [d.H((root / N[k]).read_bytes()) for k in ('primary', 'supplement', 'certificate', 'statistics')]
r, p, parts = joint(good)
rc, root, e = write('ok', r, p)
main = four(root)
d.check('0 good: status, acceptance', (rc, check_extra32.verdict(root, d.n)[:2][1]), (0, []))
body = {k: J(root / N[k]) for k in ('projection', 'profile')}

# 1. a fault inside either analysis, in the stream or in the computation, or a wrong number in it
S, X = 'projection 20261006', 'item 12b 20261006'
for name, stage, category, which in (
        ('paths_stream', 'stream', 'unexpected_ValueError', S), ('paths_compute', 'compute', 'unexpected_ValueError', S),
        ('bias_stream', 'stream', 'unexpected_ValueError', X), ('bias_compute', 'compute', 'unexpected_ValueError', X),
        ('big_D', 'compute', 'unexpected_ArithmeticError', S), ('other_donor', 'compute', 'donor_sequence_mismatch', S),
        ('drop_outside', 'compute', 'unexpected_ValueError', S)):
    f = runs / ('s06_' + name)
    x = J(f / 'receipts.json')
    doc = json.loads((f / ('F_projection' if which == S else 'F_profile')).read_bytes().split(b'\n', 1)[0])['document']
    d.check('1 %s: this analysis alone failed and says where' % name, (doc['status'], doc['failure'], 'point' in doc or 'cells' in doc),
            ('failed', dict(stage=stage, category=category), False))
    d.check('1 %s: F, C and the other records same bytes, every stream read once' % name,
            ([(f / a).read_bytes() == (good[0] / a).read_bytes() for a in ARMS], x['reads'], x['handed']['unrecorded']),
            ([True] * 5, {'F': d.n, 'second view': d.n, 'C': d.n, 'O_CERT': d.n}, {}))
    q, t, _ = joint([f] + good[1:])
    rc, root, e = write('1 ' + name, q, t)
    code, absent, held = check_extra32.verdict(root, d.n)
    d.check('1 %s: tables, C status, statistics same bytes; no second read; acceptance refuses and names it' % name,
            (rc, four(root) == main, e['second_read_requested'], code, any(a.startswith(which) for a in absent)),
            (0, True, False, 1, True))
    print('       named:', absent)

# 2. the write of the two records
f = runs / 's06_write_once'
x = J(f / 'receipts.json')['handed']
d.check('2 first write of each record failed, second held', (sorted(x['unrecorded']), [k for k in x['receipts'] if k.endswith('_2')]),
        (['F_profile', 'F_projection', 'F_statistics'], ['F_statistics_2', 'F_projection_2', 'F_profile_2']))
q, t, _ = joint([f] + good[1:])
rc, root, e = write('2 once', q, t)
d.check('2 and then every member has the same bytes', ([rc] + four(root), [J(root / N[k]) == body[k] for k in body]), ([0] + main, [True, True]))
f = runs / 's06_write_twice'
x = J(f / 'receipts.json')
q, t, _ = joint([f] + good[1:])
rc, root, e = write('2 twice', q, t)
code, absent, held = check_extra32.verdict(root, d.n)
d.check('2 both writes of both records failed: the rest untouched, both named, streams read once',
        (rc, four(root) == main, code, [any(a.startswith(w) for a in absent) for w in (S, X)], x['reads']['F']),
        (0, True, 1, [True, True], d.n))
for k in ('projection', 'profile'):
    for name, kw, want in (('put raises', dict(fail=[N[k]]), 'record raised OSError'), ('not bound', dict(refuse=[N[k]]), 'not bound')):
        rc, root, e = write('2 %s %s' % (k, name), r, p, **kw)
        d.check('2 writer, %s %s: tables kept, noted, no second read' % (k, name),
                (rc, four(root) == main, e[k], e[k + '_note'], e['second_read_requested']), (0, True, None, want, False))
rc, root, e = write('2 interrupt', r, p, interrupt=[N['projection']])
d.check('2 interrupt while binding the projection: the later member and the exit record are written, interrupt passed on',
        (rc, four(root) == main, e['projection_note'], e['profile_note']), ('interrupt passed on', True, 'record raised KeyboardInterrupt', 'recorded'))
bare = copy.copy(r)
del bare.projection, bare.profile
rc, root, e = write('2 beside() not called', bare, p)
d.check('2 beside() forgotten: tables kept, acceptance refuses', (rc, four(root) == main, check_extra32.verdict(root, d.n)[0]), (0, True, 1))


def flip(arm):
    def change(folder, name, b):
        return b[:-3] + bytes([b[-3] ^ 1]) + b[-2:] if folder == good[0] and name == arm else b
    return change


for arm, which in (('F_projection', S), ('F_profile', X)):
    q, t, z = joint(good, flip(arm))
    rc, root, e = write('2 changed ' + arm, q, t)
    d.check('2 one changed byte in %s: refused and named, tables kept' % arm, (z[d.SEEDS[0]].unrecorded, four(root) == main,
            any(a.startswith(which) for a in check_extra32.verdict(root, d.n)[1])), ({arm: 'not restored, ValueError'}, True, True))

# 3. joint identities: the digest the parent stored, another seed's document, a window number
def again(change):
    docs, digests = {s: copy.deepcopy(parts[s].projection) for s in d.SEEDS}, {s: parts[s].item12 for s in d.SEEDS}
    change(docs, digests)
    return projection32.together(docs, digests, d.ids, d.SEEDS)


a, b, c = d.SEEDS
for name, change, want in (
        ('the digest of item 12a stored by the parent differs', lambda x, y: y.update({a: 'f' * 64}), 'donor_sequence_mismatch'),
        ('the document of another seed', lambda x, y: (x.update({a: x[b]}), y.update({a: y[b]})), 'projection_identity'),
        ('one window fewer in the count', lambda x, y: x[a]['point'].update(windows=d.n - 1), 'projection_identity'),
        ('site number of another model', lambda x, y: x[a].update(site_index=5), 'projection_identity'),
        ('no document', lambda x, y: x.update({a: None}), 'seed_record_absent')):
    x = again(change)
    d.check('3 %s: joint refused' % name, (x['status'], x['analysis_status'][str(a)]['category']), ('failed', want))
for name, k, change in (
        ('a cell of item 12b gone', 'profile', lambda x: x['seeds'][str(b)]['cells'].pop('mean64_30_p2a2')),
        ('a value of item 12b not a number', 'profile', lambda x: x['seeds'][str(b)]['cells']['mean64_30_all'].update(mean_m=None)),
        ('a window missing from item 12b', 'profile', lambda x: x['seeds'][str(b)]['cells']['top1_10_all'].update(n=d.n - 1)),
        ('a value beside a small count', 'profile', lambda x: x['seeds'][str(b)]['cells'].update(top1_10_p0={'n': 1, 'mean_m': 0.})),
        ('a window missing from the projection', 'projection', lambda x: x['seeds'][str(b)]['point'].update(windows=d.n - 1)),
        ('one main value gone', 'projection', lambda x: x['seeds'][str(b)]['point']['primary'].update(L=None)),
        ('a raw-ID count gone', 'projection', lambda x: x['seeds'][str(b)]['raw_id']['entered'].update(windows=None)),
        ('empty wording', 'projection', lambda x: x['site'].update(reading_text='', reason=None)),
        ('empty disclosure', 'projection', lambda x: x.update(disclosure=''))):
    x = copy.deepcopy(body)
    change(x[k])
    folder = out / ('3 ' + name)
    folder.mkdir()
    for key in x:
        (folder / N[key]).write_bytes(sink.wire(x[key]))
    code, absent, held = check_extra32.verdict(folder, d.n)
    d.check('3 acceptance, %s: refused, one entry named' % name, (code, len(absent)), (1, 1))
    print('       named:', absent)

# 4. gates: one seed passes, none passes
refused = [runs / x for x in ('s06_refused', 's07_refused', 's08_refused')]
for name, folders, k, reason in (('one passes', [good[0]] + refused[1:], 1, "only that seed's values are reported"),
                                 ('none passes', refused, 0, 'no seed passed')):
    q, t, z = joint(folders)
    rc, root, e = write('4 ' + name, q, t)
    x = J(root / N['projection'])
    code, absent, held = check_extra32.verdict(root, d.n)
    d.check('4 %s: complete, no reading, the reason given, item 12b of all three there' % name,
            (x['status'], x['n_passing'], x['site']['reading_text'], reason in x['site']['reason'], absent,
             [v['status'] for v in J(root / N['profile'])['seeds'].values()]), ('complete', k, None, True, [], ['complete'] * 3))

# 5. positions and raw IDs. One deletion returns its six in another order; every raw ID stays.
K = projection32.ready()
m, raw, y, cv, _ = d.window(d.SEEDS[0], 12, 6, True, 'six')
kinds = [t[0] for t in m.physical]
q, prob, keep = raw['traj'].astype(np.float64), raw['probs'], raw['kept_ids'].copy()
swap = keep.copy()
swap[5] = [3, 0, 5, 1, 2, 4]
by_id = lambda keep: projection32.window(K, m.sid, 2, kinds, q, keep, prob, y)
row = np.arange(len(q))[:, None]
by_place = lambda keep: projection32.window(K, m.sid, 2, kinds, q[row, keep], np.tile(np.arange(6), (len(q), 1)), prob[row, keep], y)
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
w = projection32.window(K, m.sid, 2, [t[0] for t in m.physical], q, keep, prob, y)
have = [{int(k) for k in keep[j]} for j in range(1, 32)]
first = [min((k for k in h if K.ref.C.ade_mm(q[j + 1, k], y) == min(K.ref.C.ade_mm(q[j + 1, i], y) for i in h))) for j, h in enumerate(have)]
d.check('6 two equal best paths: the older rule keeps the winner, the higher ID', (len(tied), int(old)), (2, tied[1]))
d.check('6 ours takes the lowest ID: "switched" is counted from it', w.fields['min6'].switched.tolist(), [k != tied[0] for k in first])
d.check('6 and the two rules differ on this window', [k != tied[0] for k in first] != [k != tied[1] for k in first], True)
sys.exit(d.done())
