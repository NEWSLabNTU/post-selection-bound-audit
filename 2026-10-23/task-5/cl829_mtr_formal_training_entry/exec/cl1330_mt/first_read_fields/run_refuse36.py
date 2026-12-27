"""What must be refused, and what a fault must not touch. Starts from sealed made-up seeds; nothing is read again.
Usage: run_refuse36.py <new folder> <folder that holds the seed folders>"""
import copy
import json
import sys
from pathlib import Path

import made35 as d
import numpy as np
import check_extra36
import check_records36
import check_statistics31
import fields31
import projection33
import profile33
import endpoint36
import staged_r7 as staged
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


def write(name, r, p, refuse=(), interrupt=(), fail=()):
    origin = base.Origin(out / name, refuse=refuse, interrupt=interrupt)
    ticks = iter(range(1000, 2000))
    try:
        rc = sink.finish(r, dual.COLUMNS, paper29, mtr_parent29, origin, base.Store(fail), lambda: next(ticks),
                         offered=d.SEEDS, paired=p)[0]
    except KeyboardInterrupt:
        rc = 'interrupt passed on'
    return rc, origin.root, J(origin.root / N['exit'])


where = lambda folders: [[f] + [f / 'later'] * (f / 'later').exists() for f in folders]
four = lambda root: [d.H((root / N[k]).read_bytes()) for k in ('primary', 'supplement', 'certificate', 'statistics')]
r, p, parts = joint(good)
rc, root, e = write('ok', r, p)
main = four(root)
d.check('0 good: status, acceptance', (rc, check_extra36.verdict(root, d.n, where(good))[:2]), (0, (2, [])))
body = {k: J(root / N[k]) for k in ('projection', 'profile', 'endpoint')}
exit_ok = e

reads_ok = {'F': d.n, 'second view': d.n, 'C': d.n, 'O_CERT': d.n}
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
    also = ['C_profile'] * (name in ('bias_stream', 'bias_compute'))
    d.check('1 %s: what it was given stays in the process, and the parent is told which' % name, (x['held'], x['unfinished']), (True, [REC[which]] + also))
    same_too = [a for a in ALL if a not in ARMS + (REC[which],) and not (name.startswith('bias') and a == 'C_profile')]
    d.check('1 %s: every other record same bytes' % name, [a for a in same_too if (f / a).read_bytes() != (good[0] / a).read_bytes()], [])
    d.check('1 %s: F, C and their products same bytes, every stream read once' % name,
            ([(f / a).read_bytes() == (good[0] / a).read_bytes() for a in ARMS], x['reads'], x['handed']['unrecorded']),
            ([True] * 5, reads_ok, {}))
    q, t, _ = joint([f] + good[1:])
    rc, root, e = write('1 ' + name, q, t)
    code, absent, held = check_extra36.verdict(root, d.n, [[f], [good[1]], [good[2]]])
    d.check('1 %s: tables, C status, statistics same bytes; no second read; acceptance refuses and names it' % name,
            (rc, four(root) == main, e['second_read_requested'], code, any(a.startswith(which) for a in absent)),
            (0, True, False, 1, True))
    print('       named:', absent)
    x = J(f / 'finished.json')
    late = sorted(p.name for p in (f / 'later').iterdir())
    q, t, _ = joint([f] + good[1:], state='finished.json')
    rc, root, e = write('1 finished ' + name, q, t)
    d.check('1 %s: finished later in the same process, on a fresh folder: nothing open, no source with truth opened again' % name,
            (x['left'], x['held'], late, x['reads']), ([], False, sorted(a + '_2' for a in [REC[which]] + also), dict(reads_ok)))
    d.check('1 %s: and then every member has the bytes of the good run and is accepted' % name,
            (rc, four(root) == main, [J(root / N[k]) == body[k] for k in body], check_extra36.verdict(root, d.n, where([f] + good[1:]))[:2],
             check_records36.verdict(f, f / 'later')), (0, True, [True] * 3, (2, []), (0, [])))
    if x['refused']:
        d.check('1 %s: a second pass that stops early or is out of order is refused and changes nothing' % name, x['refused'],
                [['stops early', 'refused', True], ['out of order', 'refused', True]])

