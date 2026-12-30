"""Checks behind supplement 03, fourteenth edition. Synthetic numbers only, numpy only. Needs debt_ledger_check.py beside it.
1  The swap rule itself (score, scale of the prior, 12-point gate, both picked on the other four folds) run on two menus that are the same wherever no direct correction fired: the refitted borrowed arm still differs there.
2  Handing the own weight to the borrowed menu, alone: right when the moves are the same, wrong when the borrowed ones are merely longer.
3  A borrowed menu used three ways in one opponent: nothing is left over where the menus are the same, on random problems.
4  Projection per unit of path: an advantage that is only a matter of which windows are entered, and one that this hides.
5  The exact split of that advantage: windows and frames, closeness to the direct correction, the rest. Codex's two worlds told apart by it.
6  Two inequalities of Codex on random vectors.
7  Time. Needs one_family_check.py beside it.
Residual u = target minus calibrated output. Lengths in mm where a unit matters."""
import hashlib, os, sys
import numpy as np

here = os.path.dirname(os.path.abspath(__file__)); raw = open(os.path.join(here, 'debt_ledger_check.py'), 'rb').read(); assert hashlib.sha256(raw).hexdigest() == '79c955638cb7a64270003dda26d36866c8ea08425157595bc13e6087045f0f4f'; exec('\n'.join(raw.decode('utf8').splitlines()[8:38]))  # length, move, fit
print(sys.version.split()[0], np.__version__); LAMS = (.1, .2, .3, .5, .7, 1., 1.5, 2.); RATES = (.01, .02, .05, .10, .15, .25, .35, .50, .75); L = lambda x: np.sqrt((x ** 2).sum(-1))


def score(p, menu):  # p [n,2] prior, menu [n,M,2]: how much closer to the scaled prior the best candidate gets, and which one it is
    out = []
    for lam in LAMS: s = L(lam * p)[:, None] - L(lam * p[:, None] - menu); j = s.argmax(1); out.append((s[np.arange(len(j)), j], j))
    return out


def pick(tab, u, menu):  # largest mean gain on the training windows; ties to the smaller scale, then the lower rate, then the earlier grid point
    c = []
    for i, (s, j) in enumerate(tab):
        g = L(u) - L(u - menu[np.arange(len(j)), j])
        for k, tau in enumerate([np.inf] + [np.quantile(s, 1 - r) for r in RATES] + [-np.inf, 0.]): on = s > tau; c.append(((g * on).mean(), i, on.mean(), k, tau))
    m = max(x[0] for x in c); return min((x for x in c if m - x[0] <= 1e-6), key=lambda x: (x[1], x[2], x[3]))


def executed(tab, ch, menu): s, j = tab[ch[1]]; return menu[np.arange(len(j)), j] * (s > ch[4])[:, None]


print('1. five folds of 13 windows; in one of each 13 no direct correction fires, and there the two menus are the same')
fold = np.repeat(np.arange(5), 13); still = np.tile(np.arange(13) == 12, 5); sg = np.tile([1., -1] * 7, 5)[:65]; one = np.ones(65)
u = np.stack([one, np.where(still, 1.2, 1.) * sg], 1); own = u[:, None].copy(); far = np.where(still, 1., -1.)[:, None, None] * np.stack([np.zeros(65), u[:, 1]], 1)[:, None] + np.stack([one, np.zeros(65)], 1)[:, None]; p = np.stack([np.where(still, .5, 1.), np.zeros(65)], 1); cg = np.where(still, 0., 1.)[:, None] * np.stack([one, np.zeros(65)], 1)
assert (own[still] == far[still]).all(); s, t, t0, al, be, V, W, Vd = (np.zeros((65, 2)), np.zeros((65, 2)), np.zeros((65, 2)), np.zeros(65), np.zeros(65), np.zeros((65, 2)), np.zeros((65, 2)), np.zeros((65, 2))); seen = set()
for a in range(5):
    tr, te = fold != a, fold == a; So, Sf = score(p, own), score(p, far); cut = lambda T, i: [(x[i], y[i]) for x, y in T]; co, cf = pick(cut(So, tr), u[tr], own[tr]), pick(cut(Sf, tr), u[tr], far[tr]); seen.add((LAMS[co[1]], co[4], LAMS[cf[1]], cf[4]))
    for arm, T, ch, menu in ((s, So, co, own), (t, Sf, cf, far), (t0, Sf, co, far)): arm[te] = executed(cut(T, te), ch, menu[te])
    so, sf = executed(cut(So, tr), co, own[tr]), executed(cut(Sf, tr), cf, far[tr]); w0, b0 = fit(u[tr], cg[tr][:, None], nonneg=(0,)); wv, bv = fit(u[tr], np.stack([cg[tr], so], 1), nonneg=(0, 1)); ww, bw = fit(u[tr], np.stack([cg[tr], sf], 1), nonneg=(0, 1)); wv = wv if b0 - bv > 1e-6 else np.r_[w0, 0.]; ww = ww if b0 - bw > 1e-6 else np.r_[w0, 0.]
    al[te], be[te] = wv[1], ww[1]; Vd[te] = wv[0] * cg[te]; V[te] = Vd[te] + wv[1] * s[te]; W[te] = ww[0] * cg[te] + ww[1] * t[te]
