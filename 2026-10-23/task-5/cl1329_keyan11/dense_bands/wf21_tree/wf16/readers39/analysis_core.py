"""Dataset-independent CL253 section 3 F0 analysis."""

from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from types import SimpleNamespace

import numpy as np

from . import cl240_core as C
from . import cl243_core as P
from . import cl244_core as Q
from . import cl245_core as Z
from . import cl248_core as W
from . import cl253_core as B


ARMS = ("C", "CG", "S")
FOLDS = tuple(range(Z.N_FOLDS))
PARAMETERS = [(alpha, lam) for alpha in B.ALPHAS_B for lam in B.LAM_GATED_B]


@dataclass
class CorrectionTable:
    cuts: np.ndarray
    values: np.ndarray
    minimum_speed: float = 0.5

    def __call__(self, speed):
        if (
            self.cuts.shape != (9,) or self.values.shape != (10, 30, 2)
            or not np.isfinite(self.cuts).all() or not np.isfinite(self.values).all()
            or np.any(np.diff(self.cuts) < 0)
        ):
            raise ValueError("Invalid external correction table")
        layer = P.stratum_p10(speed, self.cuts)
        return np.where((speed >= self.minimum_speed)[:, None, None], self.values[layer], 0.0)


@dataclass
class Result:
    baseline: np.ndarray
    totals: dict
    increments: dict
    acted: dict
    selected: list
    replacement: np.ndarray
    external: "np.ndarray | None"


def correction_tables(dev, error, keys, eligible, strict):
    tables = {}
    for k in keys:
        mask = eligible[k]
        p10 = P.build_prior(error, dev.v0, dev.day, dev.rec, mask, "P10")
        p3 = P.build_prior(error, dev.v0, dev.day, dev.rec, mask, "P3")
        st10, st3 = p10["strata"], p3["strata"]
        med10 = {s: Q.stratum_median(error, np.flatnonzero(mask & (st10 == s))) for s in p10["prior"]}
        med3 = {s: Q.stratum_median(error, np.flatnonzero(mask & (st3 == s))) for s in p3["prior"]}
        values = np.empty_like(error)
        for i in range(dev.n):
            values[i], _ = Z.lookup(med10, st10, i, fallback=lambda j: med3.get(int(st3[j])))
        if strict and not np.isfinite(values).all():
            bad = np.flatnonzero(~np.isfinite(values).all(axis=(1, 2)))
            raise ValueError(f"C-eval NaN for exclusion {sorted(k)}, affected windows {len(bad)}")
        tables[k] = values
    return tables


def predictions(dev, rep_features, resid, eligible):
    pos = np.flatnonzero(dev.repl)
    x = np.empty((dev.n, rep_features.shape[1]))
    x[pos] = rep_features
    fits = {}
    # Held-out predictions are grouped by fold to match the CL253 Ridge matrix calls.
    for k in resid:
        mask = eligible[k]
        for alpha in B.ALPHAS_B:
            fits[k, alpha] = Q.Ridge(x[mask], resid[k][mask].reshape(-1, 60), alpha)

    result = {}
    for a in FOLDS:
        for alpha in B.ALPHAS_B:
            ph = np.empty((dev.n, 30, 2))
            for b in FOLDS:
                idx = pos[dev.fold[pos] == b]
                if len(idx):
                    ph[idx] = fits[Z.model_key(a, b), alpha].predict(x[idx]).reshape(-1, 30, 2)
            result[a, alpha] = ph
    return result


def replacement_scores(dev, pos, predicted, residuals, read_trajectories, y0, workers, progress):
    combos = [(a, alpha, lam) for a in FOLDS for alpha, lam in PARAMETERS]

    def one_window(i):
        actions = read_trajectories(i)
        if actions.s0.tobytes() != y0[i].tobytes():
            raise ValueError(f"S0 changed between ledger passes at window ordinal {i}")
        trajectories = np.concatenate((actions.s0[None], actions.replacements))
        g = int(dev.fold[i])
        target = np.stack([actions.s0 - residuals[Z.model_key(a, g)][i] for a in FOLDS])
        realized = C.gains(trajectories, 0, target)[:, 1:]
        priors = np.stack([lam * predicted[a, alpha][i] for a, alpha, lam in combos])
        count = len(combos)
        score, gain = np.empty(count), np.empty(count)
        chosen = np.empty(count, dtype=np.int64)
        for first in range(0, count, 64):
            block = P.dhat(trajectories, 0, priors[first:first + 64])[:, 1:]
            for offset, row in enumerate(block):
                j, value = P.best_first(row)
                k = first + offset
                score[k], gain[k], chosen[k] = value, realized[combos[k][0], j], actions.identities[j, 0]
        if not (np.isfinite(score).all() and np.isfinite(gain).all()):
            raise ValueError(f"Non-finite S(F0) candidate at window ordinal {i}")
        return score, gain, chosen

    scores = np.zeros((len(combos), dev.n))
    gains = np.zeros_like(scores)
    choices = np.full(scores.shape, -1, dtype=np.int64)
    with ThreadPoolExecutor(max_workers=workers) as pool:
        for count, (i, (s, u, j)) in enumerate(zip(pos, pool.map(one_window, pos)), 1):
            scores[:, i], gains[:, i], choices[:, i] = s, u, j
            if count % 500 == 0:
                progress(f"S(F0) replacement scoring {count}/{len(pos)}")
    return {key: (scores[j], gains[j], choices[j]) for j, key in enumerate(combos)}