# 2. the write of the records
f = runs / 's06_C_breaks'
x = J(f / 'receipts.json')
q, t, _ = joint([f] + good[1:])
rc, root, e = write('1 C breaks', q, t)
code, absent, held = check_extra36.verdict(root, d.n, [[f], [good[1]], [good[2]]])
d.check('1 the C stream breaks: F side and the three F analyses same bytes, item 12b of C alone named with its reason',
        ([(f / a).read_bytes() == (good[0] / a).read_bytes() for a in ('F', 'F_product', 'F_statistics', 'F_projection', 'F_profile', 'F_endpoint')],
         x['handed']['failure'], code, absent), ([True] * 6, 'ValueError', 1, [Z + ': C_failed_ValueError']))
d.check('1 the C stream breaks: nothing of F is open, C is not offered again', (x['unfinished'], x['held']), ([], False))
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
code, absent, held = check_extra36.verdict(root, d.n, [[f], [good[1]], [good[2]]])
d.check('2 both writes of both records failed: the rest untouched, both named, streams read once',
        (rc, four(root) == main, code, [any(a.startswith(w) for a in absent) for w in (S, X, Z, W)], x['reads']['F'],
         x['unfinished']), (0, True, 1, [True] * 4, d.n, ['F_projection', 'F_profile', 'F_endpoint', 'C_profile']))
print('       named:', absent)
# finished later: these four, then a seed of which nothing but the two journals was stored
for g, arms in ((f, ['F_projection', 'F_profile', 'F_endpoint', 'C_profile']), (runs / 's06_write_none', [a for a in ALL if a not in ('F', 'C')])):
    x, y = J(g / 'receipts.json'), J(g / 'finished.json')
    d.check('2 %s: these exist only in the process, and the parent is told' % g.name, (sorted(x['unfinished']), x['held'],
            sorted(a for a in x['handed']['receipts'] if a in arms or a[:-2] in arms)), (sorted(arms), True, []))
    q, t, _ = joint([g] + good[1:], state='finished.json')
    rc, root, e = write('2 finished ' + g.name, q, t)
    d.check('2 %s: written later on a fresh folder: the seven tables and members as in the good run, accepted' % g.name,
            (y['left'], sorted(p.name for p in (g / 'later').iterdir()), rc, four(root) == main, [bare(J(root / N[k])) == bare(body[k]) for k in body],
             check_extra36.verdict(root, d.n, where([g] + good[1:]))[:2], check_records36.verdict(g, g / 'later')),
            ([], sorted(a + '_3' for a in arms), 0, True, [True] * 3, (2, []), (0, [])))
    d.check('2 %s: each array and document has the bytes of the good record' % g.name, [a for a in arms if (g / 'later' / (a + '_3')).read_bytes().replace(
            (a + '_3').encode(), a.encode(), 1) != (good[0] / a).read_bytes()], [])
f = runs / 's06_no_status'
x, y = J(f / 'receipts.json'), J(f / 'finished.json')
q, t, _ = joint([f] + good[1:], state='finished.json')
rc, root, e = write('2 finished no_status', q, t)
d.check('2 all four analyses return something that is not a document: the seed goes on, C is read, all four named, finished later',
        ([(f / a).read_bytes() == (good[0] / a).read_bytes() for a in ARMS], x['reads'], x['unfinished'], y['left'], rc, four(root) == main,
         [J(root / N[k]) == body[k] for k in body]),
        ([True] * 5, reads_ok, ['F_projection', 'F_profile', 'F_endpoint', 'C_profile'], [], 0, True, [True] * 3))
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
d.check('2 beside() forgotten: tables kept, acceptance refuses', (rc, four(root) == main, check_extra36.verdict(root, d.n, where(good))[0]), (0, True, 1))


def flip(arm):
    def change(folder, name, b):
        return b[:-3] + bytes([b[-3] ^ 1]) + b[-2:] if folder == good[0] and name == arm else b
    return change


for arm, which in (('F_projection', S), ('F_profile', X), ('C_profile', Z), ('F_endpoint', W)):
    q, t, z = joint(good, flip(arm))
    rc, root, e = write('2 changed ' + arm, q, t)
    d.check('2 one changed byte in %s: refused and named, tables kept' % arm, (z[d.SEEDS[0]].unrecorded, four(root) == main,
            any(a.startswith(which) for a in check_extra36.verdict(root, d.n, where(good))[1])), ({arm: 'not restored, ValueError'}, True, True))

