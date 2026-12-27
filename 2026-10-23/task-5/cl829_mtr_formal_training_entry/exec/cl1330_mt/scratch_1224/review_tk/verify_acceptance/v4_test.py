"""Finding 6: the function fakes() of kept_try49 (unchanged) against an acceptance in which one comparison is silent. Here the messages are taken out behind every_gain and every_pick, and for
conditions inside one line the line is exchanged. Finding 8: equal paths in the made-up menus; kept43.picks on a menu with a doubled winner, first and last. Usage: v4_test.py <new folder>"""
import contextlib, io, sys, types
from pathlib import Path
from types import SimpleNamespace as NS
import numpy as np
BASE = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt')
R = BASE / 'first_read_two_kept'
RUN = BASE / 'scratch_1224/w/run41/v2/plain_06/root'
DATA = BASE / 'scratch_1224/w/run41/v2/varied_ppp'
sys.path[:0] = [str(R / 'rehearsal'), str(R / 'code')]
OUT = Path(sys.argv[1]).resolve(); OUT.mkdir()
text = (R / 'code/check_records42.py').read_text('utf-8')
test = (R / 'rehearsal/kept_try49.py').read_text('utf-8').split('\nfor seed in D.SEEDS:\n')[0]


def program(cut=()):
    t = text
    for a, b in cut:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    K = types.ModuleType('acceptance'); K.__file__ = str(R / 'code/check_records42.py')
    exec(compile(t, 'acceptance', 'exec'), K.__dict__)
    return K


def silent(K, name, *words):
    right = getattr(K, name)

    def f(h, v, got, ids, rows, bad):
        own = []
        right(h, v, got, ids, rows, own)
        bad += [x for x in own if not any(w in x for w in words)]
    setattr(K, name, f)
    return K


W1, BOUND, DRAWS = 'is not W1', 'an error behind C-eval', 'other draws than item 12a'
CASES = [('as it is', lambda: program()), ('W1 silent', lambda: silent(program(), 'every_gain', W1)), ('bound and below 0 silent', lambda: silent(program(), 'every_gain', BOUND)),
         ('W1, bound and below 0 silent', lambda: silent(program(), 'every_gain', W1, BOUND)), ('draws of F_projection silent', lambda: silent(program(), 'every_pick', DRAWS)),
         ('below 0 silent', lambda: program([('(left < -eps).any() or ', '')])), ('bound silent', lambda: program([(" or (abs(left - own) > h['largest_shift_mm'] + eps).any()", '')])),
         ('F_gain counts silent', lambda: program([(" or h['counts'] != dict(replaceable=int((size > 0).sum()), replacements=int(size.sum())):", ':')])),
         ('winner without a draw silent', lambda: program([(' or (x[d == 0] != -1).any()', '')])),
         ('F_pick counts silent', lambda: program([("h['counts'] != dict(replaceable=int((size > 0).sum()), empty_pool=len(f) - drawn) or h['item_12a']", "h['item_12a']")]))]
for k, (name, build) in enumerate(CASES):
    sys.argv = ['kept_try49.py', str(DATA), str(RUN), str(OUT / ('t%02d' % k))]
    T = types.ModuleType('test'); T.__file__ = str(R / 'rehearsal/kept_try49.py')
    exec(compile(test, 'test', 'exec'), T.__dict__)
    T.K = build()
    said = io.StringIO()
    with contextlib.redirect_stdout(said):
        for seed in (20261006, 20261007, 20261008):
            there = T.records(seed)
            (h, g), (hp, p) = (T.K.record(there[x].read_bytes()) for x in ('F_gain', 'F_pick'))
            T.fakes(seed, there, h, g, hp, p)
    print('%-32s checks %d failed %d %s' % (name, len(T.LOG), T.LOG.count(False), [x[5:90] for x in said.getvalue().split('\n') if x.startswith('FAIL')]), flush=True)

print('--- finding 8')
D = T.D
parts = D.made(DATA); ms = D.load(parts)
for seed in D.SEEDS:
    twice = menus = most = 0
    for m, raw in zip(ms, D.shards(parts['ledgers'][str(seed)]['F'])):
        q = raw['traj'][np.arange(len(raw['probs'])), raw['probs'].argmax(1)].astype(float)
        v = q[1 + sum(a is not None for a in m.slots) - 1:]
        if len(v):
            menus += 1; most = max(most, len(v)); twice += len(np.unique(v.reshape(len(v), -1), axis=0)) < len(v)
    print(seed, 'menus', menus, 'longest', most, 'with one path twice', twice)
import kept43
rng = np.random.default_rng(8)
n = 41; E = rng.normal(size=(n, 30, 2)); acts = {}
for i in range(n):
    L = 4; Y = rng.normal(size=(1 + 6 + 6 * L, 30, 2)).astype(np.float32).astype(float) * .3
    Y[7 + 9:7 + 18] = Y[7:7 + 9]                       # the replacements 9..17 repeat 0..8
    acts[i] = dict(Y=Y, kind=np.r_[kept43.C.A_S0, np.full(6, kept43.C.A_DEL), np.full(24, kept43.C.A_REP)])
pairs = [list(rng.choice([k for k in range(n) if k != i], 20, replace=False)) for i in range(n)]
loss = lambda p, y: 1000 * np.hypot(*np.moveaxis(p - y, -1, 0)).sum(-1) / 30
size = loss(E, 0)
first, last, cell = np.full((n, 20), -1.), np.full((n, 20), -1.), np.zeros(n)
for i in range(n):
    Y = acts[i]['Y']; best = []
    for r, k in enumerate(pairs[i]):
        t = Y[0] - E[k] * (size[i] / size[k]); g = loss(Y[0], t) - loss(Y[7:], t); w = np.flatnonzero(g == g.max())
        best.append(max(0., g.max()))
        if g.max() > 0:
            first[i, r], last[i, r] = w[0], w[-1]
    cell[i] = np.mean(best)
gate = dict(n=n, point=-1., low=-2., high=-.5, **{'pass': True})
z = NS(placebo=({('swap', 'donor'): cell}, pairs), fixed_menu=[('w%d' % i, 0, 0, 0) for i in range(n)], fit=NS(calibration=E))
out = NS(receipts=dict(F='a1' * 32), index='b1' * 32, product=NS(gate=gate))
h, v = kept43.picks(out, z, dict(E=E, acts=acts))
print('doubled paths: draws', (first >= 0).sum(), 'of them with an equal second winner', (first != last).sum(), '| kept43 = first', np.array_equal(v['pick'], first), '| kept43 = last', np.array_equal(v['pick'], last))
