"""What must be refused, and what a fault must not touch. Starts from sealed made-up seeds; nothing is read again.
Usage: run_refuse34.py <new folder> <folder that holds the seed folders>"""
import copy
import json
import sys
from pathlib import Path

import made34 as d
import numpy as np
import check_extra34
import check_statistics31
import fields31
import projection33
import profile33
import endpoint34
import staged_r6 as staged
import mtr_sink34 as sink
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
ALL = ARMS + ('F_projection', 'F_profile', 'F_endpoint', 'C_profile')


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
d.check('0 good: status, acceptance', (rc, check_extra34.verdict(root, d.n)[:2][1]), (0, []))
body = {k: J(root / N[k]) for k in ('projection', 'profile', 'endpoint')}
exit_ok = e

# 1. a fault inside either analysis, in the stream or in the computation, or a wrong number in it
S, X, Z, W = 'projection 20261006', 'item 12b, arm F, 20261006', 'item 12b, arm C, 20261006', 'endpoint 20261006'
REC = {S: 'F_projection', X: 'F_profile', Z: 'C_profile', W: 'F_endpoint'}
for name, stage, category, which in (
        ('paths_stream', 'stream', 'unexpected_ValueError', S), ('paths_compute', 'compute', 'unexpected_ValueError', S),
        ('bias_stream', 'stream', 'unexpected_ValueError', X), ('bias_compute', 'compute', 'unexpected_ValueError', X),
        ('big_D', 'compute', 'unexpected_ArithmeticError', S), ('other_donor', 'compute', 'donor_sequence_mismatch', S),
        ('small_D', 'compute', 'unexpected_ArithmeticError', S), ('big_D_top1', 'compute', 'unexpected_ArithmeticError', S),
        ('drop_outside', 'compute', 'unexpected_ValueError', S), ('paths_call', 'call', 'unexpected_ValueError', S),
        ('donor_digest', 'call', 'unexpected_ValueError', S), ('bias_call', 'not run', 'unexpected_ValueError', X),
        ('cert_stream', 'stream', 'unexpected_ValueError', Z), ('cert_call', 'not run', 'unexpected_ValueError', Z),
        ('ends_stream', 'stream', 'unexpected_ValueError', W), ('ends_compute', 'compute', 'unexpected_ValueError', W),
        ('ends_call', 'call', 'unexpected_ValueError', W)):
    f = runs / ('s06_' + name)
    x = J(f / 'receipts.json')
    doc = json.loads((f / REC[which]).read_bytes().split(b'\n', 1)[0])['document']
    d.check('1 %s: this analysis alone failed and says where' % name, (doc['status'], doc['failure'], 'point' in doc or 'cells' in doc),
            ('failed', dict(stage=stage, category=category), False))
    d.check('1 %s: what it was given stays in the process, and the parent is told' % name, 'held' in x['unfinished'], True)
    same_too = [a for a in ALL if a not in ARMS + (REC[which],) and not (name.startswith('bias') and a == 'C_profile')]
    d.check('1 %s: every other record same bytes' % name, [a for a in same_too if (f / a).read_bytes() != (good[0] / a).read_bytes()], [])
    d.check('1 %s: F, C and their products same bytes, every stream read once' % name,
            ([(f / a).read_bytes() == (good[0] / a).read_bytes() for a in ARMS], x['reads'], x['handed']['unrecorded']),
            ([True] * 5, {'F': d.n, 'second view': d.n, 'C': d.n, 'O_CERT': d.n}, {}))
    q, t, _ = joint([f] + good[1:])
    rc, root, e = write('1 ' + name, q, t)
    code, absent, held = check_extra34.verdict(root, d.n)
    d.check('1 %s: tables, C status, statistics same bytes; no second read; acceptance refuses and names it' % name,
            (rc, four(root) == main, e['second_read_requested'], code, any(a.startswith(which) for a in absent)),
            (0, True, False, 1, True))
    print('       named:', absent)

