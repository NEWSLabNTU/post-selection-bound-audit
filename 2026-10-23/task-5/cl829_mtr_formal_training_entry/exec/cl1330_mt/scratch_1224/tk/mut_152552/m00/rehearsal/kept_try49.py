"""F_gain and F_pick (mainline 2026-12-25 14:42, section 2) on a finished made-up run, from the definitions. Test only.
The menus come from the shards of the F ledger, the truth from the made-up label file, the donors from the function of the independent review with speeds and errors worked
out here; neither kept43 nor cl259_core nor cl240_core is asked. Only C-eval is taken from the fit, and has to give the stored baseline first.
  F_gain   J(S0 - c, y) - J(V_a - c, y), c = C-eval of the window: every value; at the place S chose, W1. Refused: each menu moved by one place; c with the other sign
  F_pick   for y' = S0 - e_d J0 / J0_d the first replacement with the largest J(S0, y') - J(V_a, y'), or -1 if that is not above 0: every draw. Refused: one draw one place on
  spoiled records given to check_records42.py: named in a HELD line as NOT TO BE USED or absent, and the exit code stays
Usage: kept_try49.py <data folder> <root of a finished run> <new folder>"""
import json
import shutil
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / 'code')]
import check_records42 as K
import direct41 as D
from fit29 import cl298_core, independent

DATA, RUN, OUT = (Path(x).resolve() for x in sys.argv[1:4])
OUT.mkdir()
J = lambda p: json.loads(Path(p).read_bytes())
LOG = []
TOL = 1e-7                                               # mm, the registered distance of two calculations of a loss


def check(name, got, want):
    LOG.append(got == want)
    print('ok  ' if LOG[-1] else 'FAIL', name, '\n       observed', str(got)[:600], '\n       expected', str(want)[:600], flush=True)


def records(seed):
    return {p.name: p for f in J(RUN / ('admin/HANDED_%d.json' % seed))['folders'] for p in Path(f).iterdir() if '.' not in p.name}


def fitted(seed):
    """C-eval of every window: the registered fit once more, through the plain loader."""
    box, right = {}, cl298_core.score_ext

    def keeping(*a, **k):
        box['fit'] = right(*a, **k)
        return box['fit']
    cl298_core.score_ext = keeping
    try:
        D.one(str(DATA), str(RUN), str(OUT / ('again_%d' % seed)), seed, False)
    finally:
        cl298_core.score_ext = right
    return box['fit'].calibration


def loss(path, y):
    """Mean distance over the thirty frames, mm. path (..., 30, 2)."""
    d = path - y
    return 1000 * np.hypot(d[..., 0], d[..., 1]).sum(-1) / 30


def far(stored, mine):
    """Windows in which a gain is further off than the tolerance."""
    return [i for i, (a, b) in enumerate(zip(stored, mine)) if len(a) != len(b) or (np.abs(a - b) > TOL).any()]


def other(stored, mine):
    """(window, draw) with another winner."""
    return [tuple(map(int, x)) for x in np.argwhere(stored != mine)]


