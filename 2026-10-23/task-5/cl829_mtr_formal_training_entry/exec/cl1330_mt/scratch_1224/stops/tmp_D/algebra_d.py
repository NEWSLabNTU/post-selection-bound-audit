"""Area D, own check with random numbers only: no ledger, no label, no record of the task is opened. It feeds random gain vectors of the shape
the program makes (W4 = n6 - b, W2 = s - n6, W1 = s - b) through dual.one, joint.summarize, dual.summarize, fitted24, attach_executed,
main_table and the supplement, and prints which rule refuses. Asks whether the rules of area D hold by construction."""
import sys
import time
import traceback
from pathlib import Path
from types import SimpleNamespace as NS

import numpy as np

V = Path(sys.argv[1])
sys.path.insert(0, str(V))
import mtr_parent29
import paper29
from fit29 import dual, executed29, fitted24, joint, three_r3

SEEDS = joint.__dict__.get('SEEDS', (20261006, 20261007, 20261008))
N = int(sys.argv[2])
rng = np.random.default_rng(5)
M = np.random.Generator(np.random.PCG64(1)).integers(0, N, (20000, N)).astype(np.int16)


def product(scale, s_acts, n6_acts, noise, adverse=0.):
    b = scale * rng.standard_t(2, N)
    L = rng.integers(0, 4, N)
    aS = (rng.random(N) < s_acts) & (L > 0)
    a6 = (rng.random(N) < n6_acts) & (L > 0)
    s, n6 = b.copy(), b.copy()
    s[aS] = s[aS] + (scale * rng.standard_t(2, N))[aS]
    n6 = b + np.where(a6, scale * rng.standard_t(2, N), 0.)
    ext = scale * rng.standard_t(2, N)
    w4, w2, w1 = n6 - b, s - n6, s - b
    e = lambda x: x + noise * rng.uniform(-1, 1, N)
    ind = dict(C=e(b) + adverse, W1=np.where(aS, e(w1), 0.), W3=e(ext), W4=np.where(a6, e(w4), 0.) + adverse)
    ind['W2'] = ind['W1'] - np.where(a6, ind['W4'], 0.) if not adverse else w2 + 0.
    choice = np.where(aS, rng.integers(0, 31, N), -1)
    fit = NS(baseline=b, external=ext, totals={'N6|F0': n6, 'S|F0': s}, acted={'S|F0': aS}, s_choice=choice)
    z = NS(gate={'pass': True}, W1=w1, W2=w2, W3=ext, W4=w4, fit=fit, independent=ind)
    z.executed = executed29.seed(w1, w4, w2, aS, choice, [int(x) for x in L], ind, int(aS.sum()), 1e-7)
    return z


def case(name, scale=300., s_acts=.5, n6_acts=.5, noise=1e-12, passing=3, absent=(), adverse=0.):
    t = time.time()
    where = 'dual.one'
    try:
        z = {s: product(scale, s_acts, n6_acts, noise, adverse) for s in SEEDS}
        ids = tuple(map(str, range(N)))
        blank = {(m, p): np.zeros(N) for m in ('swap', 'native') for p in ('donor', 'sign', 'rot', 'true')}
        products, executed = {}, {}
        for k, s in enumerate(SEEDS):
            if k >= passing:
                products[s] = NS(gate={'pass': False})
                continue
            q = z[s]
            products[s] = NS(gate=q.gate, W1=q.W1, W2=q.W2, W3=q.W3, W4=q.W4, duals=dual.one(q, N, 1e-7), placebo=(blank,))
            executed[s] = dict(absent='tried') if s in absent else q.executed
        errors = {s: np.abs(scale * rng.standard_t(3, N)) + 1. for s in SEEDS}
        where = 'joint.summarize'
        report = joint.summarize(products, {s: ids for s in SEEDS}, errors, M)
        where = 'dual.summarize'
        report['decomposition'] = dual.summarize(products, report, M, joint.band)
        where = 'fitted24'
        report['gain24'] = fitted24.after_joint(products, report, ids)
        report['gain24'] = three_r3.attach_executed(report, products, executed)
        where = 'main_table'
        got = []
        sink = NS(receive_primary_once=lambda x: got.append(x) is None, receive_supplement_once=lambda x: got.append(x) is None)
        code, note = mtr_parent29.close(NS(internal=report), dual.COLUMNS, paper29, sink)
        side = report['gain24']
        state = [r[-1] for r in (x.split('\t') for x in got[1].splitlines()[1:])] if len(got) > 1 else None
        blanks = [sum(c == '' for c in x.split('\t')) for x in got[1].splitlines()[1:]] if len(got) > 1 else None
        print(name, '| exit', code, note, '|', side and side['executed_status'], state, blanks, '| %.0f s' % (time.time() - t), flush=True)
    except Exception as e:
        f = traceback.extract_tb(e.__traceback__)
        print(name, '| REFUSED in', where, type(e).__name__, e, '|', ' < '.join('%s:%d' % (Path(x.filename).name, x.lineno) for x in f[::-1][:4]), flush=True)


case('usual')
case('100 m', scale=1e5)
case('10 km', scale=1e7)
case('S never acts', s_acts=0.)
case('N6 never acts', n6_acts=0.)
case('neither acts', s_acts=0., n6_acts=0.)
case('two pass', passing=2)
case('one passes', passing=1)
case('none passes', passing=0)
case('executed share of 07 absent', absent=(20261007,))
case('second fit 0.9 of the tolerance off in C and in W4, same side', adverse=.9e-7)
