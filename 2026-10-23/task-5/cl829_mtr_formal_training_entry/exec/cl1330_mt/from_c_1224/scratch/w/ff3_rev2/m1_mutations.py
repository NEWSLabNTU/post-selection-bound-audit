"""Mutations of a good pair of files; which does check_extra32.verdict accept?"""
import copy, json, sys
from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
sys.path.insert(0, str(F))
import made32 as d
import check_extra32 as ch, projection32, profile32
import mtr_sink32 as sink
src = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ff3')
out = Path(__file__).resolve().parent / 'mut'
out.mkdir()
N = sink.NAMES
def load(j): return {k: json.loads((src / j / 'aggregate' / N[k]).read_bytes()) for k in ('projection', 'profile')}
A, B = load('jointA'), load('jointB')
a, b, c = ch.SEEDS
base = {}
for nm, x in (('A', A), ('B', B)):
    f = out / ('base' + nm); f.mkdir()
    for k in x: (f / N[k]).write_bytes(sink.wire(x[k]))
    v = ch.verdict(f, d.n); base[nm] = v
    print('base', nm, v[0], len(v[1]), len(v[2]))
i = [0]
def t(name, change, start='A'):
    x = copy.deepcopy(A if start == 'A' else B)
    change(x)
    i[0] += 1
    f = out / ('%02d' % i[0]); f.mkdir()
    for k in x: (f / N[k]).write_bytes((json.dumps(x[k]) + '\n').encode())
    code, ab, he = ch.verdict(f, d.n)
    new = len(he) - len(base[start][2])
    print('%-8s exit %d absent=%s new held=%d | %s' % ('REFUSED' if code == 1 else 'ACCEPTED', code, ab[:2], new, name))
