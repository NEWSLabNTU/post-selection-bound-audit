"""How often the largest gain of a draw is reached by more than one replacement in the made-up run the test uses, and whether a program that takes the last of
equal ones would be found by the comparison of kept_try49.py. Usage: f_ties.py <new folder>"""
import sys, types
from pathlib import Path
import numpy as np
R = Path(r'D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept')
RUN = Path(r'D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1330_mt\scratch_1224\w\run41\v2\plain_06\root')
DATA = Path(r'D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1330_mt\scratch_1224\w\run41\v2\varied_ppp')
sys.path[:0] = [str(R / 'rehearsal'), str(R / 'code')]
test = (R / 'rehearsal/kept_try49.py').read_text('utf-8').split('\nfor seed in D.SEEDS:\n')[0]
sys.argv = ['kept_try49.py', str(DATA), str(RUN), sys.argv[1]]
T = types.ModuleType('test'); T.__file__ = str(R / 'rehearsal/kept_try49.py')
exec(compile(test, 'test', 'exec'), T.__dict__)
D, K, loss = T.D, T.K, T.loss
for seed in D.SEEDS:
    parts = D.made(DATA); ms = D.load(parts); L, s = parts['ledgers'][str(seed)], parts['labels']['seeds'][str(seed)]
    y = D.opened(s['truth']['path'], s['truth']['sha256'])['y'].astype(float)
    S0, V = [], []
    for m, raw in zip(ms, D.shards(L['F'])):
        q = raw['traj'][np.arange(len(raw['probs'])), raw['probs'].argmax(1)].astype(float)
        k = sum(a is not None for a in m.slots) - 1
        S0.append(q[0]); V.append(q[1 + k:])
    S0 = np.stack(S0); size0 = loss(S0, y); speed = np.array([D.context(m)[1] for m in ms])
    draws = list(T.independent.donor_draws([m.sid for m in ms], [m.lexical for m in ms], size0, speed, seed))
    stored = K.record(T.records(seed)['F_pick'].read_bytes())[1]['pick']
    ties = last = won = 0
    for i, d in enumerate(draws):
        for r, k in enumerate(d):
            if len(V[i]):
                g = loss(S0[i], t := S0[i] - (S0[k] - y[k]) * (size0[i] / size0[k])) - loss(V[i], t)
                w = np.flatnonzero(g == g.max())
                if g.max() > 0:
                    won += 1; ties += len(w) > 1; last += w[-1] != stored[i, r]
    same = sum(len(np.unique(v.reshape(len(v), -1), axis=0)) < len(v) for v in V if len(v))
    print(seed, 'draws with a winner', won, '| largest gain reached by several replacements', ties, '| the last of equal ones would differ from the record in', last, 'draws | menus that hold one path twice', same, 'of', sum(len(v) > 0 for v in V),
          '| windows without a donor', sum(not d for d in draws), '| tiers', np.bincount(np.searchsorted([.5, 5.], speed, side='right'), minlength=3).tolist())
