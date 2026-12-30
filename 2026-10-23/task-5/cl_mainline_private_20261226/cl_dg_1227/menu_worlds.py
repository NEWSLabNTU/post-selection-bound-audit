"""Synthetic worlds with the swap rule as it is run: score = how much closer to the scaled prior a candidate gets, best candidate per window, scale of the prior (8 values) and gate (12 points) picked together on the other four folds. numpy only.
Three arms per window: s, the own menu; t, a borrowed menu, rule picked again for it; t0, the borrowed menu under the own rule, scale and gate left alone. s1, the own menu under the rule picked for the borrowed one; gs, gt, the candidate of either menu closest to one ungated prior. Used by one_change_check.py. python menu_worlds.py N runs the direction measures on N batches of every world."""
import sys
import numpy as np

F, DIM, M, ST = 6, 60, 8, np.linspace(1 / 6, 1, 6); LAMS = (.1, .2, .3, .5, .7, 1., 1.5, 2.); RATES = (.01, .02, .05, .10, .15, .25, .35, .50, .75)
norm = lambda x: np.sqrt((x ** 2).sum(-1)); err = lambda x: norm(x).mean(1); prof = lambda m: m[:, None, :] * ST[None, :, None]; dot = lambda a, b: (a * b).sum(-1); unit = lambda x: np.divide(x, norm(x)[..., None], out=np.zeros_like(x), where=norm(x)[..., None] > 0)


def ridge(z, u, al): m = z.mean(0); y = u.reshape(len(u), -1); ym = y.mean(0); A = z - m; return np.linalg.solve(A.T @ A + al * np.eye(DIM), A.T @ (y - ym)), m, ym


def score(ph, menu):
    d = menu[:, :, None, :] * ST[None, None, :, None]; out = []
    for lam in LAMS: p = lam * ph; s = norm(p).mean(1)[:, None] - norm(p[:, None] - d).mean(2); j = s.argmax(1); out.append((s[np.arange(len(j)), j], j))
    return out


def pick(scores, gains):  # largest mean gain; ties to the smaller scale, then the lower rate, then the earlier grid point
    c = []
    for i, (s, g) in enumerate(zip(scores, gains)):
        for k, tau in enumerate([np.inf] + [np.quantile(s, 1 - r) for r in RATES] + [-np.inf, 0.]): on = s > tau; c.append(((g * on).mean(), i, on.mean(), k, tau))
    top = max(x[0] for x in c); return min((x for x in c if top - x[0] <= 1e-6), key=lambda x: (x[1], x[2], x[3]))