J = lambda x, i=np.ones(65, bool): (L(u - x) * i).sum() / 65; axis = p * [1, 0]
print('   rule picked for the own menu: scale %.1f, gate %.0f; for the borrowed menu: scale %.1f, gate %.0f. In the still windows the own menu is used in %d of 5, the borrowed one in %d of 5; by the own rule in %d of 5' % (*list(seen)[0], (L(s[still]) > 0).sum(), (L(t[still]) > 0).sum(), (L(t0[still]) > 0).sum())); assert len(seen) == 1
left = lambda cols: min(fit(u[still], np.stack(cols, 1), nonneg=tuple(range(1, len(cols))), w=st)[1] for st in [np.zeros(len(cols))] + [np.eye(len(cols))[k] for k in range(1, len(cols))]) * still.sum() / 65 - J(V, still); a_, b_ = al[:, None], be[:, None]
print('   still windows, own against borrowed with its own rule and weight %+.4f = weight %+.4f + rule %+.4f + menu %+.4f' % (J(W, still) - J(V, still), J(W, still) - J(Vd + a_ * t, still), J(Vd + a_ * t, still) - J(Vd + a_ * t0, still), J(Vd + a_ * t0, still) - J(V, still)))
print('   left over there: borrowed menu used one way %+.4f, less the charge for unequal weights %+.4f, own weight given as well %+.4f, own rule and weight given as well %+.4f' % (left([axis[still], W[still]]), left([axis[still], W[still]]) - (np.abs(al - be) * L(t) * still).sum() / 65, left([axis[still], W[still], (a_ * t)[still]]), left([axis[still], W[still], (a_ * t)[still], (a_ * t0)[still]])))

print('2. target 1 everywhere, own move 1, borrowed move 2: own weight 1, borrowed weight 0.5')
print('   error with the borrowed menu at its own weight %.1f, at the own weight %.1f; "own weight handed over" says the own menu is ahead by %.1f, though half the borrowed move is the own move' % (abs(1 - .5 * 2), abs(1 - 1 * 2), abs(1 - 2) - 0))

print('3. random problems, 60 frames, two free columns, the borrowed menu used three ways, own arm = one of the ways wherever the menus agree')
r = np.random.default_rng(8); worst = [-9., -9.]; two = lambda K, u: min(fit(u, K, nonneg=(2, 3, 4), w=st)[1] for st in [np.zeros(5)] + [np.eye(5)[k] for k in (2, 3, 4)])
for i in range(400):
    x = r.normal(size=(60, 5, 2)) * 40; uu = r.normal(size=(60, 2)) * 60 + x[:, :2].sum(1) * r.normal(); v = x[:, 4]; worst[0] = max(worst[0], two(x, uu) - L(uu - v).mean()); worst[1] = max(worst[1], two(x, uu) - min(fit(uu, x[:, :3], nonneg=(2,))[1], *(L(uu - x[:, k]).mean() for k in (2, 3, 4))))
