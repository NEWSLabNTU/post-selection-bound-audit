"""Nested P12 fit and physical moves. No input files, estimators of truth or old entry."""
from types import SimpleNamespace as NS

import numpy as np

from . import kernels as k
from .prepare_h import TAGS

_GRID = NS(grid_thresholds=k.Grid.grid_thresholds, agg3=k.average)
_TOL = k.Grid.SEL_TOL_MM
_PAIRS = tuple((alpha, lam) for alpha in k.ALPHAS_B for lam in k.LAM8)
_ARMS = ("C", "CG", "S", "Sdonor", "N6")


def _models(p, seed):
    fit, n6 = {}, {}
    for K, R in seed.residuals_m.items():
        use = p.train[K]
        r = R[use]
        x = seed.X[use]
        fit[K] = tuple(k.Ridge(x, r.reshape(-1, 60), alpha) for alpha in k.ALPHAS_B)
        n6[K] = k.n6_fit(r, p.strata[K][use])
    return fit, n6


def _held_out(p, seed, a, fit, n6):
    d = p.dev
    pred = np.zeros((len(k.ALPHAS_B), d.n, 30, 2))
    residual = np.empty_like(seed.E_m)
    V = np.zeros_like(seed.E_m)
    mk, has = np.zeros(d.n), np.zeros(d.n, dtype=bool)
    for b in range(k.N_FOLDS):
        K = k.model_key(a, b)
        group = d.fold == b
        residual[group] = seed.residuals_m[K][group]
        idx = np.flatnonzero(group & d.repl)
        if idx.size:
            for ai, model in enumerate(fit[K]):
                pred[ai, idx] = model.predict(seed.X[idx]).reshape(-1, 30, 2)
            V[idx], mk[idx], has[idx] = k.n6_lookup(n6[K], p.strata[K][idx])
    k.finite(pred, pred.shape)
    return pred, residual, (V, mk, has)


def _rank(row, pri, raw=None):
    if raw is None:
        Y = np.concatenate((row.native[None], row.native[None] + row.delta), axis=0)/1000.
        sw = np.arange(len(Y)) > 0
    else:
        # Use the first-read metre buffers for scores, including near gate ties.
        Y = raw['Y']
        sw = np.zeros(len(Y), dtype=bool)
        sw[list(row.positions)] = True
    sc, winner = k.score_menu(Y, 0, sw, pri)
    k.finite(sc, (len(pri),))
    return Y, sw, sc, winner


def _menus(d, rows, pred, residual, donor, acts=None):
    shape = (len(_PAIRS), d.n)
    def store():
        return NS(score=np.full(shape, np.nan), j=np.full(shape, -1, np.int64),
                  gain=np.full(shape, np.nan))
    own, other = store(), store()
    at = np.zeros(len(_PAIRS), dtype=np.int64)
    for i in np.flatnonzero(d.repl):
        pri = k.prior_stack(pred[:, i], k.LAM8)
        ranked = [(own, _rank(rows[i], pri, None if acts is None else acts[i]))]
        if donor[i] >= 0:
            ranked.append((other, _rank(rows[donor[i]], pri, None if acts is None else acts[donor[i]])))
        # Both choices are fixed before seeing the recipient's simulated residual.
        for buf, (Y, sw, sc, j) in ranked:
            buf.score[:, i], buf.j[:, i] = sc, j
            buf.gain[:, i] = k.realize_menu(Y, 0, sw, residual[i:i+1], at, j)
    return own, other


def _axis_corr(base, axis, step):
    V, mk, has = axis
    c, s, ok = k.n6_corr(k.n6_inner(base, V), V, mk, has, step)
    return c, k.gate_nan(s, ok)


def _select(d, pred, residual, axis, own, other, tr, keep):
    grids = {name: [] for name in _ARMS}
    def extend(name, score, gain, **params):
        for line in k.grid_candidates(_GRID, d, score, gain, tr, keep):
            grids[name].append(dict(line, **params))
    r = residual[tr]
    train_axis = tuple(v[tr] for v in axis)
    for ai, alpha in enumerate(k.ALPHAS_B):
        ph = pred[ai, tr]
        for lam in k.LAM_C_B:
            inc = np.zeros(d.n)
            inc[tr] = k.c_outer(r, ph, lam)
            grids["C"].append(dict(alpha=alpha, lam=lam, U=k.average(d, inc, keep)["mean"]))
        for lam in k.LAM_GATED_B:
            c = lam*ph
            extend("CG", k.gate_score(c), k.corr_gain(r, c), alpha=alpha, lam=lam)
        for step in k.KAPPAS:
            c, sc = _axis_corr(ph, train_axis, step)
            extend("N6", sc, k.corr_gain(r, c), alpha=alpha, p=step)
    for name, buf in (("S", own), ("Sdonor", other)):
        for j, (alpha, lam) in enumerate(_PAIRS):
            extend(name, buf.score[j, tr], buf.gain[j, tr], alpha=alpha, lam=lam)
    choices = dict(C=k.select_lam_alpha(grids["C"]), CG=k.select_joint3(grids["CG"], _TOL),
                   S=k.select_joint3(grids["S"], _TOL), Sdonor=k.select_s(grids["Sdonor"], _TOL),
                   N6=k.select_step(grids["N6"], _TOL))
    return choices, grids


