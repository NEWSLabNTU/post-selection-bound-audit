"""Page line 27: e, delta, D, g, B, L, K, the 1 mm bands and the bound are those of addendum v0.10. projection39 repeats the body of
cl485_core.Seed.add(). Here the registered Seed.add() itself, on windows whose inputs all retain 0..5 in that order with the winner among
them and no ties, against projection39.window() and accumulator(). Donors: my own draws. Also B and the bound by a loop of my own."""
import json
import numpy as np
import made35 as d
import projection39 as P
K = P.ready(); rng = np.random.default_rng(5)
def show(seed):
    W = [d.window(seed, i, 6, True, 'six') for i in range(d.n)]
    rows = [P.window(K, m.sid, len(m.outs), [t[0] for t in m.physical], raw['traj'].astype(float), raw['kept_ids'], raw['probs'], y) for m, raw, y, *_ in W]
    away = {k: K.ref.unit(np.array([r.fields[k].error for r in rows])) for k in P.METHODS}
    draw = [rng.integers(0, d.n, 20) if i % 6 else np.array([], int) for i in range(d.n)]
    ours, theirs = P.accumulator(K), K.Seed()
    worst = 0.
    for (m, raw, y, *_), r, k in zip(W, rows, draw):
        don = {q: v[k] for q, v in away.items()}
        ours.add(r, don)
        theirs.add(m.sid, raw['traj'][:, :6], raw['probs'][:, :6], y, np.array([t[0] for t in m.physical]), len(m.outs), don)
        # by hand: least ADE of the six, D, g, B of every deletion
        ade = [[1000 * np.mean([np.hypot(*(p[t] - y[t])) for t in range(30)]) for p in q[:6].astype(float)] for q in raw['traj'][:3]]
        a0 = int(np.argmin(ade[0])); e = raw['traj'][0, a0].astype(float) - y
        for j in (1, 2):
            b = int(np.argmin(ade[j])); dl = raw['traj'][j, b].astype(float) - raw['traj'][0, a0].astype(float)
            worst = max(worst, abs(ade[0][a0] - ade[j][b] - r.fields['min6'].d[j - 1]), np.abs(dl - r.fields['min6'].delta[j - 1]).max())
    a, ta = ours.finish(); b, tb = theirs.finish()
    norm = lambda x: json.dumps(P.writers._clean(x), sort_keys=True)
    b['variants'] = {k: b['variants'][k] for k in a['variants']}
    print(seed, 'point the same:', norm(a) == norm(b), '| rows the same:', all(np.array_equal(ours.rows[k], theirs.rows[k]) for k in ours.rows))
    drop = lambda t: {k: v for k, v in t.items() if k not in ('magnitude_motion', 'sign_motion')}
    print('   companion the same:', all(norm(drop(ta[m][g])) == norm(drop(tb[m][g])) for m in P.METHODS for g in P.GROUPS), '| D and delta by hand differ by at most', worst,
          '| losses', a['primary']['losses'], 'switched among', len(d.ids), 'windows')
for s in d.SEEDS[:2]: show(s)