print('   400 problems: left over where the menus agree at most %+.1e, against the best single use at most %+.1e' % tuple(worst))

print('4. two kinds of window, equally many; numbers are cosines between the move and what is still needed; every move has length 1')
def ratio(cos, share): return (np.array(cos) * share).sum() / np.sum(share)
def split(co, cb, so, sb): so, sb = np.array(so) / np.sum(so), np.array(sb) / np.sum(sb); co, cb = np.array(co), np.array(cb); return ratio(co, so) - ratio(cb, sb), ((co - cb) * (so + sb) / 2).sum(), ((co + cb) / 2 * (so - sb)).sum()
print('   same directions, own enters only the easy kind: advantage %+.3f = direction %+.3f + where %+.3f' % split((.9, .1), (.9, .1), (1, 0), (1, 1)))
print('   own better in both kinds, but enters the hard one more: advantage %+.3f = direction %+.3f + where %+.3f' % split((.9, .3), (.8, .2), (.1, .9), (.9, .1)))
print('   first example, but the borrowed arm\'s path is given the direction left after the own gate, zero in the hard kind: direction reads %+.3f, where %+.3f' % ((lambda d: (d, .4 - d))(.5 * (0. - (.9 + .1) / 2 + .9 / 2) * 1.)))

def full_split(u, s, sp, t0, tp, prior):
    """sp, tp: the moves the rule would make before its gate (same as executed where it fired). advantage of s over one borrowed arm per unit of path = where + direction; direction = along the axis of the prior + off it, frame by frame"""
    un = lambda x: np.divide(x, L(x)[:, None], out=np.zeros_like(x), where=L(x)[:, None] > 0); d = lambda a, b: (a * b).sum(-1); uh, es, et, ep = un(u), un(sp), un(tp), un(prior); ws, wt = L(s) / L(s).sum(), L(t0) / L(t0).sum(); m = (ws + wt) / 2; cs, ct = d(uh, es), d(uh, et)
    along = (m * d(uh, ep) * (d(es, ep) - d(et, ep))).sum(); R = lambda x: 2 * d(ep, x)[:, None] * ep - x; off = (m * (cs - ct - d(uh, R(es)) + d(uh, R(et)))).sum() / 2; rs, r0 = (d(uh, s)).sum() / L(s).sum(), (d(uh, t0)).sum() / L(t0).sum(); return dict(adv=rs - r0, where=((cs + ct) / 2 * (ws - wt)).sum(), along=along, off=off)

print('5. the split adds up; Codex\'s two worlds')
bad = 0.
for i in range(500):
    x = r.normal(size=(6, 80, 2)) * r.lognormal(0, 1, (6, 80, 1)); g1, g2 = (r.random((2, 80)) < r.uniform(.2, 1, (2, 1))); o = full_split(x[0], x[1] * g1[:, None], x[1], x[2] * g2[:, None], x[2], x[3]); q = full_split(x[0], x[2] * g2[:, None], x[2], x[1] * g1[:, None], x[1], x[3]); bad = max(bad, abs(o['adv'] - o['where'] - o['along'] - o['off']), *(abs(o[k] + q[k]) for k in o)); y = full_split(x[0], x[1] * g1[:, None], x[1], x[1] * g1[:, None], x[1], x[3]); bad = max(bad, *(abs(v) for v in y.values()))
print('   500 random cases: parts miss the total by at most %.1e, arms exchanged every part changes sign; same menu and rule, every part 0' % bad)
sig, tau = np.array([[-1, -1, 1, 1], [-1, 1, -1, 1]], float); u4 = np.stack([np.full(4, 1.8), .6 * sig], 1); s4, t4 = np.stack([np.full(4, .8), .6 * sig], 1), np.stack([np.full(4, .8), .6 * tau], 1)
for nm, g, lft in (('one', np.array([[1., 0]] * 4), .6), ('two', s4, 0.)):
    o = full_split(u4, s4, s4, t4, t4, g); print('   world %s (what no opponent wins back: %.1f): advantage %+.4f = where %+.4f + direction along the direct correction %+.4f + off that axis, half of what reflecting both arms changes, %+.4f' % (nm, lft, o['adv'], o['where'], o['along'], o['off']))

