"""win35 property tests on the walk r10q capture (research 11, 2026-12-23, PC only; plan rows W3, W4).
usage: test_win35_01.py <walk result json> <code root>
Reads <result>.win_capture.pkl (the first seed's reduced extract inputs, invented data only) and the result json.
  W3  win_log has 'written' for the three seeds.
  W4a extract on the capture gives exactly the values the walk wrote (pass case).
  W4b independent recomputation, per replaceable window k of outer fold a: N6_projection = sum over the 30 x 2 values of
      BASEB[alpha_N6][a][k] * V_k; N6_threshold = that fold's N6 tau; N6_fit_mm and S_fit_mm = 1000 x the mean over the
      30 frames of sqrt(x^2 + y^2) of BASEB[alpha][a][k] with N6's and S's chosen alpha (pass case).
  Single-field violations, each must be caught:
  W4c the sign of one acted window's product flipped -> extract raises (correction not reproduced);
  W4d one fold's tau set to an acted window's |product| -> extract raises (acted flags not reproduced);
  W4e one frame of BASEB[alpha_S] moved 0.01 m for one window -> the independent S_fit_mm differs from the stored one;
  W4f the field V of one acted window negated -> the independent N6_projection differs from the stored one.
Prints counts only.  RESULT: PASS or FAIL."""
import copy, json, pickle, sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np

HERE = Path(__file__).resolve().parent
result_path, code_root = Path(sys.argv[1]), Path(sys.argv[2])
sys.path[:0] = [str(HERE / 'entry35'),
                str(code_root / 'tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298')]
import win35
import cl248_core as W
import cl259_core as K9

cap = pickle.loads(Path(str(result_path) + '.win_capture.pkl').read_bytes())
res_doc = json.loads(result_path.read_bytes())
fails = []


def check(ok, name):
    print(name, 'ok' if ok else 'FAIL')
    if not ok:
        fails.append(name)


def build(c):
    F = c['F']
    d = dict(BASEB=c['BASEB'], n6=c['n6'], pos_r=c['pos_r'], c6_out=c['c6_out'],
             fields=lambda arm, a, alpha: F[(a, alpha)])
    res = SimpleNamespace(per_fold=c['per_fold'], acted=c['acted'])
    return d, res


written = [x for x in res_doc.get('win_log', []) if x[2] == 'written']
check(len(written) == 3 and sorted(x[0] for x in written) == ['20261006', '20261007', '20261008'], 'W3 written for 3 seeds')
d, res = build(cap)
got = win35.extract(d, res, cap['fold'], cap['repl'], W, K9)
check(got == cap['out'], 'W4a extract reproduces the stored values')
fold, repl = cap['fold'], cap['repl']
pf6 = {x['outer_fold']: x['chosen'] for x in cap['per_fold']['N6|F0']}
pfs = {x['outer_fold']: x['chosen'] for x in cap['per_fold']['S|F0']}
act6 = cap['acted']['N6|F0']


def independent(c):
    out = {}
    for k in np.flatnonzero(c['repl']):
        a = int(c['fold'][k])
        al6, als = pf6[a]['alpha'], pfs[a]['alpha']
        F = c['F'][(a, al6)]
        V = F['V'][c['pos_r'][k]]
        ip = float(np.sum(c['BASEB'][al6][a][k] * V))
        f6 = 1000.0 * float(np.mean(np.sqrt(np.sum(c['BASEB'][al6][a][k] ** 2, axis=-1))))
        fs = 1000.0 * float(np.mean(np.sqrt(np.sum(c['BASEB'][als][a][k] ** 2, axis=-1))))
        out[int(k)] = (ip, pf6[a]['tau'], f6, fs)
    return out


def close(x, y):
    return abs(x - y) <= 1e-9 * max(1.0, abs(x), abs(y))


ind = independent(cap)
n_ok = sum(all(close(u, v) for u, v in zip(ind[k], cap['out'][k])) for k in ind)
none_ok = all(cap['out'][k] is None for k in range(len(fold)) if not repl[k])
print('W4b windows with a menu %d, all four equal %d, menu-less windows None %s' % (len(ind), n_ok, none_ok))
check(n_ok == len(ind) > 0 and none_ok, 'W4b independent recomputation')
acted_te = [int(k) for k in np.flatnonzero(act6 & repl)]
print('acted windows in this seed: %d' % len(acted_te))
check(len(acted_te) >= 2, 'W4 needs at least two acted windows')
k0 = acted_te[0]
a0 = int(fold[k0])
c = copy.deepcopy(cap)
c['F'][(a0, pf6[a0]['alpha'])]['ip'][c['pos_r'][k0]] *= -1
try:
    win35.extract(*build(c), c['fold'], c['repl'], W, K9)
    check(False, 'W4c sign flip caught')
except ValueError as e:
    print('W4c raised:', str(e)[:80])
    check('correction' in str(e), 'W4c sign flip caught')
c = copy.deepcopy(cap)
ip0 = abs(float(c['F'][(a0, pf6[a0]['alpha'])]['ip'][c['pos_r'][k0]]))
for x in c['per_fold']['N6|F0']:
    if x['outer_fold'] == a0:
        x['chosen']['tau'] = ip0
c['n6'][a0]['ch']['tau'] = ip0
try:
    win35.extract(*build(c), c['fold'], c['repl'], W, K9)
    check(False, 'W4d threshold change caught')
except ValueError as e:
    print('W4d raised:', str(e)[:80])
    check('acted' in str(e), 'W4d threshold change caught')
c = copy.deepcopy(cap)
c['BASEB'][pfs[a0]['alpha']][a0][k0][7, 0] += 0.01
ind2 = independent(c)
check(not close(ind2[k0][3], cap['out'][k0][3]), 'W4e moved S fit detected')
c = copy.deepcopy(cap)
F0 = c['F'][(a0, pf6[a0]['alpha'])]
F0['V'][c['pos_r'][k0]] = -F0['V'][c['pos_r'][k0]]
ind3 = independent(c)
check(not close(ind3[k0][0], cap['out'][k0][0]), 'W4f negated field detected')
for f in fails:
    print('FAIL', f)
print('RESULT:', 'FAIL' if fails else 'PASS')
sys.exit(1 if fails else 0)