P = lambda x: x['projection']; Q = lambda x: x['profile']
def swap(m): m[a], m[b] = m[b], m[a]
def put(m, k, v): m[k] = v
t('projection: seeds 06 and 07 swapped', lambda x: swap(P(x)['seeds']))
t('projection: seed 07 is a copy of seed 06', lambda x: put(P(x)['seeds'], b, P(x)['seeds'][a]))
t('12b: seeds 06 and 07 swapped', lambda x: swap(Q(x)['seeds']))
t('12b: seed 07 is a copy of seed 06', lambda x: put(Q(x)['seeds'], b, Q(x)['seeds'][a]))
t('donor flag False', lambda x: P(x)['seeds'][a]['donor_sequence'].update(equal=False))
t('donor flag True but the two digests differ', lambda x: P(x)['seeds'][a]['donor_sequence'].update(hook_sha256='0'*64))
t('disclosure removed', lambda x: P(x).pop('disclosure'))
t('note removed', lambda x: P(x).pop('note'))
t('disclosure replaced by one letter', lambda x: P(x).update(disclosure='x'))
t('note replaced by one letter', lambda x: P(x).update(note='x'))
t('values beside a refused gate (jointB seed 07)', lambda x: put(P(x)['seeds'], b, P(x)['seeds'][a]), 'B')
t('a passer marked refused, n_passing=2, no label anywhere', lambda x: (P(x)['gates'].update({b: False}), put(P(x)['seeds'], b, {'status': 'archived, not interpreted'})))
t('a passer marked refused, n_passing left 3', lambda x: (P(x)['gates'].update({b: False}), put(P(x)['seeds'], b, {'status': 'archived, not interpreted'})))
t('n_passing=1 with three gates true, site emptied', lambda x: P(x).update(n_passing=1, site={}))
t('primary L "NaN" string', lambda x: P(x)['seeds'][a]['point']['primary'].update(L='NaN'))
t('primary L NaN literal', lambda x: P(x)['seeds'][a]['point']['primary'].update(L=float('nan')))
t('interval L null', lambda x: P(x)['seeds'][a]['intervals']['L'].update(interval=None))
t('interval L key deleted', lambda x: P(x)['seeds'][a]['intervals'].pop('L'))
t('all intervals of a seed deleted', lambda x: P(x)['seeds'][a].update(intervals={}))
t('interval L has one end', lambda x: P(x)['seeds'][a]['intervals']['L'].update(interval=[.4]))
t('variants of a seed deleted (switch, stay, top1)', lambda x: P(x)['seeds'][a]['point'].update(variants={}))
t('B_mm deleted', lambda x: P(x)['seeds'][a]['point'].pop('B_mm'))
t('band_D_mm deleted', lambda x: P(x)['seeds'][a]['point'].pop('band_D_mm'))
t('B_mm all null', lambda x: P(x)['seeds'][a]['point'].update(B_mm=dict.fromkeys(P(x)['seeds'][a]['point']['B_mm'])))
t('companion of a seed deleted', lambda x: P(x)['seeds'][a].pop('companion'))
t('companion sign cells null', lambda x: P(x)['seeds'][a]['companion']['min6']['delete'].update(sign=None))
t('donor sign counts null, not marked', lambda x: P(x)['seeds'][a]['point']['donor']['own'].update(gain_sign_counts=None, delta=None))
t('g_zero, gain_side, contributing_windows null', lambda x: P(x)['seeds'][a]['point'].update(g_zero=None, gain_side=None, contributing_windows=None))
t('raw_id actions null with 25 windows', lambda x: P(x)['seeds'][a]['raw_id']['switched'].update(actions=None))
t('absent list deleted (what has no MTR definition)', lambda x: P(x)['seeds'][a].pop('absent'))
t('site mean, intervals, K_seed_range, companion_mean null', lambda x: P(x)['site'].update(mean=None, intervals=None, K_seed_range=None, companion_mean=None))
t('site tier does not fit the text', lambda x: P(x)['site'].update(tier='L>=0.80'))
t('reading text names NDPNet', lambda x: P(x)['site'].update(reading_text=P(x)['site']['reading_text'].replace('MTR', 'NDPNet')))
t('bindings deleted', lambda x: P(x).pop('bindings'))
t('bindings of another adapter', lambda x: P(x)['bindings'].update(mtr_adapter_sha256='0'*64))
t('a value marked suppressed though 25 windows support it', lambda x: (P(x)['seeds'][a]['point']['primary'].update(L=None), P(x)['seeds'][a]['suppressed'].update({'point/primary/L': 25})))
big = next(k for k, v in Q(A)['seeds'][a]['cells'].items() if v['n'] > 4 and v['A95'])
C = lambda x: Q(x)['seeds'][a]['cells'][big]
t('12b %s: A95 null, undefined 0' % big, lambda x: C(x).update(A95=None))
t('12b: A95 [] undefined 0', lambda x: C(x).update(A95=[]))
t('12b: A95 one number', lambda x: C(x).update(A95=[.1]))
t('12b: A95 reversed', lambda x: C(x).update(A95=C(x)['A95'][::-1]))
t('12b: A95 key gone, undefined 1', lambda x: (C(x).pop('A95'), C(x).update(undefined=1)))
t('12b: A95 null, undefined 20000', lambda x: C(x).update(A95=None, undefined=20000))
t('12b: every band null with undefined=1', lambda x: [v.update(A95=None, undefined=1) for s in ch.SEEDS for v in Q(x)['seeds'][s]['cells'].values() if v['n'] > 4])
t('12b: mean "NaN" string', lambda x: C(x).update(mean_m='NaN'))
t('12b: every constant-velocity cell n=0 (all three seeds)', lambda x: [Q(x)['seeds'][s]['cells'].update({k: {'n': 0}}) for s in ch.SEEDS for k in list(Q(x)['seeds'][s]['cells']) if k.startswith('CV')])
t('12b: every subgroup cell n=0', lambda x: [Q(x)['seeds'][s]['cells'].update({k: {'n': 0}}) for s in ch.SEEDS for k in list(Q(x)['seeds'][s]['cells']) if not k.endswith('_all')])
t('12b: a0_missing, CV_missing, windows deleted', lambda x: [Q(x)['seeds'][a].pop(k) for k in ('a0_missing', 'CV_missing', 'windows')])
t('12b: unit says mm', lambda x: Q(x)['seeds'][a].update(unit='mm'))
print('--- existing folders written by the authors own test')
for name in ('2 projection not bound', '2 profile not bound', 'ok'):
    f = src / 'refuse_r2' / name
    e = json.loads((f / N['exit']).read_bytes())
    print(name, '-> exit record', {k: e[k] for k in ('projection', 'profile', 'projection_note', 'profile_note')}, '-> verdict', ch.verdict(f, d.n)[0])
