"""Three numbers per window that exist only while the registered fit scores: private record F_decision of staged_r10.
  projection    <predicted residual, axis of the speed layer> of N6, SIGNED, before the gate: the sum over the 30 frames of the scalar
                product, in metres (the axis has a mean frame length of 1 and no unit). N6 acts where its absolute value is above tau of
                the fold; tau is in the same unit. Not millimetres and not divided by 30.
  residual_N6   mean over the 30 frames of the length of the predicted residual, mm, of the ridge fit whose alpha N6 chose in that fold
  residual_S    the same of the fit whose alpha S chose; the factor lam of S is not in it, it stands in the header
They exist for every window with an input to replace, also where N6 or S abstained. For the others there is no prediction: 0, replaceable
is 0. defined is 0 as well where the layer has no training window or the product is exactly 0 (N6 is then forced not to act).
How they are taken: score_ext of cl298_core has a port (_debug) that receives references to what it made and changes no computation.
native.fit_seed does not use it, and no file of fit29 is changed: watched() puts a function in front of score_ext for the time of one fit
and takes it away again. The values are taken when score_ext returns and the references are dropped there. Whatever goes wrong here is
kept as a word in the box; the fit gives back what it gives without it. No random number is drawn.
second() works the three columns out once more from the arguments of score_ext and the chosen alpha: own layers, medians, axis, and the
ridge by singular values instead of the normal equations. It stands in the record beside the taken values, as main and second do in
F_product; a gain cannot give it."""
from contextlib import contextmanager

import numpy as np

import fields31
from fit29 import cl248_core, cl298_core

COLUMNS = ('projection', 'residual_N6', 'residual_S')
FOLDS = range(5)
TEXT = ('projection = sum over 30 frames of predicted residual times axis of the speed layer, signed, before the gate, in m; tau in the same unit, N6 acts where '
        'the absolute value is above tau; residual_N6, residual_S = mean frame length of the predicted residual of the fit each arm chose, in mm, without lam; '
        'second = the same three worked out once more; replaceable 0 = no prediction; defined 0 = no axis or product 0')


def need(ok, why):
    if not ok:
        raise ValueError(why)


def second(dev, X, E, alphas):
    """alphas: per outer fold (alpha of N6, alpha of S). Nothing of cl240 to cl298 is called."""
    v, fold, repl = np.asarray(dev.v0, float), np.asarray(dev.fold), np.asarray(dev.repl, bool)
    out, tier = np.zeros((len(v), 3)), np.searchsorted([.5, 5.], v, side='right')

    def layers(away):
        keep = repl & ~np.isin(fold, away)
        band = np.searchsorted(np.quantile(v[keep], [k / 10 for k in range(1, 10)]), v, side='right')
        first, other = ({b: np.median(E[keep & (z == b)], axis=0) for b in np.unique(z[keep])} for z in (band, tier))
        return band, lambda i: first[band[i]] if band[i] in first else other[tier[i]]
    for a in FOLDS:
        tr, te = np.flatnonzero(repl & (fold != a)), np.flatnonzero(repl & (fold == a))
        band = layers([a])[0]
        profile = {b: layers([a, b])[1] for b in np.unique(fold[tr])}
        flat = np.stack([E[i] - profile[fold[i]](i) for i in tr]).reshape(len(tr), 60)
        mu, sd, mean = X[tr].mean(0), X[tr].std(0), flat.mean(0)
        z = np.divide(X - mu, sd, out=np.zeros_like(X), where=sd > 0)
        U, s, W = np.linalg.svd(z[tr], full_matrices=False)
        hat = [(mean + (z[te] @ W.T) @ ((s / (s * s + al))[:, None] * (U.T @ (flat - mean)))).reshape(-1, 30, 2) for al in alphas[a]]
        for b in np.unique(band[te]):
            rows, at = flat[band[tr] == b], band[te] == b
            if len(rows):
                axis = np.linalg.svd(rows, full_matrices=False)[2][0].reshape(30, 2)
                axis = axis * (-1 if axis[:, 0].sum() < 0 else 1) / np.hypot(axis[:, 0], axis[:, 1]).mean()
                out[te[at], 0] = (hat[0][at] * axis).sum((1, 2))
        for k in (0, 1):
            out[te, k + 1] = 1000 * np.hypot(hat[k][..., 0], hat[k][..., 1]).mean(1)
    return out


def take(seen, fit, dev, X, E):
    """seen: what the port received; fit: what score_ext returned. The values are read, none of them is worked out from a gain."""
    x, defined, folds = np.zeros((dev.n, 3)), np.zeros(dev.n, bool), []
    for a in FOLDS:
        n6, six, s = seen['n6'][a], fit.per_fold['N6|F0'][a], fit.per_fold['S|F0'][a]
        ch, te, at = n6['ch'], n6['te'], n6['pte']
        need(six['outer_fold'] == s['outer_fold'] == a and six['chosen'] == ch, 'folds')
        s = s['chosen']
        f = seen['fields']('N6', a, ch['alpha'])                             # in its cache since the scoring: nothing is computed
        there = f['has'][at] & (f['ip'][at] != 0)
        need(np.array_equal(np.where(there, np.abs(f['ip'][at]), np.nan), n6['sc'], equal_nan=True), 'not what the gate was asked with')
        x[te, 0], defined[te] = np.where(there, f['ip'][at], 0.), there
        for k, al in ((1, ch['alpha']), (2, s['alpha'])):
            x[te, k] = cl248_core.gate_score(seen['BASEB'][al][a][te])
        folds.append(dict(outer_fold=a, N6={k: ch[k] for k in ('alpha', 'p', 'tau')}, S={k: s[k] for k in ('alpha', 'lam')}))
    return dict(values=x, second=second(dev, np.asarray(X, float), E, [(f['N6']['alpha'], f['S']['alpha']) for f in folds]),
                defined=defined, replaceable=np.array(dev.repl, bool), fold=np.array(dev.fold), folds=folds)


@contextmanager
def watched(box):
    """For one fit. box['taken'] afterwards, or box['fault'], or neither if the gate refused before any scoring."""
    plain = cl298_core.score_ext

    def score_ext(dev, X, Y0, E, *rest, **more):
        seen = {}
        fit = plain(dev, X, Y0, E, *rest, **dict(more, _debug=seen))
        try:
            box['taken'] = take(seen, fit, dev, X, E)
        except Exception as e:                                               # a word only: a traceback would keep the references
            box['fault'] = type(e).__name__
        return fit
    cl298_core.score_ext = score_ext
    try:
        yield box
    finally:
        cl298_core.score_ext = plain


def record(box, flags, eps):
    """(header entries, arrays) of a seed whose gate passed. flags: fit.acted['N6|F0']; eps: the tolerance between the two computations."""
    if 'taken' not in box:
        raise type('NotTaken_' + box.get('fault', 'nothing'), (ValueError,), {})
    d = box['taken']
    tau = np.array([f['N6']['tau'] for f in d['folds']])[d['fold']]
    need(np.array_equal(flags, d['defined'] & (np.abs(d['values'][:, 0]) > tau)), 'the gate')
    need(np.isfinite(d['values']).all() and np.abs(d['values'] - d['second']).max() <= eps, 'the second computation')
    return (dict(folds=fields31.plain(d['folds']), columns=TEXT),
            dict({k: d['values'][:, j] for j, k in enumerate(COLUMNS)}, second=d['second'], replaceable=d['replaceable'], defined=d['defined']))
