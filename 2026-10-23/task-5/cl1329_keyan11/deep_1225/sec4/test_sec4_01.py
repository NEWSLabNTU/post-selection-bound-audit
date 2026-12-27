"""Local test of deep_sec4_01.py (research 11, 2026-12-25; PC only, synthetic data, no server file).
1. the program's selftest; 2. its T1 record reader on a three-window synthetic actions.jsonl written into a NEW folder
under this folder (fixture_<n>), with must-fail cases: an S_action outside the menu, a stored W4 off by 1 mm, an R block
out of order; 3. align / oof / draw bands through deep_02.py (local copy, digest checked).
usage: python -I -B test_sec4_01.py <deep_sec4 path> <deep_02 folder> <new fixture folder name>"""
import importlib.util
import json
import os
import sys

import numpy as np

prog, wdir, fx = sys.argv[1:4]
spec = importlib.util.spec_from_file_location('s4', prog)
s4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s4)
s4.D = s4.load_deep(os.path.abspath(wdir))
ok_all = True


def report(name, ok, info=''):
    global ok_all
    ok_all &= bool(ok)
    print('TEST', 'PASS' if ok else 'FAIL', name, '' if ok else info)


for name, ok, info in s4.selftest():
    report('selftest ' + name, ok, info)

here = os.path.dirname(os.path.abspath(__file__))
root = os.path.join(here, fx)
os.makedirs(root)


def window(wid, index, fold, slots, outside, e0, eD, eR, C, S_act=None, N6_act=False, w4_off=0.0, swap=False):
    n, l = len(slots) - 1, len(outside)
    acts = [['S0', -1, -1]] + [['D', i, -1] for i in range(1, n + 1)]
    rb = [['R', i, j] for i in range(1, n + 1) for j in range(l)]
    if swap and len(rb) > 1:
        rb[0], rb[1] = rb[1], rb[0]
    acts += rb + [['O', i, -1] for i in range(1, n + 1)]
    ade = [e0] + eD + eR + [e0] * n
    S = C
    sa = None
    if S_act is not None:
        p = (S_act[0] - 1) * l + S_act[1]
        S = e0 - eR[p] + 0.0
        sa = ['R', S_act[0], S_act[1]]
    N6 = C + (0.5 if N6_act else 0.0)
    others = {k: C + 0.1 * i for i, k in enumerate(s4.TEN) if k != 'N6|F0'}
    others.update({'M2': C, 'Sdonor|F0': C})
    f0 = {'C_eval': C, 'S': S, 'N6': N6, 'W4': N6 - C + w4_off, 'W1': S - C, 'W2': S - N6, 'W3': 0.0,
          'S_abstain': S_act is None, 'N6_abstain': not N6_act, 'S_action': sa, 'other_totals': others}
    return dict(id=wid, index=index, fold=fold, slots=slots, outside=outside, actions=acts, action_ade=ade,
                **{'F0-29': f0})


def write(seed, wins, boot='x'):
    d = os.path.join(root, 'restricted', seed)
    os.makedirs(d)
    with open(os.path.join(d, 'actions.jsonl'), 'w', encoding='utf-8') as f:
        for w in wins:
            f.write(json.dumps(w) + '\n')
    with open(os.path.join(d, 'seed.json'), 'w', encoding='utf-8') as f:
        json.dump({'gate': {'pass': True}, 'bootstrap': {'sha': boot}}, f)


good = [window('w0', 0, 1, [100, 101, 102], [200, 201], 50.0, [60.0, 61.0], [40.0, 55.0, 45.0, 30.0], 2.0,
               S_act=(2, 1), N6_act=True),
        window('w1', 1, 3, [100, 103], [], 20.0, [25.0], [], 1.0),
        window('w2', 2, 0, [104, 105], [206], 30.0, [31.0], [35.0], 0.5)]
write('20261006', good)
s = s4.t1_seed(root, '20261006')
report('T1 H', np.allclose(s.H, [20.0, 0.0, 0.0]), s.H)
report('T1 selected gain', np.allclose(s.sel, [20.0, 0.0, 0.0]), s.sel)
report('T1 B and gains over native', np.allclose(s.B, [2.0, 1.0, 0.5]) and np.allclose(s.gain['S|F0'], [20.0, 1.0, 0.5])
       and np.allclose(s.gain['N6|F0'], [2.5, 1.0, 0.5]), (s.B, s.gain['S|F0']))
report('T1 property holds', all(s4.prop_check(s.prop_src[a])[0] == 0 for a in ('S', 'N6')))
report('T1 exact and lower-bound flags', list(s.s_exact) == [True, False, False] and list(s.n6_exact) == [True, False, False]
       and list(s.n6_lower) == [True, False, False])
keys = s4.keys_of(s.menu['w0'][0], None)
report('T1 physical keys', keys == [('R', '101', '200'), ('R', '101', '201'), ('R', '102', '200'), ('R', '102', '201')]
       and len(s.menu) == 2, keys)
report('T1 fold and replaceable', list(s.fold) == [1, 3, 0] and list(s.repl) == [True, False, True])

for nm, wins, want in (
        ('S_action outside the menu', [window('w0', 0, 1, [100, 101], [200], 50.0, [60.0], [40.0], 2.0, S_act=(1, 0))],
         None),
        ('R block out of order', [window('w0', 0, 1, [100, 101, 102], [200, 201], 50.0, [60.0, 61.0],
                                         [40.0, 55.0, 45.0, 30.0], 2.0, swap=True)], 'T1 R block order')):
    seed = '20261007' if want else '20261008'
    if want is None:
        wins[0]['F0-29']['S_action'] = ['R', 1, 5]
        want = 'T1 S_action in the menu'
    write(seed, wins)
    try:
        s4.t1_seed(root, seed)
        report('must fail: ' + nm, False, 'no stop')
    except s4.Stop as e:
        report('must fail: ' + nm, str(e) == want, str(e))

bad = [window('w0', 0, 1, [100, 101, 102], [200, 201], 50.0, [60.0, 61.0], [40.0, 55.0, 45.0, 30.0], 2.0,
              S_act=(2, 1), N6_act=True, w4_off=1.0)]
os.makedirs(os.path.join(root, 'b'))
root_b = root
root = os.path.join(root_b, 'b')
write('20261006', bad)
sb = s4.t1_seed(root, '20261006')
report('must fail: stored W4 off by 1 mm is counted', s4.prop_check(sb.prop_src['N6'])[0] == 1,
       s4.prop_check(sb.prop_src['N6']))

perm = s4.align(s, ['w2', 'w0', 'w1'])
report('align reorders every array', perm.ids == ['w2', 'w0', 'w1'] and np.allclose(perm.H, [0.0, 20.0, 0.0])
       and np.allclose(perm.prop_src['S'][2], [0.5, 20.0, 1.0]))
n = 50
rng = np.random.default_rng(1)
M = s4.D.build_matrix(n)
x = rng.normal(size=n)
U = rng.uniform(size=n) < 0.6
Tb = s4.D.draw_means(M, np.column_stack([np.where(U, x, np.nan), np.where(U, 2 * x, np.nan)]))
report('draw means on the support only', np.allclose(Tb[:, 1], 2 * Tb[:, 0]))
b = s4.band(Tb, 0)
report('band text', b.count(',') == 1, b)
r = s4.rband(Tb, 1, 0)
report('ratio band of 2x over x is 2', r == '2.0,2.0', r)
print('ALL', 'PASS' if ok_all else 'FAIL')
sys.exit(0 if ok_all else 1)