q, t, z = joint(good, flip('C_product'))
rc, root, e = write('2 changed C_product', q, t)
d.check('2 one changed byte in C_product: main table and supplement kept, C named as failed',
        (rc, four(root)[:2] == main[:2], z[d.SEEDS[0]].failure, J(root / N['certificate'])['seeds']['20261006']['state']),
        (0, True, 'C_product not restored, ValueError', 'failed'))
fault, endpoint36.together = endpoint36.together, lambda *a: 1 / 0
q, t, z = joint(good)
endpoint36.together = fault
rc, root, e = write('2 endpoint beside raises', q, t)
d.check('2 the joint step of the endpoint aggregates raises: tables, projection and item 12b kept, acceptance refuses',
        (rc, four(root) == main, [J(root / N[k]) == body[k] for k in ('projection', 'profile')], check_extra36.verdict(root, d.n, where(good))[0]),
        (0, True, [True, True], 1))
fault, projection33.together = projection33.together, lambda *a: 1 / 0
q, t, z = joint(good)
projection33.together = fault
rc, root, e = write('2 beside raises', q, t)
d.check('2 the joint step of the projection raises: tables and item 12b kept, acceptance refuses', (rc, four(root) == main,
        J(root / N['profile']) == body['profile'], check_extra36.verdict(root, d.n, where(good))[0]), (0, True, True, 1))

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


def accept(name, x):
    """The three members as given, with an exit record that names their bytes."""
    folder = out / ('3 ' + name.replace(':', '').replace('/', ' '))
    folder.mkdir()
    pins = {}
    for key in x:
        (folder / N[key]).write_bytes(sink.wire(x[key]))
        pins[key] = d.H((folder / N[key]).read_bytes())
    (folder / N['exit']).write_bytes(sink.wire(dict(exit_ok, **pins)))
    return check_extra36.verdict(folder, d.n, where(good))


body['statistics'] = J(out / 'ok' / N['statistics'])
d.check('3 the unchanged members are accepted', accept('unchanged', body)[:2], (2, []))
ROWS = [1.] * d.n
R = {s: np.array(json.loads((f / 'F_endpoint').read_bytes().partition(b'\n')[0])['document']['replicates']) for s, f in zip(d.SEEDS, good)}
Q = lambda x: np.quantile(x, [.025, .975]).tolist()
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
        *[('endpoint %s of one seed gone' % f, 'endpoint', lambda x, f=f: P(x)['cells'].pop(f)) for f in endpoint36.NATIVE + endpoint36.PAIRS],
        *[('endpoint %s pooled gone' % f, 'endpoint', lambda x, f=f: x['pooled'].pop(f)) for f in endpoint36.NATIVE + endpoint36.PAIRS],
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
        ('endpoint seed failed', 'endpoint', lambda x: x['seeds'].update({s7: endpoint36.not_run(b, 'made up')})),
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
        ('empty disclosure', 'projection', lambda x: x.update(disclosure='')),
        # a list with one value per window, under a neutral name, a known one, and by window name
        *[('list per window, %s, %s' % (k, at), k, lambda x, c=c: c(x).update(last=ROWS)) for k, at, c in (
            ('projection', 'top', lambda x: x), ('projection', 'inside a seed', P), ('projection', 'inside raw_id', lambda x: P(x)['raw_id']),
            ('projection', 'inside records', lambda x: x['records']), ('projection', 'inside site', lambda x: x['site']),
            ('profile', 'top', lambda x: x), ('profile', 'inside a seed', P), ('profile', 'inside C', lambda x: x['certificate'][s7]),
            ('profile', 'inside records', lambda x: x['records']), ('endpoint', 'top', lambda x: x), ('endpoint', 'inside a seed', P),
            ('endpoint', 'inside a cell', lambda x: P(x)['cells']['E_FDE']), ('endpoint', 'inside the pooled part', lambda x: x['pooled']),
            ('endpoint', 'inside records', lambda x: x['records']), ('statistics', 'top', lambda x: x),
            ('statistics', 'beside the tables', lambda x: x['beside_the_tables']), ('statistics', 'inside a table', lambda x: x['gates'][s7]),
            ('statistics', 'inside native_top1', lambda x: x['beside_the_tables']['native_top1'][s7]))],
        *[('list per window under a known name, ' + k, k, lambda x: x.update(records=ROWS)) for k in ('projection', 'profile', 'endpoint')],
        ('one number per window by window name', 'endpoint', lambda x: P(x).update(windows=dict(zip(d.ids, ROWS)))),
        ('replicates left in the member', 'endpoint', lambda x: P(x).update(replicates=R[b].tolist())),
        ('endpoint band moved by 1 m', 'endpoint', lambda x: x['pooled']['E_FDE'].update(ci95=[v + 1000 for v in x['pooled']['E_FDE']['ci95']])),
        ('endpoint band of H given to E', 'endpoint', lambda x: x['pooled']['E_FDE'].update(ci95=x['pooled']['H_FDE']['ci95'])),
        ('endpoint band of one seed', 'endpoint', lambda x: x['pooled']['E_FDE'].update(ci95=Q(R[a][:, 0]))),
        ('endpoint band of two of the three', 'endpoint', lambda x: x['pooled']['H_FDE'].update(ci95=Q((R[a][:, 1] + R[b][:, 1]) / 2))),
        ('joint interval of the projection moved', 'projection', lambda x: x['site']['intervals']['L'].update(interval=[0., 1.])),
        ('support counts blank', 'projection', lambda x: P(x).update(support=None)),
        ('12b unit gone', 'profile', lambda x: P(x).pop('unit')),
        ('12b unit changed', 'profile', lambda x: P(x).update(unit='mm')),
        ('12b band of another cell', 'profile', lambda x: P(x)['cells']['mean64_30_all'].update(A95=P(x)['cells']['CV_30_all']['A95'])),
        ('12b one seed twice, renamed, both arms', 'profile', lambda x: [x[q].update({s6: dict(x[q][s7], seed=a)}) for q in ('seeds', 'certificate')]),
        ('a table value moved', 'statistics', lambda x: x['gates'][s7]['E'].update(mean=x['gates'][s7]['E']['mean'] + 1e-9)),
        ('native totals of one seed gone', 'statistics', lambda x: x['beside_the_tables']['native_top1'].pop(s7))):
    x = copy.deepcopy(body)
    change(x[k])
    code, absent, held = accept(name, x)
    d.check('3 acceptance, %s: refused, named' % name, (code, len(absent) > 0), (1, True))
    print('       named:', len(absent), absent[:3])