def run(dev, rep_features, read_trajectories, read_truth, pc, aggregate, *,
        strict_tables=False, external=None, workers=4, progress=print):
    """Score only the bound F0 arms with injectable truth, actions and aggregation."""
    if rep_features.shape != (int(dev.repl.sum()), 36):
        raise ValueError("The rep matrix must contain 36 columns for replaceable windows")
    y0 = np.stack([read_trajectories(i).s0 for i in range(dev.n)])
    error = np.stack([y0[i] - read_truth(w) for i, w in enumerate(dev.window_id)])
    if error.shape != (dev.n, 30, 2) or not np.isfinite(error).all():
        raise ValueError("Invalid scoring truth or S0 error")
    return score_errors(dev, rep_features, read_trajectories, y0, error, pc, aggregate,
                        strict_tables=strict_tables, external=external, workers=workers, progress=progress)


def score_errors(dev, rep_features, read_trajectories, y0, error, pc, aggregate, *,
                 strict_tables, external, workers, progress):
    keys = Z.all_keys(3)
    allowed = {k: ~np.isin(dev.fold, sorted(k)) for k in keys}
    eligible = {k: dev.repl & allowed[k] for k in keys}
    tables = correction_tables(dev, error, keys, eligible, strict_tables)
    residual = {
        k: np.stack([error[i] - tables[Z.resid_key(k, f)][i] for i, f in enumerate(dev.fold)])
        for k in keys if len(k) <= 2
    }
    singleton = [frozenset({int(f)}) for f in dev.fold]
    rout = np.stack([residual[k][i] for i, k in enumerate(singleton)])
    fields = np.stack([tables[k][i] for i, k in enumerate(singleton)])
    baseline = Q.corr_gain(error, fields)
    external_gain = Q.corr_gain(error, external(dev.v0)) if external is not None else None
    del tables

    pos = np.flatnonzero(dev.repl)
    predicted = predictions(dev, rep_features, residual, eligible)
    grid_api = SimpleNamespace(grid_thresholds=pc.grid_thresholds, agg3=aggregate)
    swaps = replacement_scores(dev, pos, predicted, residual, read_trajectories, y0, workers, progress)
    increments = {arm: np.zeros(dev.n) for arm in ARMS}
    acted = {"C": dev.repl.copy(), "CG": np.zeros(dev.n, dtype=bool), "S": np.zeros(dev.n, dtype=bool)}
    replacement = np.full(dev.n, -1, dtype=np.int64)
    selected = []

    for a in FOLDS:
        keep = allowed[frozenset({a})]
        tr, te = pos[dev.fold[pos] != a], pos[dev.fold[pos] == a]
        rtr = np.stack([residual[Z.model_key(a, dev.fold[i])][i] for i in tr])
        cands_c, cands_cg, cands_s = [], [], []
        for alpha in B.ALPHAS_B:
            ph = predicted[a, alpha][tr]
            for lam in B.LAM_C_B:
                values = np.zeros(dev.n)
                values[tr] = B.c_outer(rtr, ph, lam)
                cands_c.append({"lam": lam, "alpha": alpha, "U": aggregate(dev, values, keep)["mean"]})
            for lam in B.LAM_GATED_B:
                p = lam * ph
                sc, u, _ = swaps[a, alpha, lam]
                for rows, score, gain in (
                    (cands_cg, W.gate_score(p), Q.corr_gain(rtr, p)),
                    (cands_s, sc[tr], u[tr]),
                ):
                    rows.extend(
                        dict(c, lam=lam, alpha=alpha)
                        for c in Z.grid_candidates(grid_api, dev, score, gain, tr, keep)
                    )

        c = Q.select_lam_alpha(cands_c)
        cg = B.select_joint3(cands_cg, pc.SEL_TOL_MM)
        s = B.select_joint3(cands_s, pc.SEL_TOL_MM)
        increments["C"][te] = B.c_outer(rout[te], predicted[a, c["alpha"]][te], c["lam"])
        gi, ga, _ = B.cg_outer(rout[te], predicted[a, cg["alpha"]][te], cg["lam"], cg["tau"])
        increments["CG"][te], acted["CG"][te] = gi, ga
        sc, u, choice = swaps[a, s["alpha"], s["lam"]]
        increments["S"][te], acted["S"][te] = W.gated(u[te], sc[te], s["tau"])
        on = te[acted["S"][te]]
        replacement[on] = choice[on]
        params = {"outer_fold": a}
        for name, row in zip(ARMS, (c, cg, s)):
            params[name] = {k: row[k] for k in ("alpha", "lam", "grid", "tau") if k in row}
        selected.append(params)

    totals = {
        "C": baseline + increments["C"], "CG": baseline + increments["CG"],
        "S": Z.total_with_action(baseline, acted["S"], increments["S"]),
    }
    return Result(baseline, totals, increments, acted, selected, replacement, external_gain)