def _base(pred, pick):
    return pred[k.ALPHAS_B.index(pick["alpha"])]


def _direct(d, name, pick, pred, residual, axis):
    base = _base(pred, pick)
    if name == "N6":
        c, score = _axis_corr(base, axis, pick["p"])
    else:
        c = pick["lam"]*base
        score = None if name == "C" else np.where(d.repl, k.gate_score(c), np.nan)
    act = d.repl.copy() if score is None else np.isfinite(score) & (score > pick["tau"])
    return NS(prior_mm=-1000.*base, raw_mm=-1000.*c, score=score, act=act,
              move_mm=np.where(act[:, None, None], -1000.*c, 0.),
              gain_mm=np.where(act, k.corr_gain(residual, c), 0.))


def _physical(rows, source, pred, buf, pick):
    pos = _PAIRS.index((pick["alpha"], pick["lam"]))
    j, score = buf.j[pos].copy(), buf.score[pos].copy()
    act = np.isfinite(score) & (score > pick["tau"])
    if not np.array_equal(j >= 0, source >= 0):
        raise ValueError("menu-coverage")
    raw = np.zeros((len(j), 30, 2))
    physical = np.full(len(j), -1, dtype=np.int64)
    ids = [None]*len(j)
    for i in np.flatnonzero(j >= 0):
        r = rows[source[i]]
        raw[i] = r.delta[j[i]]
        physical[i] = r.positions[j[i]]
        ids[i] = r.actions[j[i]]
    return NS(source=source.copy(), j=j, position=physical, actions=tuple(ids),
              executed_position=np.where(act, physical, -1),
              prior_mm=-1000.*(pick["lam"]*_base(pred, pick)),
              raw_mm=raw, score=score, act=act, move_mm=np.where(act[:, None, None], raw, 0.),
              gain_mm=np.where(act, buf.gain[pos], 0.))


def iter_folds(prepared, *, acts=None):
    """Yield seed-major, outer-fold-minor. All vectors keep the original row order.

    train_idx are inner holdouts used for tuning, keep includes zero-extended rows.
    Only test rows are outer predictions for the current fold. u_mm uses the
    correction excluding outer and row folds. It is not the all-fold u on train.
    Gains are signed simulated increments over that correction, in mm.
    """
    p, d = prepared, prepared.dev
    donor = k.first_donor(p.tier, d.day, d.v0, d.window_id, d.repl)
    own_id = np.where(d.repl, np.arange(d.n), -1)
    for tag in TAGS:
        seed = p.seeds[tag]
        fit, n6 = _models(p, seed)
        for a, keep in enumerate(p.keep):
            tr = np.flatnonzero(keep & d.repl)
            pred, r, axis = _held_out(p, seed, a, fit, n6)
            own, other = _menus(d, seed.rows, pred, r, donor, None if acts is None else acts[tag])
            choices, grids = _select(d, pred, r, axis, own, other, tr, keep)
            arms = {name: _direct(d, name, choices[name], pred, r, axis)
                    for name in ("C", "CG", "N6")}
            arms["S"] = _physical(seed.rows, own_id, pred, own, choices["S"])
            arms["Sdonor"] = _physical(seed.rows, donor, pred, other, choices["Sdonor"])
            # Hold the policy fixed when the common side changes the menu.
            T = _physical(seed.rows, donor, pred, other, choices["S"])
            R = _physical(seed.rows, own_id, pred, own, choices["Sdonor"])
            # Carry the original pre-gate grid winners, not two new menu picks.
            cg = choices["CG"]
            axis_row = _PAIRS.index((cg["alpha"], cg["lam"]))
            pg_pair = own.j[axis_row].copy(), other.j[axis_row].copy()
            del own, other
            yield NS(tag=tag, outer=a, keep=keep, train_idx=tr, test=~keep,
                     test_idx=np.flatnonzero(d.repl & ~keep), u_mm=-1000.*r,
                     choices=choices, grids=grids, arms=arms, T=T, R=R,
                     pg_pair=pg_pair, prediction_m=pred, residual_m=r)