def seed_try(seed):
    parts = D.made(DATA)
    ms, L, s = D.load(parts), parts['ledgers'][str(seed)], parts['labels']['seeds'][str(seed)]
    z = D.opened(s['truth']['path'], s['truth']['sha256'])
    y, c = z['y'].astype(float), fitted(seed)
    S0, V = [], []
    for m, raw in zip(ms, D.shards(L['F'])):
        q = raw['traj'][np.arange(len(raw['probs'])), raw['probs'].argmax(1)].astype(float)
        n = sum(k is not None for k in m.slots) - 1
        assert len(q) == 1 + n + n * len(m.outs)
        S0.append(q[0]), V.append(q[1 + n:])
    S0 = np.stack(S0)
    there = records(seed)
    (h, g), (hp, p) = (K.record(there[x].read_bytes()) for x in ('F_gain', 'F_pick'))
    st, pr = (K.record(there[x].read_bytes()) for x in ('F_statistics', 'F_product'))
    size = np.array([len(v) for v in V])
    base = loss(S0, y) - loss(S0 - c, y)                 # the gain of C-eval against the uncorrected S0, as the total of every policy is stored
    check('%d the stored errors of S0, and the stored gain of C-eval, come out from the ledger, the truth and this C-eval' % seed,
          [bool((np.abs(a - b) < TOL).all()) for a, b in ((pr[1]['errors'], loss(S0, y)), (st[1]['baseline'], base))], [True, True])
    check('%d replacements per window, and one value each' % seed, (g['replacements'].tolist(), len(g['gain'])), (size.tolist(), int(size.sum())))
    own = [loss(S0[i] - c[i], y[i]) - loss(V[i] - c[i], y[i]) for i in range(len(ms))]
    stored = np.split(g['gain'], np.cumsum(size)[:-1])
    check('%d every gain' % seed, far(stored, own), [])
    print('       largest distance %.1e mm in %d gains of %d windows, %d of them windows where S did not act' % (
        max(np.abs(a - b).max() for a, b in zip(stored, own) if len(a)), size.sum(), (size > 0).sum(), ((size > 0) & (st[1]['S_choice'] < 0)).sum()))
    moved = [np.roll(x, 1) for x in own]
    check('%d the menus moved by one place: refused in every replaceable window' % seed, len(far(stored, moved)), int((size > 1).sum()))
    wrong = [loss(S0[i] + c[i], y[i]) - loss(V[i] + c[i], y[i]) for i in range(len(ms))]
    check('%d C-eval with the other sign: refused' % seed, len(far(stored, wrong)) > 0, True)
    at = np.flatnonzero(st[1]['S_choice'] >= 0)
    mine = np.array([own[i][int(st[1]['S_choice'][i])] for i in at])
    check('%d where S acted, the gain at the place it chose is W1' % seed, (len(at) > 0, bool((np.abs(mine - pr[1]['W1'][at]) < TOL).all())), (True, True))
    check('%d the largest shift in the header' % seed, abs(h['largest_shift_mm'] - loss(c, 0).max()) < TOL, True)
    # the donors once more, by the function of the review, with errors and speeds from here
    size0, speed = loss(S0, y), np.array([D.context(m)[1] for m in ms])
    draws = list(independent.donor_draws([m.sid for m in ms], [m.lexical for m in ms], size0, speed, seed))
    pick, best = np.full((len(ms), 20), -1.), np.full((len(ms), 20), np.nan)
    for i, d in enumerate(draws):
        for r, k in enumerate(d):
            t = S0[i] - (S0[k] - y[k]) * (size0[i] / size0[k])
            best[i, r] = 0.
            if len(V[i]):
                gain = loss(S0[i], t) - loss(V[i], t)
                j = int(np.flatnonzero(gain == gain.max())[0])
                if gain[j] > 0:
                    pick[i, r], best[i, r] = j, gain[j]
    check('%d draws per window' % seed, p['draws'].tolist(), [float(len(d)) for d in draws])
    off = other(p['pick'], pick)
    near = [x for x in off if p['pick'][x] >= 0 and abs(loss(S0[x[0]], (t := S0[x[0]] - (S0[draws[x[0]][x[1]]] - y[draws[x[0]][x[1]]]) * (size0[x[0]] / size0[draws[x[0]][x[1]]])))
                                                      - loss(V[x[0]][int(p['pick'][x])], t) - best[x]) < 1e-9]
    check('%d every winner' % seed, (off, near), ([], []))
    print('       winners %d, none better %d, windows without a draw %d; places used up to %d' % ((pick >= 0).sum(), ((pick < 0) & ~np.isnan(best)).sum(), sum(not d for d in draws), pick.max()))
    x = pick.copy()
    w = tuple(map(int, np.argwhere(pick >= 0)[7]))
    x[w] += 1
    check('%d one winner put one place on: the comparison names window and draw' % seed, other(p['pick'], x), [w])
    fakes(seed, there, h, g, hp, p)