fr = np.array([(.8, .8), (.8, .2), (.2, .8), (.2, .2)])
for nm, gs, gt in (('own .5, borrowed .1', .5, .1), ('own .5, borrowed .5', .5, .5)):
    a, dr_, wh = split(fr[:, 0], fr[:, 1], (fr[:, 0] > gs) * 1., (fr[:, 1] > gt) * 1.); print('   four windows, menus equally good, gate on the own cosine at %s: direction both ways %+.3f; no gate %+.3f' % (nm, dr_, (fr[:, 0] - fr[:, 1]).mean()))
print('   two windows, own points worse in both: advantage %+.2f = direction %+.2f + where %+.2f' % split((.8, -.8), (1., -.6), (9, 1), (1, 9)))

print('6. two inequalities of Codex, on random vectors')
v, x, y = r.normal(size=(3, 200000, 2)) * r.lognormal(0, 1, (3, 200000, 1)); D = lambda q: L(v) - L(v - q); I = D(x) + D(y) - D(x + y); print('   what a swap loses once a correction is in place, outside its two bounds by at most %.1e' % max(0., (L(x + y) - L(x) - L(y) - I).max(), (I - L(x) - L(y) + L(x - y)).max()))
v, x = r.normal(size=(2, 3000, 20, 2)) * r.lognormal(0, 1, (2, 3000, 20, 1)); m = lambda q: q.mean(1); G, P_, g = m((v * x).sum(-1) / L(v)), m(L(x)), m(L(v) - L(v - x)); print('   gain at a share of the path, outside its bounds by at most %.1e' % max(0., *(max((k * g - f).max(), (f - np.minimum(k * G, g + P_ * (1 - k))).max()) for k in np.linspace(0, 1, 41) for f in [m(L(v) - L(v - k * x))])))

print('7. time at the size of a real cell: 3,247 windows, 30 frames, three seeds, two speed groups')
import time
src = open(os.path.join(here, 'one_family_check.py'), encoding='utf8').read().splitlines(); assert hashlib.sha256(open(os.path.join(here, 'one_family_check.py'), 'rb').read()).hexdigest() == 'ebde1cfd3338569f5bea2508edad2d81b441a3bd1a1f857c00c8608f75777000'; k = next(i for i, l in enumerate(src) if l.startswith('def certify(')); psum = lambda a: np.add.reduce(np.ascontiguousarray(a).ravel()); exec('\n'.join(src[k:next(i for i in range(k + 1, len(src)) if src[i] and src[i][0] != ' ')]))
r = np.random.default_rng(3); n, F = 3247, 30; a, b = r.normal(size=(n * F, 2)) * 100, r.normal(size=(n * F, 10, 2)) * 20; grp = r.random(n) < .3; still = r.random(n) < .5; tick = np.zeros(2); reps = 3
for _ in range(reps):
    c = r.multinomial(n, np.full(n, 1 / n)).astype(float)
    for s in (0, 1):
        for o, rows, cols, nn in ((0, ~still, [0, 1, 2, 3, 4], (3, 4)), (0, still, [5, 6], ()), (1, ~still, [0, 1, 2, 3, 4, 7, 8, 9], (3, 4, 5, 6, 7)), (1, still, [5, 6, 7, 8, 9], (2, 3, 4))): i = np.repeat(rows & (grp == s), F); cc = np.repeat(c[rows & (grp == s)], F); A, K = a[i], b[i][:, cols]; t_ = time.time(); w = fit(A, K, nonneg=nn, c=cc)[0]; certify(A, K, w, nn, cc); tick[o] += time.time() - t_
tick *= 3 / reps; print('   one draw: second step %.2f s, third step with three uses %.2f s; 2,000 draws of both %.0f min on one core' % (*tick, tick.sum() * 2000 / 60))
print('done')
