"""Supplement 06, made-up data only. Usage: run_acted40.py <seed folder> <new folder> <fit|S|N6>
fit  from the sealed records alone: four kinds of windows, and W2 = B_S + D_I + O (CHOICE_20261222.md, the three terms)
     then the seed is run once more, so that the fit can be asked: the flags are its own; the loss of N6-1se on C, put together from the
     flags and the two sealed losses of C, against a direct calculation with the arm's own correction
S, N6  the truth of one window is moved so that this arm acts there and its error stays exactly the same.
     The flag must still say that it acted; flags worked out from the gains must be refused"""
import json
import shutil
import sys
from math import fsum
from pathlib import Path

import made35
import made40 as d
import numpy as np
import check_records40 as K
import staged_r10 as staged
from fit29 import cl298_core as core, native

folder, out, part = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
out.mkdir(parents=True)
seed, large, good, kind = json.loads((folder / 'receipts.json').read_bytes())['args']
n = d.n
rec = lambda f, arm: K.record((f / arm).read_bytes())
mean = lambda x: fsum(x) / n


def terms(v, t):
    """Counts of the four kinds, B_S, D_I, O calculated on its own, G_U; v: flags, t: totals per arm. A missing flag is no abstention."""
    A, F, notA, notF = v['S|F0'] == 1, v['N6|F0'] == 1, v['S|F0'] == 0, v['N6|F0'] == 0
    X, Y = t['S|F0'] - t['baseline'], t['N6|F0'] - t['baseline']
    U, I, Z = A & notF, A & F, notA & F
    return dict(only_S=int(U.sum()), both=int(I.sum()), only_N6=int(Z.sum()), none=int((notA & notF).sum())), mean(U * X), mean(I * (X - Y)), -mean(Z * Y), mean(U * abs(X))


v, t, w2 = rec(folder, 'F_acted')[1], rec(folder, 'F_statistics')[1], mean(rec(folder, 'F_product')[1]['W2'])
rows = [made35.window(seed, i, large, good == 'good', kind) for i in range(n)]
def run(target, truth=None):
    """The same seed again; truth: (window, its other truth). Returns the fit and what it kept for tests."""
    box, saved = {}, {}
    score, record, window = core.score_ext, staged.acted_record, made35.window
    core.score_ext = lambda *a, **k: score(*a, **dict(k, _debug=box))
    staged.acted_record = lambda o, z: (saved.update(z=z), record(o, z))[1]
    if truth:
        def moved(s, i, *a, **k):
            m, raw, y, cv, o = window(s, i, *a, **k)
            return m, raw, truth[1].copy() if (s, i) == (seed, truth[0]) else y, cv, o
        made35.window = moved
    try:
        view, cert, order, binding = made35.seed_inputs(seed, large, good == 'good', {'F': 0, 'second view': 0, 'C': 0, 'O_CERT': 0}, kind)
        staged.seed_stage(seed, d.ids, range(n), view, d.draws, cert, order, d.Folder(target), binding)
    finally:
        core.score_ext, staged.acted_record, made35.window = score, record, window
    return saved['z'], box


if part == 'fit':
    # 1. sealed records alone
    kinds, B, D, O, G = terms(v, t)
    d.check('1 the four kinds of windows add up to all final windows', sum(kinds.values()), n)
    d.check('1 W2 = B_S + D_I + O, O calculated on its own; |B_S| <= G_U', (abs(w2 - (B + D + O)) < 1e-9, abs(B) <= G + 1e-12), (True, True))
    print('       kinds', kinds, '| no input to replace', int((v['replaceable'] == 0).sum()), '| W2 %.6f B_S %.6f D_I %.6f O %.6f G_U %.6f mm (made-up)' % (w2, B, D, O, G))
    broken = []
    for k in ('S|F0', 'N6|F0'):
        for i in np.flatnonzero(v[k] == 1):
            x = {q: y.copy() for q, y in v.items()}
            x[k][i] = 0
            q = terms(x, t)
            broken.append(abs(w2 - sum(q[1:4])) > 1e-9)
    d.check('1 the sum can fail: with any one act told as an abstention it does not hold', (len(broken) > 0, all(broken)), (True, True))

    gone, moved = [], []
    for k in ('S|F0', 'N6|F0'):
        for i in range(n):
            x = {q: y.copy() for q, y in v.items()}
            x[k][i] = np.nan
            gone.append(sum(terms(x, t)[0].values()))
    for by in (1, -1):
        q = terms({k: np.roll(y, by) for k, y in v.items()}, t)
        moved.append(abs(w2 - sum(q[1:4])) > 1e-9)
    d.check('1 any one flag missing: the kinds add up to one window less, it is not counted as an abstention', sorted(set(gone)), [n - 1])
    d.check('1 flags moved by one window, either way: the sum does not hold', moved, [True, True])

    # 2. the fit itself
    z, box = run(out / 'again')
    d.check('2 the seed run again gives the same bytes', [a for a in ('F', 'C', *K.ALL) if (out / 'again' / a).read_bytes() != (folder / a).read_bytes()], [])
    d.check('2 every flag is the decision of the fit', {k: v[k].tolist() == [float(x) for x in z.fit.acted[k]] for k in v if k != 'replaceable'},
            {k: True for k in z.fit.acted})
    one, six = v['N6-1se'] == 1, v['N6|F0'] == 1
    locked = rec(folder, 'C_product')[1]['locked']
    own = np.zeros((n, 30, 2))
    for x in box['n6'].values():
        own[x['te']] = x['c']                                # the correction of every window N6 could correct, whether it was used or not
    direct = np.zeros(n)
    for i, (m, raw, y, *_) in enumerate(rows):
        base = native.decode('MTR', m.slots, m.outs, m.physical, d.certificate(seed, i, raw)).Y[0] - z.fit.calibration[i]
        direct[i] = staged.loss(base - own[i] if one[i] else base, y)
    built = np.where(~one, locked[:, 0], np.where(six, locked[:, 1], np.nan))
    lost = int((one & ~six).sum())
    d.check('2 N6-1se on C from the flags and the sealed losses = the direct calculation, bit for bit, wherever it can be put together',
            (np.isnan(built).sum(), bool((built == direct)[~np.isnan(built)].all())), (lost, True))
    print('       ' + ('this seed shows the case for %d acts of N6-1se' % one.sum() if one.any() else 'N6-1se acts nowhere in this seed: the line above compares C-eval with itself'))
    print('       N6-1se acts in %d windows, N6 in %d; both in %d; N6-1se acts and N6 does not: %d windows, their loss on C cannot be put together' % (one.sum(), six.sum(), (one & six).sum(), lost))
    rate = {k: [(r['outer_fold'], K.fields31.back(r['chosen'])['tau']) for r in rec(folder, 'F_statistics')[0]['choices'][k]] for k in ('N6-1se', 'N6|F0')}
    d.check('2 in every fold the threshold of N6-1se is not below that of N6, so its acts are among those of N6', [a[1] >= b[1] for a, b in zip(rate['N6-1se'], rate['N6|F0'])], [True] * 5)