# 2. the write of the records
f = runs / 's06_C_breaks'
x = J(f / 'receipts.json')
q, t, _ = joint([f] + good[1:])
rc, root, e = write('1 C breaks', q, t)
code, absent, held = check_extra34.verdict(root, d.n)
d.check('1 the C stream breaks: F side and the three F analyses same bytes, item 12b of C alone named with its reason',
        ([(f / a).read_bytes() == (good[0] / a).read_bytes() for a in ('F', 'F_product', 'F_statistics', 'F_projection', 'F_profile', 'F_endpoint')],
         x['handed']['failure'], code, absent), ([True] * 6, 'ValueError', 1, [Z + ': C_failed_ValueError']))
f = runs / 's06_write_once'
x = J(f / 'receipts.json')['handed']
d.check('2 first write of each record failed, second held', (sorted(x['unrecorded']), [k for k in x['receipts'] if k.endswith('_2')]),
        (['C_profile', 'F_endpoint', 'F_profile', 'F_projection', 'F_statistics'],
         ['C_profile_2', 'F_endpoint_2', 'F_profile_2', 'F_projection_2', 'F_statistics_2']))
q, t, _ = joint([f] + good[1:])
rc, root, e = write('2 once', q, t)
bare = lambda z: {k: v for k, v in z.items() if k != 'records'}
d.check('2 and then every member has the same content, and the first fault is named', ([rc] + four(root), [bare(J(root / N[k])) == bare(body[k]) for k in body],
        J(root / N['projection'])['records']['20261006']), ([0] + main, [True] * 3, {'F_projection': 'OSError'}))
f = runs / 's06_write_twice'
x = J(f / 'receipts.json')
q, t, _ = joint([f] + good[1:])
rc, root, e = write('2 twice', q, t)
code, absent, held = check_extra34.verdict(root, d.n)
d.check('2 both writes of both records failed: the rest untouched, both named, streams read once',
        (rc, four(root) == main, code, [any(a.startswith(w) for a in absent) for w in (S, X, Z, W)], x['reads']['F'],
         x['unfinished']), (0, True, 1, [True] * 4, d.n, ['F_projection', 'F_profile', 'F_endpoint', 'C_profile']))
print('       named:', absent)
for k in ('projection', 'profile', 'endpoint'):
    for name, kw, want in (('put raises', dict(fail=[N[k]]), 'record raised OSError'), ('not bound', dict(refuse=[N[k]]), 'not bound')):
        rc, root, e = write('2 %s %s' % (k, name), r, p, **kw)
        d.check('2 writer, %s %s: tables kept, noted, no second read' % (k, name),
                (rc, four(root) == main, e[k], e[k + '_note'], e['second_read_requested']), (0, True, None, want, False))
rc, root, e = write('2 interrupt', r, p, interrupt=[N['projection']])
d.check('2 interrupt while binding the projection: the later members and the exit record are written, interrupt passed on',
        (rc, four(root) == main, e['projection_note'], e['profile_note'], e['endpoint_note']),
        ('interrupt passed on', True, 'record raised KeyboardInterrupt', 'recorded', 'recorded'))
bare = copy.copy(r)
del bare.projection, bare.profile, bare.endpoint
rc, root, e = write('2 beside() not called', bare, p)
d.check('2 beside() forgotten: tables kept, acceptance refuses', (rc, four(root) == main, check_extra34.verdict(root, d.n)[0]), (0, True, 1))


def flip(arm):
    def change(folder, name, b):
        return b[:-3] + bytes([b[-3] ^ 1]) + b[-2:] if folder == good[0] and name == arm else b
    return change


for arm, which in (('F_projection', S), ('F_profile', X), ('C_profile', Z), ('F_endpoint', W)):
    q, t, z = joint(good, flip(arm))
    rc, root, e = write('2 changed ' + arm, q, t)
    d.check('2 one changed byte in %s: refused and named, tables kept' % arm, (z[d.SEEDS[0]].unrecorded, four(root) == main,
            any(a.startswith(which) for a in check_extra34.verdict(root, d.n)[1])), ({arm: 'not restored, ValueError'}, True, True))