def world(seed, own=0., prior=.5, size=.05, product=False, same_where_still=False, where=0., n=3247, al=1000., grid=(0., .2, .4, .6, .8, .95)):
    """own: strength of what only the own menu shows (which side); product: that thing is a product of two prior features; where: the own menu shows, through how far its candidates move, in which windows the prior is right, and nothing about which way"""
    r = np.random.default_rng(seed); beta = np.random.default_rng(4242).normal(size=DIM); beta /= np.linalg.norm(beta); z = r.normal(size=(n, DIM)); g = z @ beta; g2 = r.normal(size=n); g2 = z[:, 0] * z[:, 1] if product else g2; rr = np.exp(r.normal(np.log(170), .9, n)); v = np.stack([r.normal(size=n), .5 * r.normal(size=n)], -1); h = np.ones(n, bool)
    if where: h = np.random.default_rng([int(r.integers(1 << 30)), 5]).random(n) < .5
    v[:, 0] += prior * g * (np.where(h, 2., 0.) if where else 1.) + own * g2; v /= norm(v)[:, None]; bend = r.normal(size=(n, 1, 2)) * .35 * np.linspace(-1, 1, F)[None, :, None]; u = (rr * np.abs(r.normal(1, .25, n)))[:, None, None] * (prof(v) + bend)
    menu = rr[:, None, None] * (size * r.normal(size=(n, M, 2)) * np.where(h, 1. + where, 1. - where)[:, None, None] + np.stack([own * .9 * g2, np.zeros(n)], -1)[:, None, :]); fold = r.integers(0, 5, n); group = (r.random(n) < .3).astype(int)
    p = np.random.default_rng([seed, 99]).permutation(n); d = np.empty(n, int); d[p] = np.roll(p, 1); far = menu[d] / rr[d][:, None, None] * rr[:, None, None]; mods = {}; b0 = err(u)
    for a in range(5):
        for b in range(a, 5): k = (fold != a) & (fold != b); mods[a, b] = ridge(z[k], u[k], al)
    P = {(a, b): ((z[fold == b] - mods[min(a, b), max(a, b)][1]) @ mods[min(a, b), max(a, b)][0] + mods[min(a, b), max(a, b)][2]).reshape(-1, F, 2) for a in range(5) for b in range(5)}; gate = {}
    for a in range(5):
        oth = [b for b in range(5) if b != a]; i = np.concatenate([np.flatnonzero(fold == b) for b in oth]); pp = np.concatenate([P[a, b] for b in oth]); q = err(pp); gg = b0[i] - err(u[i] - pp); best = max(((gg * (q > np.quantile(q, x) if x else 1)).mean(), x) for x in grid)[1]; gate[a] = np.quantile(q, best) if best else -1.
    still = np.zeros(n, bool)
    for a in range(5): still[fold == a] = err(P[a, a]) <= gate[a]
    if same_where_still: far[still] = menu[still]
    out = {k: np.zeros((n, F, 2)) for k in ('s', 't', 't0', 's_pre', 't_pre', 't0_pre', 's1', 's1_pre', 'gs', 'gt', 'prior')}; train, rule = {}, []
    for a in range(5):
        oth = [b for b in range(5) if b != a]; ch, tab = {}, {}
        for tag, mn in (('s', menu), ('t', far)):
            tab[tag] = [score(P[a, b], mn[fold == b]) for b in oth]; ch[tag] = pick([np.concatenate([x[k][0] for x in tab[tag]]) for k in range(8)], [np.concatenate([b0[fold == b] - err(u[fold == b] - prof(mn[fold == b][np.arange((fold == b).sum()), x[k][1]])) for b, x in zip(oth, tab[tag])]) for k in range(8)])
        move = lambda mn, T, c, i: (lambda s, m: (m * (s > c[4])[:, None, None], m))(T[c[1]][0], prof(mn[i][np.arange(i.sum()), T[c[1]][1]]))
        for k, b in enumerate(oth): i = fold == b; train[a, b] = (P[a, b], move(menu, tab['s'][k], ch['s'], i)[0], move(far, tab['t'][k], ch['t'], i)[0])
        i = fold == a; So, Sf = score(P[a, a], menu[i]), score(P[a, a], far[i]); out['s'][i], out['s_pre'][i] = move(menu, So, ch['s'], i); out['t'][i], out['t_pre'][i] = move(far, Sf, ch['t'], i); out['t0'][i], out['t0_pre'][i] = move(far, Sf, ch['s'], i); out['s1'][i], out['s1_pre'][i] = move(menu, So, ch['t'], i); out['gs'][i], out['gt'][i] = (prof(mn[i][np.arange(i.sum()), T[5][1]]) for mn, T in ((menu, So), (far, Sf))); out['prior'][i] = P[a, a]; rule.append((ch['s'][1], ch['s'][4], ch['t'][1], ch['t'][4]))
    return dict(u=u, fold=fold, group=group, still=still, gate=gate, train=train, rule=np.array(rule), rr=rr, **out)


PARTS = 'advantage where direction'.split()


def split(w, arm, draws=None):
    """the own menu's advantage per unit of path over a borrowed arm ('t' rule picked again, 't0' own rule kept) = which windows and frames the path is spent in + direction: every move of either arm kept as long as it is and turned to where the other arm pointed before its gate, both ways, averaged. exact, no fitting. rows: the sample, then each draw"""
    s, x, m = w['s'], w[arm], lambda q: q.mean(1); uh, es, et = (unit(w[k]) for k in ('u', 's_pre', arm + '_pre')); a, b = norm(s), norm(x)
    f = np.stack([m(dot(uh, s)), m(dot(uh, x)), m(a), m(b), m(a * dot(uh, et)), m(b * dot(uh, es))]); c = np.ones((1, len(s))) if draws is None else np.r_[np.ones((1, len(s))), draws]
    gs, gx, ms, mx, sx, xs = f @ c.T; mx = np.maximum(mx, 1e-300); way = .5 * ((gs - sx) / ms + (xs - gx) / mx); total = gs / ms - gx / mx; return np.stack([total, total - way, way])