def fakes(seed, there, h0, g0, hp0, p0):
    size, first = g0['replacements'].astype(int), (np.cumsum(g0['replacements']) - g0['replacements']).astype(int)
    w = int(np.flatnonzero(size > 1)[0])
    drawn = int(np.flatnonzero((p0['draws'] > 0) & (size > 0))[0])

    def one(a, at, value):
        a = a.copy()
        a[at] = value
        return a
    rolled = np.concatenate([np.roll(g0['gain'][a:a + n], 1) for a, n in zip(first, size)])
    changes = {
        ('F_gain', 'absent'): None, ('F_pick', 'absent'): None,
        ('F_gain', 'each menu moved by one place'): dict(gain=rolled),
        ('F_gain', 'one value short'): dict(gain=g0['gain'][:-1]),
        ('F_gain', 'one value no number'): dict(gain=one(g0['gain'], first[w], np.nan)),
        ('F_gain', 'an error below 0 behind C-eval'): dict(gain=one(g0['gain'], first[w], 1e9)),
        ('F_gain', 'one replacement less told for one window, one more for the next'): dict(replacements=one(one(g0['replacements'], w, size[w] - 1), w + 1, size[w + 1] + 1)),
        ('F_gain', 'another gate'): 'gate', ('F_pick', 'another gate'): 'gate',
        ('F_gain', 'another order of the windows'): 'order', ('F_pick', 'another order of the windows'): 'order',
        ('F_pick', 'a place that the menu does not have'): dict(pick=one(p0['pick'], (drawn, 3), size[drawn])),
        ('F_pick', 'not a whole number'): dict(pick=one(p0['pick'], (drawn, 3), .5)),
        ('F_pick', 'less than -1'): dict(pick=one(p0['pick'], (drawn, 3), -2)),
        ('F_pick', 'nineteen draws'): dict(draws=one(p0['draws'], drawn, 19)),
        ('F_pick', 'one window told as without a donor'): dict(draws=one(p0['draws'], drawn, 0)),
        ('F_pick', 'the mean of item 12a not found again in one window'): 'mean'}

    def judge(folder):
        code, f, state, c, held, _ = K.verdict(folder)
        return code, f, [x for x in held if 'F_gain' in x or 'F_pick' in x]

    def folder(skip):
        x = OUT / ('%d_%02d' % (seed, len(list(OUT.iterdir()))))
        x.mkdir()
        for k, q in there.items():
            if k != skip:
                shutil.copy(q, x / k)
        return x
    want = judge(folder(None))
    check('%d as they are: accepted, no line about the two' % seed, want, (0, [], []))
    for (arm, name), change in changes.items():
        x, (h, v) = folder(arm), (h0, g0) if arm == 'F_gain' else (hp0, p0)
        if change is not None:
            h, v = json.loads(json.dumps(h)), {k: np.array(a) for k, a in v.items()}
            if change == 'gate':
                h['gate']['point'] += 1e-9
            elif change == 'order':
                h['order_sha256'] = '0' * 64
            elif change == 'mean':
                h['item_12a']['same_mean'] -= 1
            else:
                v.update(change)
            h['arrays'] = [[k, list(a.shape)] for k, a in v.items()]
            (x / arm).write_bytes(D.canon(h) + b''.join(a.astype('<f8').tobytes() for a in v.values()))
        code, f, held = judge(x)
        said = [q for q in held if q.startswith(arm + ': absent' if change is None else 'NOT TO BE USED, ' + arm)]
        check('%d %s, %s: named, and refuses nothing' % (seed, arm, name), (code, f, len(said) > 0, len(said) == len(held)), (0, [], True, True))
        print('      ', said[:3])


for seed in D.SEEDS:
    seed_try(seed)
print('checks=%d failed=%d' % (len(LOG), LOG.count(False)))
sys.exit(1 if LOG.count(False) else 0)