q, t, z = joint(good, flip('C_product'))
rc, root, e = write('2 changed C_product', q, t)
d.check('2 one changed byte in C_product: main table and supplement kept, C named as failed',
        (rc, four(root)[:2] == main[:2], z[d.SEEDS[0]].failure, J(root / N['certificate'])['seeds']['20261006']['state']),
        (0, True, 'C_product not restored, ValueError', 'failed'))
fault, endpoint34.together = endpoint34.together, lambda *a: 1 / 0
q, t, z = joint(good)
endpoint34.together = fault
rc, root, e = write('2 endpoint beside raises', q, t)
d.check('2 the joint step of the endpoint aggregates raises: tables, projection and item 12b kept, acceptance refuses',
        (rc, four(root) == main, [J(root / N[k]) == body[k] for k in ('projection', 'profile')], check_extra34.verdict(root, d.n)[0]),
        (0, True, [True, True], 1))
fault, projection33.together = projection33.together, lambda *a: 1 / 0
q, t, z = joint(good)
projection33.together = fault
rc, root, e = write('2 beside raises', q, t)
d.check('2 the joint step of the projection raises: tables and item 12b kept, acceptance refuses', (rc, four(root) == main,
        J(root / N['profile']) == body['profile'], check_extra34.verdict(root, d.n)[0]), (0, True, True, 1))

# 3. joint identities: the digest the parent stored, another seed's document, a window number
def again(change):
    docs, digests = {s: copy.deepcopy(parts[s].projection) for s in d.SEEDS}, {s: parts[s].item12 for s in d.SEEDS}
    change(docs, digests)
    return projection33.together(docs, digests, d.ids, d.SEEDS)


a, b, c = d.SEEDS
for name, change, want in (
        ('the digest of item 12a stored by the parent differs', lambda x, y: y.update({a: 'f' * 64}), 'donor_sequence_mismatch'),
        ('the document of another seed', lambda x, y: (x.update({a: x[b]}), y.update({a: y[b]})), 'projection_identity'),
        ('one window fewer in the count', lambda x, y: x[a]['point'].update(windows=d.n - 1), 'projection_identity'),
        ('site number of another model', lambda x, y: x[a].update(site_index=5), 'projection_identity'),
        ('no document', lambda x, y: x.update({a: None}), 'seed_record_absent')):
    x = again(change)
    d.check('3 %s: joint refused' % name, (x['status'], x['analysis_status'][str(a)]['category']), ('failed', want))
statistics = (out / 'ok' / N['statistics']).read_bytes()


def accept(name, x):
    """The three members as given, with an exit record that names their bytes."""
    folder = out / ('3 ' + name.replace(':', '').replace('/', ' '))
    folder.mkdir()
    pins = {}
    for key in x:
        (folder / N[key]).write_bytes(sink.wire(x[key]))
        pins[key] = d.H((folder / N[key]).read_bytes())
    (folder / N['statistics']).write_bytes(statistics)
    (folder / N['exit']).write_bytes(sink.wire(dict(exit_ok, **pins)))
    return check_extra34.verdict(folder, d.n)