exit_ok, right = dict(exit_ok, second_read_requested=True), exit_ok
d.check('3 an exit record that asks for a second read: refused', accept('second read', body)[:2], (1, ['exit record: a second read']))
exit_ok = right
d.check('3 the sealed records of two seeds exchanged: refused', check_extra36.verdict(out / 'ok', d.n, where([good[1], good[0], good[2]]))[0], 1)
d.check('3 no sealed records given: refused', check_extra36.verdict(out / 'ok', d.n, [[], [], []])[0], 1)

# 3b. two seeds passed, the endpoint record of the third is absent: the pooled values stay, the document is not complete
ends = lambda f: json.loads((f / 'F_endpoint').read_bytes().partition(b'\n')[0])['document']
docs = {a: ends(good[0]), b: ends(runs / 's07_refused'), c: ends(good[2])}
whole, less, none = (endpoint36.together({**docs, **x}, [a, c]) for x in ({}, {b: None}, {a: None}))
d.check('3b record of the refused seed absent: pooled values unchanged, document failed, the seed named',
        (whole['status'], less['status'], less['pooled'] == whole['pooled'], less['failure']),
        ('complete', 'failed', True, dict(stage='joint', category='seed_record_absent', seeds=[s7])))
d.check('3b record of a passing seed absent: nothing pooled', (none['status'], none['pooled'], none['failure']['seeds']), ('failed', None, [s6]))

# 4. gates: one seed passes, none passes
refused = [runs / x for x in ('s06_refused', 's07_refused', 's08_refused')]
for name, folders, k, reason in (('one passes', [good[0]] + refused[1:], 1, "only that seed's values are reported"),
                                 ('none passes', refused, 0, 'no seed passed')):
    q, t, z = joint(folders)
    rc, root, e = write('4 ' + name, q, t)
    x = J(root / N['projection'])
    code, absent, held = check_extra36.verdict(root, d.n, where(folders))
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
    d.check('4b %s written but not bound: acceptance refuses' % key, check_extra36.verdict(root, d.n, where(good))[0], 1)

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