# 3. an act that changes nothing
fold = np.array([K.features.scenario_fold(x) for x in d.ids])
test = json.loads((folder / 'test_only.json').read_bytes())
for arm in [part + '|F0'] if part != 'fit' else []:
    i = int(np.flatnonzero(v[arm] == 1)[0])
    m, raw, y, *_ = rows[i]
    Y = native.decode('MTR', m.slots, m.outs, m.physical, raw).Y
    calibration, swaps = np.array(test['calibration'][i]), np.array([q[0] == 2 for q in m.physical])
    if arm == 'S|F0':
        j = test['s_choice'][i]
        gain = lambda y: core.K9.window_realized(Y, 0, swaps, np.repeat((Y[0] - y - calibration)[None], 5, 0))[0, j]
        middle = (Y[0] + Y[swaps][j]) / 2 - calibration
    else:
        own = np.array(test['n6'][i])
        gain = lambda y: core.Q.corr_gain((Y[0] - y - calibration)[None], own[None])[0]
        middle = Y[0] - calibration - own / 2
    rng = np.random.default_rng(6)
    for tries in range(100000):
        other = middle + (rng.normal(size=(30, 2)) * 1e-14 if tries else 0)
        if gain(other) == 0:
            break
    f = out / ('zero ' + arm[:-3])
    z1, _ = run(f, (i, other))
    v1, t1 = rec(f, 'F_acted')[1], rec(f, 'F_statistics')[1]
    d.check('3 %s, window %d after %d tries: it acts, its gain is exactly that of C-eval, and the sealed flag says that it acted' % (arm, i, tries + 1),
            (bool(z1.fit.acted[arm][i]), float(t1[arm][i] - t1['baseline'][i]), v1[arm][i]), (True, 0., 1.))
    q = K.verdict(f)
    d.check('3 %s: the records are accepted' % arm, q[:4], (0, [], 'accepted', []))
    d.check('3 %s: an act that changed nothing is told, for S it need not be: its choices are sealed' % arm, [x.split(' windows')[0] for x in q[4] if x.startswith('F_acted: %s is said' % arm)],
            [] if arm == 'S|F0' else ['F_acted: %s is said to have acted in 1' % arm])
    kinds, B, D, O, G = terms(v1, t1)
    d.check('3 %s: the four kinds and the three terms still add up' % arm, (sum(kinds.values()), abs(mean(rec(f, 'F_product')[1]['W2']) - (B + D + O)) < 1e-9), (n, True))
    for how, arms in (('this arm alone', [arm]), ('all arms', [k for k in v1 if k not in ('replaceable', 'C|F0')])):
        g = out / ('zero %s from gains, %s' % (arm[:-3], how))
        shutil.copytree(f, g)
        h = rec(f, 'F_acted')[0]
        x = {k: u.copy() for k, u in v1.items()}
        for k in arms:
            x[k] = (t1[k] != t1['baseline']).astype(float)
            h['counts'][k].update(acted=int(x[k].sum()), abstained=int(x['replaceable'].sum() - x[k].sum()))
        (g / 'F_acted').write_bytes(staged.wire(h) + b''.join(x[k].astype('<f8').tobytes() for k, _ in h['arrays']))
        q = K.verdict(g)
        why = 'S|F0 and the inputs S chose are not the same decisions' if arm == 'S|F0' else 'M1 where N6 does'
        d.check('3 %s: flags and counts worked out from the gains, %s: that window becomes an abstention, refused for that' % (arm, how), (x[arm][i], q[0], any(why in y for y in q[1])), (0., 1, True))
        print('       named:', q[1], q[3])
sys.exit(d.done())