d.check('3 the unchanged members are accepted', accept('unchanged', body)[:2], (2, []))
s6, s7 = str(a), str(b)
P = lambda x, s=s7: x['seeds'][s]
swap = lambda x: x['seeds'].update({s6: x['seeds'][s7], s7: x['seeds'][s6]})
for name, k, change in (
        ('interval L gone', 'projection', lambda x: P(x)['intervals'].pop('L')),
        ('no intervals', 'projection', lambda x: P(x).update(intervals={})),
        ('interval with one end', 'projection', lambda x: P(x)['intervals']['K'].update(interval=[.5])),
        ('interval reversed', 'projection', lambda x: P(x)['intervals']['K']['interval'].reverse()),
        ('variants gone', 'projection', lambda x: P(x)['point'].pop('variants')),
        ('B summary gone', 'projection', lambda x: P(x)['point'].pop('B_mm')),
        ('B summary blank', 'projection', lambda x: P(x)['point'].update(B_mm=None)),
        ('band of D blank', 'projection', lambda x: P(x)['point']['band_D_mm'].update(median=None)),
        ('companion gone', 'projection', lambda x: P(x).pop('companion')),
        ('companion correlation blank', 'projection', lambda x: P(x)['companion']['top1']['delete']['pearson'].update(mean=None)),
        ('donor signs blank', 'projection', lambda x: P(x)['point']['donor']['own'].update(gain_sign_counts=None)),
        ('zero counts blank', 'projection', lambda x: P(x)['point'].update(g_zero=None)),
        ('raw-ID actions blank', 'projection', lambda x: P(x)['raw_id']['switched'].update(actions=None)),
        ('joint mean blank', 'projection', lambda x: x['site'].update(mean=None)),
        ('joint intervals blank', 'projection', lambda x: x['site'].update(intervals=None)),
        ('joint companion blank', 'projection', lambda x: x['site'].update(companion_mean=None)),
        ('K range blank', 'projection', lambda x: x['site'].update(K_seed_range=None)),
        ('L changed in the last digit', 'projection', lambda x: P(x)['point']['primary'].update(L=P(x)['point']['primary']['L'] + 1e-12)),
        ('seeds swapped', 'projection', swap),
        ('one seed twice', 'projection', lambda x: x['seeds'].update({s6: x['seeds'][s7]})),
        ('two donor digests', 'projection', lambda x: P(x)['donor_sequence'].update(item12_sha256='f' * 64)),
        ('bindings gone', 'projection', lambda x: x.pop('bindings')),
        ('another program', 'projection', lambda x: x['bindings'].update(mtr_adapter_sha256='f' * 64)),
        ('a passer called archived', 'projection', lambda x: x['seeds'].update({s7: {'status': 'archived, not interpreted'}})),
        ('a gate changed', 'projection', lambda x: x['gates'].update({s7: False})),
        ('disclosure cut to one letter', 'projection', lambda x: x.update(disclosure='W')),
        ('note cut to one letter', 'projection', lambda x: x.update(note='S')),
        ('another model in the sentence', 'projection', lambda x: x['site'].update(reading_text=x['site']['reading_text'].replace('MTR', 'NDPNet'))),
        ('another tier', 'projection', lambda x: x['site'].update(tier='L>=0.80')),
        ('12b seeds swapped', 'profile', swap),
        ('12b one seed twice', 'profile', lambda x: x['seeds'].update({s6: x['seeds'][s7]})),
        ('12b empty band', 'profile', lambda x: P(x)['cells']['mean64_30_all'].update(A95=[])),
        ('12b band with one end', 'profile', lambda x: P(x)['cells']['mean64_30_all'].update(A95=[0.])),
        ('12b band reversed', 'profile', lambda x: P(x)['cells']['mean64_30_all']['A95'].reverse()),
        ('12b no constant velocity', 'profile', lambda x: [v.clear() or v.update(n=0) for q, v in P(x)['cells'].items() if q.startswith('CV')]),
        ('12b no subgroups', 'profile', lambda x: [v.clear() or v.update(n=0) for q, v in P(x)['cells'].items() if not q.endswith('all')]),
        ('12b gate mark gone', 'profile', lambda x: P(x).pop('gate')),
        ('12b of C gone', 'profile', lambda x: x['certificate'].update({s7: None})),
        ('12b of C is that of F', 'profile', lambda x: x['certificate'].update({s7: x['seeds'][s7]})),
        ('12b C minus F gone', 'profile', lambda x: x['certificate'][s7].pop('C_minus_F')),
        ('12b C minus F wrong', 'profile', lambda x: x['certificate'][s7]['C_minus_F']['top1_10_all'].update(mean_m=1.)),
        *[('endpoint %s of one seed gone' % f, 'endpoint', lambda x, f=f: P(x)['cells'].pop(f)) for f in endpoint34.NATIVE + endpoint34.PAIRS],
        *[('endpoint %s pooled gone' % f, 'endpoint', lambda x, f=f: x['pooled'].pop(f)) for f in endpoint34.NATIVE + endpoint34.PAIRS],
        ('endpoint pooled moved by 1e-9', 'endpoint', lambda x: x['pooled']['W2_FDE'].update(point=x['pooled']['W2_FDE']['point'] + 1e-9)),
        ('endpoint pooled is one seed', 'endpoint', lambda x: x['pooled']['H_FDE'].update(point=P(x)['cells']['H_FDE']['point'])),
        ('endpoint pooled absent', 'endpoint', lambda x: x.update(pooled=None)),
        ('endpoint band reversed', 'endpoint', lambda x: x['pooled']['E_FDE']['ci95'].reverse()),
        ('endpoint band absent', 'endpoint', lambda x: x['pooled']['E_FDE'].pop('ci95')),
        ('endpoint standard error absent', 'endpoint', lambda x: P(x)['cells']['W4_FDE'].pop('se_mm')),
        ('endpoint gain above the error', 'endpoint', lambda x: P(x)['cells']['H_FDE'].update(point=1e6)),
        ('endpoint seeds swapped', 'endpoint', swap),
        ('endpoint one seed twice', 'endpoint', lambda x: x['seeds'].update({s6: x['seeds'][s7]})),
        ('endpoint one seed twice, renamed', 'endpoint', lambda x: x['seeds'].update({s6: dict(x['seeds'][s7], seed=a)})),
        ('endpoint E moved', 'endpoint', lambda x: P(x)['cells']['E_FDE'].update(point=P(x)['cells']['E_FDE']['point'] + 1e-6)),
        ('endpoint seed failed', 'endpoint', lambda x: x['seeds'].update({s7: endpoint34.not_run(b, 'made up')})),
        ('endpoint gate mark gone', 'endpoint', lambda x: P(x).pop('gate')),
        ('endpoint one window fewer', 'endpoint', lambda x: P(x).update(windows=d.n - 1)),
        ('endpoint note gone', 'endpoint', lambda x: x.update(note='')),
        ('endpoint another program', 'endpoint', lambda x: P(x).update(adapter_sha256='f' * 64)),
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
    code, absent, held = accept(name, x)
    d.check('3 acceptance, %s: refused, named' % name, (code, len(absent) > 0), (1, True))
    print('       named:', len(absent), absent[:3])

# 4. gates: one seed passes, none passes
refused = [runs / x for x in ('s06_refused', 's07_refused', 's08_refused')]
for name, folders, k, reason in (('one passes', [good[0]] + refused[1:], 1, "only that seed's values are reported"),
                                 ('none passes', refused, 0, 'no seed passed')):
    q, t, z = joint(folders)
    rc, root, e = write('4 ' + name, q, t)
    x = J(root / N['projection'])
    code, absent, held = check_extra34.verdict(root, d.n)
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
    d.check('4b %s written but not bound: acceptance refuses' % key, check_extra34.verdict(root, d.n)[0], 1)

# 5. positions and raw IDs. One deletion returns its six in another order; every raw ID stays.
K = projection33.ready()
m, raw, y, cv, _ = d.window(d.SEEDS[0], 12, 6, True, 'six')
kinds = [t[0] for t in m.physical]
q, prob, keep = raw['traj'].astype(np.float64), raw['probs'], raw['kept_ids'].copy()
swap = keep.copy()
swap[5] = [3, 0, 5, 1, 2, 4]
by_id = lambda keep: projection33.window(K, m.sid, 2, kinds, q, keep, prob, y)
row = np.arange(len(q))[:, None]
by_place = lambda keep: projection33.window(K, m.sid, 2, kinds, q[row, keep], np.tile(np.arange(6), (len(q), 1)), prob[row, keep], y)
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
w = projection33.window(K, m.sid, 2, [t[0] for t in m.physical], q, keep, prob, y)
have = [{int(k) for k in keep[j]} for j in range(1, 32)]
first = [min((k for k in h if K.ref.C.ade_mm(q[j + 1, k], y) == min(K.ref.C.ade_mm(q[j + 1, i], y) for i in h))) for j, h in enumerate(have)]
d.check('6 two equal best paths: the older rule keeps the winner, the higher ID', (len(tied), int(old)), (2, tied[1]))
d.check('6 ours takes the lowest ID: "switched" is counted from it', w.fields['min6'].switched.tolist(), [k != tied[0] for k in first])
d.check('6 and the two rules differ on this window', [k != tied[0] for k in first] != [k != tied[1] for k in first], True)
sys.exit(d.done())
