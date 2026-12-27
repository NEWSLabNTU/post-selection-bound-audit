"""Trials of made-up truths on the kept rows of one seed (cut53.py): the first fit of the read, cl298_core.score_ext, called as native.fit_seed calls it, and the band of the read,
fit29.joint.band on its own 20,000 draws. To be quick only the arms W4, W2 and W1 rest on are fitted: N1 to N5, S_donor and N6-1se are left out (none of them enters C-eval, N6 or S).
Usage: try53.py <kept.npz> <new folder> <processes> sizes <axis> <push m> [...]            how far the replacement B would lead to lies from S0; prints quantiles in mm
       try53.py <kept.npz> <new folder> <processes> fit <name>,<axis>,<noise m>,<size of A mm>,<push of B m>,<none|A|B|AB>[,<name of the noise>] [...]
One line of JSON per truth goes to standard output and to <new folder>/<k>.json."""
import json
import multiprocessing as mp
import sys
import time
from pathlib import Path
from types import SimpleNamespace as NS

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / 'code')]
import common41 as c
import truths53
from fit29 import cl240_core, cl298_core, features, joint
from fit29.native import Grid, average

ade = lambda d: 1000 * np.linalg.norm(d, axis=-1).mean(-1)


def load(path):
    with np.load(path, allow_pickle=False) as z:
        d = {k: z[k] for k in z.files}
    at = np.r_[0, np.cumsum(d['count'] + 1)]
    Y = [d['paths'][a:b].astype(np.float64) for a, b in zip(at, at[1:])]
    n = len(Y)
    return NS(ids=[str(x) for x in d['ids']], lex=d['lex'], L=d['L'], v=d['v'], X=d['X'], M6=d['M6'], k0=d['k0'], Y=Y, n=n, S0=np.stack([y[0] for y in Y]), menus=[y[1:] for y in Y], index=str(d['index']),
              fold=np.array([features.scenario_fold(str(k)) for k in d['ids']]))


def truth(D, name, axis, metres, size_a, push_b, items, of_noise=None):
    e = np.stack([truths53.noise(of_noise or name, k, metres, axis) for k in D.ids])
    A, B, place = truths53.signals(name, axis, size_a / 1000, push_b, D.X, D.v, D.S0, D.menus)
    y = D.S0 + e + ('A' in items) * A + ('B' in items) * B
    return truths53.rounded(y), e, A, B, place


def fit(D, y):
    ix = np.arange(D.n)
    dev = NS(n=D.n, day=ix, rec=ix, v0=D.v, fold=D.fold, L=D.L, repl=D.L >= 1, window_id=D.ids, superset_index=D.lex)
    acts = {i: dict(Y=D.Y[i], kind=np.r_[0, np.full(len(D.Y[i]) - 1, 2)], M6=D.M6[i], k0=int(D.k0[i])) for i in np.flatnonzero(D.L >= 1)}
    cl298_core.N_ARMS = ('N6|F0',)
    return cl298_core.score_ext(dev, D.X, D.S0, D.S0 - y, acts, np.full(D.n, -1), Grid, average, lambda a: D.fold != a, strict_tables=True, workers=1, log=lambda _: None)


def one(job):
    t, (k, text) = time.time(), job
    name, axis, metres, size_a, push_b, items, *of = text.split(',')
    y, e, A, B, place = truth(DATA, name, axis, float(metres), float(size_a), float(push_b), items, *of)
    f = fit(DATA, y)
    can, base, n6, s = DATA.L >= 1, f.baseline, f.totals['N6|F0'], f.totals['S|F0']
    on = f.acted['S|F0']
    x = dict(W4=n6 - base, W2=s - n6, W1=s - base)
    out = dict(truth=text, error_of_S0_mm=float(ade(DATA.S0 - y).mean()), noise_mm=[float(q) for q in np.quantile(ade(e), (.25, .5, .75))],
               B_mm=[float(q) for q in np.quantile(ade(B[can]), (.05, .25, .5, .75, .95))], bands={k_: joint.band(v, DRAWS) for k_, v in x.items()},
               acted=dict(N6=int(f.acted['N6|F0'].sum()), S=int(on.sum()), can=int(can.sum())), S_took_the_planted_one=int((f.s_choice[on] == place[on]).sum()),
               chosen={a: [{q: o['chosen'].get(q) for q in ('alpha', 'lam', 'p', 'rate')} for o in f.per_fold[a]] for a in ('N6|F0', 'S|F0')}, seconds=round(time.time() - t))
    (OUT / ('%03d.json' % k)).write_text(json.dumps(out), 'utf-8')
    b = out['bands']
    return '%-52s W4 %7.3f [%7.3f %7.3f]  W2 %7.3f [%7.3f %7.3f]  acted N6 %4d S %4d of %d, the planted one %4d | S0 %.0f mm, noise %.0f, B %.0f | %d s' % (
        text, *b['W4'], *b['W2'], out['acted']['N6'], out['acted']['S'], out['acted']['can'], out['S_took_the_planted_one'], out['error_of_S0_mm'], out['noise_mm'][1], out['B_mm'][2], out['seconds'])


if __name__ == '__main__':
    t0 = time.time()
    DATA, OUT, k, what, rest = load(sys.argv[1]), Path(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5:]
    OUT.mkdir(mode=0o700)
    if what == 'sizes':
        can = np.flatnonzero(DATA.L >= 1)
        for push in map(float, rest[1:]):
            _, B, place = truths53.signals('sizes', rest[0], 0., push, DATA.X, DATA.v, DATA.S0, DATA.menus)
            b, axis = B[can], truths53.AXIS[truths53.OTHER[rest[0]]]
            there = np.abs(b @ axis).mean(1) * 1000
            print('push %4.0f mm %s | mean distance of the chosen replacement from S0, 5 25 50 75 95 %%:' % (1000 * push, truths53.OTHER[rest[0]]), np.round(np.quantile(ade(b), (.05, .25, .5, .75, .95)), 1),
                  '| of it along that axis:', np.round(np.quantile(there, (.05, .25, .5, .75, .95)), 1), flush=True)
    else:
        DRAWS = c.registered(DATA.n)
        jobs = list(enumerate(rest))
        if k == 1:
            for j in jobs:
                print(one(j), flush=True)
        else:
            with mp.get_context('fork').Pool(k, maxtasksperchild=1) as pool:
                for x in pool.imap(one, jobs, chunksize=1):
                    print(x, flush=True)
    print('done, %.0f s' % (time.time() - t0))
