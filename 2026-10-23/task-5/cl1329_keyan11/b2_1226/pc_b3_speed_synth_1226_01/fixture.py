"""Fictitious ten-window inputs, no research material."""
from hashlib import sha256
from struct import pack

KEYS = tuple('abcdefghij')
SPEED = (0., .01, .02, .02, .02, .05, .1, .2, .3, .4)
FOLD = (0,1,2,3,4,0,1,2,3,4)
UNAVAILABLE = {'AutoBot': (9,), 'NDPNet': (0,3)}
DRAWS = ((1,1,1,2,3,4,5,6,7,9),
         (0,2,2,2,4,4,5,6,8,9),
         (0,0,1,1,1,1,2,5,8,8),
         (0,1,2,3,4,5,6,7,8,9),
         (1,3,3,4,6,6,6,7,7,9))
SEEDS = ('20261006','20261007','20261008')
AVG = dict(S=(0,0,6,0,4,3,-1,2,1,0),
           CG=(0,-2,1,0,-1,2,1,0,-1,0),
           C=(0,2,3,0,1,-1,3,1,2,0),
           N6=(0,1,-1,0,3,2,0,1,1,0))


def pin(draws):
    return sha256(b''.join(pack('<q', j) for row in draws for j in row)).hexdigest()


def example(model):
    repl = tuple(i not in UNAVAILABLE[model] for i in range(10))
    rows = []
    for k, seed in enumerate(SEEDS):
        base = [10+i+k for i in range(10)]
        r = dict(model=model, seed=seed, usable=True, unit='mm', basis='S0 totals', keys=KEYS, B=base)
        for j, arm in enumerate(('S','CG','C','N6')):
            r[arm] = [base[i]+v+((k-1)*(j+1) if i in (2,5,7) else 0)
                      for i,v in enumerate(AVG[arm])]
        r['W1'] = [v-b for v,b in zip(r['S'],base)]
        r['W4'] = [v-b for v,b in zip(r['N6'],base)]
        if model == 'NDPNet':
            r['W2'] = [s-n for s,n in zip(r['S'],r['N6'])]
        rows.append(r)
    return dict(model=model, keys=KEYS, speed=SPEED, fold=FOLD, replaceable=repl,
                rows=rows, draws=DRAWS, draw_sha=pin(DRAWS))