def extra(w, draws):
    """rows: the sample, then each draw. mirror: every executed move reflected across the axis of the prior it was scored with, which leaves its length, score, rank and gate alone; mm lost by reflecting, for the own arm and in excess of each borrowed arm. shared: both menus pick the candidate closest to one ungated prior, no gate, compared over the shorter of the two lengths, frame by frame; in full, and off the axis alone. off, off0: the direction part of split, off the axis alone, against 't' and 't0'"""
    m = lambda q: q.mean(1); uh, ep = unit(w['u']), unit(w['prior']); R = lambda d: 2 * dot(ep, d)[..., None] * ep - d; perp = lambda x: x - dot(x, ep)[..., None] * ep; c = np.r_[np.ones((1, len(uh))), draws]; c /= c.sum(1, keepdims=True); mir = {k: err(w['u'] - R(w[k])) - err(w['u'] - w[k]) for k in ('s', 't', 't0')}
    q = np.minimum(norm(w['gs']), norm(w['gt'])); d = unit(w['gs']) - unit(w['gt']); den = c @ m(q); o = [c @ mir['s'], c @ (mir['s'] - mir['t']), c @ (mir['s'] - mir['t0']), c @ m(q * dot(uh, d)) / den, c @ m(q * dot(perp(uh), d)) / den]
    for arm in ('t', 't0'): a, b = norm(w['s']), norm(w[arm]); e = m(a * dot(perp(uh), unit(w['s_pre']) - unit(w[arm + '_pre']))), m(b * dot(perp(uh), unit(w['s_pre']) - unit(w[arm + '_pre']))); o.append(.5 * (c @ e[0] / (c @ m(a)) + c @ e[1] / np.maximum(c @ m(b), 1e-300)))
    return np.stack(o)


NAMES = ['mirror own', 'mirror own over borrowed', 'mirror own over borrowed, own rule', 'shared prior, no gate', 'shared prior, no gate, off the axis', 'direction off the axis', 'direction off the axis, own rule']
WORLDS = {'nothing of its own': (200, dict()), 'nothing of its own, longer moves': (600, dict(size=.1)), 'own .1': (1200, dict(own=.1)), 'own .2': (800, dict(own=.2)), 'own .3': (1000, dict(own=.3)), 'a product of two prior features, .2': (5000, dict(own=.2, product=True)), 'shows where, not which way': (2000, dict(size=.1, where=.8)), 'own .2, menus the same where still': (800, dict(own=.2, same_where_still=True))}


def batch(job):
    name, i, T = job; s0, k = WORLDS[name]; w = world(s0 + i, **k); n = len(w['u']); dr = np.random.default_rng([i, 7]).multinomial(n, np.full(n, 1 / n), size=T).astype(float); D = np.stack([split(w, a, dr) for a in ('t', 't0')]); D = np.stack([np.r_[D[k], x] for k, x in enumerate((extra(w, dr), np.zeros((7, T + 1))))]); return D[:, :, 0], np.quantile(D[:, :, 1:], .025, 2), np.quantile(D[:, :, 1:], .975, 2)


if __name__ == '__main__':
    from multiprocessing import Pool
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 10; print('%d batches a world, 400 draws a batch: mean, then how many batches have the whole band above zero / below zero' % N)
    with Pool(2) as pool:
        for name in WORLDS:
            v, lo, hi = (np.array(x) for x in zip(*pool.map(batch, [(name, i, 400) for i in range(N)]))); both = ((lo[:, 0, 2] > 0) & (lo[:, 1, 2] > 0)).sum()
            for a, arm in enumerate(('borrowed menu, rule picked again', 'borrowed menu, own rule kept')): print('%s; against the %s: ' % (name, arm) + ', '.join('%s %+.3f %d/%d' % (p, v[:, a, k].mean(), (lo[:, a, k] > 0).sum(), (hi[:, a, k] < 0).sum()) for k, p in enumerate(PARTS)) + ('' if a == 0 else '; direction above zero against both %d' % both), flush=True)
            print('   ' + ', '.join('%s %+.3f %d/%d' % (p, v[:, 0, 3 + k].mean(), (lo[:, 0, 3 + k] > 0).sum(), (hi[:, 0, 3 + k] < 0).sum()) for k, p in enumerate(NAMES)) + '; off the axis against both %d' % ((lo[:, 0, 8] > 0) & (lo[:, 0, 9] > 0)).sum(), flush=True)
