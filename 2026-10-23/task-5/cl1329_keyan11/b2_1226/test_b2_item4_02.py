"""Local test of b2_item4_02.py (research 11, 2026-12-26; PC only, synthetic data, no server file).  Version 02 of
test_b2_item4_01.py (kept): adds rows without N6_abstain (DenseTNT layout) and the mixed case that must stop.
1. the program's selftest; 2. its T1 reader on a three-window synthetic actions.jsonl in a NEW folder under
b2_1226\\scratch, values checked by hand; must-fail cases: a stored W2 off by 1 mm, an S_action outside the menu,
N6_abstain present on some rows only.
usage: python -I -B test_b2_item4_02.py <b2_item4_02.py> <new fixture folder>"""
import copy
import importlib.util
import json
import os
import sys

import numpy as np

prog, root = sys.argv[1], os.path.abspath(sys.argv[2])
spec = importlib.util.spec_from_file_location('i4', prog)
i4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(i4)
ok_all = True


def report(name, ok, info=''):
    global ok_all
    ok_all &= bool(ok)
    print('TEST', 'PASS' if ok else 'FAIL', name, '' if ok else info)


for name, ok, info in i4.selftest():
    report('selftest ' + name, ok, info)
os.makedirs(root)


def window(wid, index, fold, slots, outside, e0, eD, eR, C, tops, S_act=None, N6_act=False, w2_off=0.0):
    n, l = len(slots) - 1, len(outside)
    acts = [['S0', -1, -1]] + [['D', i, -1] for i in range(1, n + 1)]
    acts += [['R', i, j] for i in range(1, n + 1) for j in range(l)] + [['O', i, -1] for i in range(1, n + 1)]
    ade = [e0] + eD + eR + [e0] * n
    S, sa = C, None
    if S_act is not None:
        p = (S_act[0] - 1) * l + S_act[1]
        S = e0 - eR[p]
        sa = ['R', S_act[0], S_act[1]]
    N6 = C + (0.5 if N6_act else 0.0)
    others = {k: C + 0.1 * i for i, k in enumerate(i4.TEN) if k != 'N6|F0'}
    others.update({'M2': C + 0.05, 'Sdonor|F0': C + 0.2})
    f0 = {'C_eval': C, 'S': S, 'N6': N6, 'W4': N6 - C, 'W1': S - C, 'W2': S - N6 + w2_off, 'W3': 0.0,
          'S_abstain': S_act is None, 'N6_abstain': not N6_act, 'S_action': sa, 'other_totals': others}
    top = [0] + [0] * n + tops + [0] * n
    return dict(id=wid, index=index, fold=fold, slots=slots, outside=outside, actions=acts, action_ade=ade, top1=top,
                **{'F0-29': f0, 'F0-36-weight6': {'C_eval': C}})


def write(r, seed, wins):
    d = os.path.join(r, 'restricted', seed)
    os.makedirs(d)
    with open(os.path.join(d, 'actions.jsonl'), 'w', encoding='utf-8') as f:
        for w in wins:
            f.write(json.dumps(w) + '\n')
    with open(os.path.join(d, 'seed.json'), 'w', encoding='utf-8') as f:
        json.dump({'gate': {'pass': True}, 'bootstrap': {'sha': 'x'}}, f)


good = [window('w0', 0, 1, [100, 101, 102], [200, 201], 50.0, [60.0, 61.0], [40.0, 55.0, 45.0, 30.0], 2.0,
               [0, 1, 0, 2], S_act=(2, 1), N6_act=True),
        window('w1', 1, 3, [100, 103], [], 20.0, [25.0], [], 1.0, []),
        window('w2', 2, 0, [104, 105], [206], 30.0, [31.0], [35.0], 0.5, [3])]
write(root, '20261006', good)
c = i4.t1_cell(root, '20261006')
a, fl = c.a, c.flags
report('H, replacement count, extra passes', np.allclose(a['H'], [20.0, 0.0, 0.0]) and np.allclose(a['nR'], [4, 0, 1])
       and np.allclose(a['extra'], [8, 2, 3]), (a['H'], a['nR'], a['extra']))
report('S choice and in/out means', np.allclose(a['sel'], [20.0, 0.0, 0.0]) and np.allclose(a['io_o'], [12.5, 0.0, 0.0])
       and np.allclose(a['io_a'], [7.5, 0.0, 0.0]), (a['sel'], a['io_o'], a['io_a']))
report('random m-subset and single action', np.allclose(a['rm1'], [8.75, 0, 0]) and np.allclose(a['rm3'], [17.5, 0, 0])
       and np.allclose(a['rm15'], [20.0, 0, 0]) and np.allclose(a['r1m'], [7.5, 0, -5.0])
       and np.allclose(a['r1f'], [0.75, 0, 0]), (a['rm1'], a['rm3'], a['r1m']))
report('mode flags', list(fl['win_ch']) == [1, -1, -1] and list(fl['sel_ch']) == [1, -1, -1], fl)
report('W quantities and gains', np.allclose(a['W1'], [18.0, 0, 0]) and np.allclose(a['W4'], [0.5, 0, 0])
       and np.allclose(a['W2'], [17.5, 0, 0]) and np.allclose(a['G:Sdonor|F0'], [2.2, 1.2, 0.7])
       and np.allclose(a['G:M2'], [2.05, 1.05, 0.55]), (a['W1'], a['W2']))
report('flags and fold', list(a['sact']) == [1, 0, 0] and list(a['nact']) == [1, 0, 0] and list(a['fold']) == [1, 3, 0])

for nm, wins, want in (
        ('stored W2 off by 1 mm', [window('w0', 0, 1, [100, 101], [200], 50.0, [60.0], [40.0], 2.0, [0], w2_off=1.0)],
         'T1 stored W2 against the totals'),
        ('S_action outside the menu', [window('w0', 0, 1, [100, 101], [200], 50.0, [60.0], [40.0], 2.0, [0],
                                              S_act=(1, 0))], 'T1 S_action in the menu')):
    r2 = os.path.join(root, nm.split()[0] + nm.split()[1])
    if 'outside' in nm:
        wins[0]['F0-29']['S_action'] = ['R', 1, 5]
    write(r2, '20261006', wins)
    try:
        i4.t1_cell(r2, '20261006')
        report('must fail: ' + nm, False, 'no stop')
    except i4.Stop as e:
        report('must fail: ' + nm, str(e) == want, str(e))

nof = copy.deepcopy(good)
for w in nof:
    del w['F0-29']['N6_abstain']
r3 = os.path.join(root, 'noflag')
write(r3, '20261006', nof)
c3 = i4.t1_cell(r3, '20261006')
report('rows without N6_abstain: acting = nonzero N6 increment, kind and note set',
       list(c3.a['nact']) == [1, 0, 0] and c3.extra['nact_kind'] == 'increment_nonzero'
       and 'N6_abstain_not_in_rows' in c3.notes and c3.extra['sact_kind'] == 'record_flag', (c3.a['nact'], c3.extra))
report('rows with N6_abstain keep the record flag', c.extra['nact_kind'] == 'record_flag')
mix = copy.deepcopy(good)
del mix[1]['F0-29']['N6_abstain']
r4 = os.path.join(root, 'mixed')
write(r4, '20261006', mix)
try:
    i4.t1_cell(r4, '20261006')
    report('must fail: N6_abstain on some rows only', False, 'no stop')
except i4.Stop as e:
    report('must fail: N6_abstain on some rows only', str(e) == 'T1 N6_abstain on some rows only', str(e))
print('ALL PASS' if ok_all else 'SOME FAIL')
