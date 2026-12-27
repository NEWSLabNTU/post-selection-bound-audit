"""Held-out multi-object analysis: in-memory computations (design 20dcab0f..., dispatch CL1183).  Opens no file.

Selection, additive outputs, job lists: cl1005_core 4bd5962d... and the WOMD v4 port (wmo_core.py).  Losses, day means
and the two bands: the registered held-out code (join_labels.ade_mm, postlabel_analysis.daily / two_way / positions,
day_bands.allocate / call).  Window order everywhere: UTF-8 key order; the S0 action is ledger row 0.
"""
import math

import numpy as np

import cl240_core as C
import cl259_core as K9
import cl1005_core as M
from ho_common import CheckStop, SYSTEMS

KS = M.KS
KALL = (1,) + KS
FLIPS = (None, 'baseline', 'error', 'displacement', 'scorer')   # Q-2 must-fail switches
R_DONOR = 20
DONOR_STREAM = (20261208, 7)              # registered supplementary (a): [.., system ordinal 0..2, window number]
RAND_STREAM = (20261214, 1183, 2)         # random deletions of this analysis: [.., system ordinal 0..2, window number]
PICK_STREAM = (20261214, 1183, 1)         # the 500 windows of check Q-1: [.., system ordinal 0..2]
N_PICK = 500


def rng(*parts):
    return np.random.Generator(np.random.PCG64(np.random.SeedSequence([int(x) for x in parts])))


def pick_windows(si, n):
    return np.sort(rng(*PICK_STREAM, si).choice(n, size=min(N_PICK, n), replace=False))


def random_deletions(si, e, n_occ):
    g = rng(*RAND_STREAM, si, e)
    return {k: np.sort(g.choice(int(n_occ), size=min(k, int(n_occ)), replace=False) + 1).astype(np.int64) for k in KS}


# ------------------------------------------------------------------------------------------------ one window
def menu(arrays, L, native=None):
    """(Y (n_act, 30, 2) float64, swap mask, swap rows, deletion rows) of one window, action order checked."""
    Y, mode = C.top1_xy(arrays['traj'], arrays['probs'])
    kind = np.asarray(arrays['a_type']).astype(np.int64)
    o, i = np.asarray(arrays['o_slot']).astype(np.int64), np.asarray(arrays['i_index']).astype(np.int64)
    sw, de = kind == C.A_REP, kind == C.A_DEL
    nd = int(de.sum())
    if kind[0] != C.A_S0 or int((kind == C.A_S0).sum()) != 1 or not np.array_equal(kind, np.r_[0, np.ones(nd, int), 2 * np.ones(int(sw.sum()), int)]) or \
            not np.array_equal(o[de], np.arange(1, nd + 1)) or (L and nd != C.K) or \
            not np.array_equal(o[sw], np.repeat(np.arange(1, C.K + 1), L)) or not np.array_equal(i[sw], np.tile(np.arange(L), C.K)):
        raise CheckStop('ledger action order')
    if not np.array_equal(mode, np.asarray(arrays['top1']).astype(int)):
        raise CheckStop('stored Top-1 differs')
    if native is not None and not np.array_equal(Y[0], native):
        raise CheckStop('S0 row')
    return Y, sw, np.flatnonzero(sw), np.flatnonzero(de)


def all_keys(arrays):
    """One-action combinations of all ledger actions, in ledger order."""
    kind = np.asarray(arrays['a_type']).astype(int)
    o, i = np.asarray(arrays['o_slot']).astype(int), np.asarray(arrays['i_index']).astype(int)
    return [M.combo_key() if t == 0 else (M.combo_key((a,), ()) if t == 1 else M.combo_key((), ((a, b),))) for t, a, b in zip(kind, o, i)]


def miswired(how, keys, n_occ, L):
    f = lambda o: o % n_occ + 1  # noqa: E731
    if how == 'slot':
        return [(tuple(f(o) for o in d), tuple((f(o), i) for o, i in s)) for d, s in keys]
    return [(d, tuple((o, (i + 1) % L) for o, i in s)) for d, s in keys]


def compare(traj, probs, arrays):
    a, b = np.asarray(arrays['traj']), np.asarray(arrays['probs'])
    if traj.shape != a.shape or probs.shape != b.shape or traj.dtype != a.dtype or probs.dtype != b.dtype:
        raise CheckStop('shape or type of the stored outputs')
    return {'bitwise': traj.tobytes() == np.ascontiguousarray(a).tobytes() and probs.tobytes() == np.ascontiguousarray(b).tobytes(),
            'max_abs_traj': float(np.max(np.abs(traj.astype(np.float64) - a))), 'max_abs_prob': float(np.max(np.abs(probs.astype(np.float64) - b))),
            'top1_changes': int((np.argmax(probs, axis=1) != np.argmax(b, axis=1)).sum())}


def swap_key(qs, L):
    return M.combo_key((), [M.swap_oi(q, L) for q in qs])


# ------------------------------------------------------------------------------------------------ decision-time arm (no label)
class Decision:
    """S_k, k = 1, 2, 3, 5, of one system: prior lam * r-hat of S(F0), same tau.  r-hat stays in this object."""

    def __init__(self, native, baseline, s_rhat, lam, tau, r_idx, flip=None):
        if flip not in FLIPS:
            raise CheckStop('unknown sign test')
        self.native, self.tau, self.flip, self.n = native, float(tau), flip, len(native)
        corr = native - baseline
        self.baseline = native + corr if flip == 'baseline' else baseline
        sign = -1.0 if flip == 'error' else 1.0
        self.prior = {int(e): sign * (s_rhat[j] * lam) for j, e in enumerate(r_idx)}     # actions.py: s_rhat * s.lam
        self.sel, self.rows, self.keys = {}, {}, {}

    def select(self, e, Y, sw, swr, L):
        if self.flip == 'displacement':
            Y = 2.0 * Y[0] - Y
        picks, gains = M.greedy(Y, 0, sw, int(L), self.prior[e][None])
        if self.flip == 'scorer':
            gains = -gains
        self.sel[e] = (picks[0], gains[0])
        for k in KALL:
            g = M.gain_at(gains[0], k)
            if np.isfinite(g) and g > self.tau:
                qs = M.prefix(picks[0], k)
                self.rows[(k, e)], self.keys[(k, e)] = [int(swr[q]) for q in qs], swap_key(qs, int(L))
        return Y

    def need(self, e):
        """Distinct combinations of two or more swaps (one swap is the stored ledger row)."""
        return sorted({self.keys[(k, e)] for k in KS if (k, e) in self.rows and len(self.rows[(k, e)]) >= 2})


def shifted(baseline_e, native_e, Yout):
    """actions.py: s_output = baseline.copy(); s_output += Top-1(action) - native."""
    out = baseline_e.copy()
    out += Yout - native_e
    return out


# ------------------------------------------------------------------------------------------------ truth arms (label process only)
class Truth:
    """Donors and errors of one system; built after the label read, never written."""

    def __init__(self, si, pop, native, y, J0):
        self.si, self.pop, self.native, self.y, self.J0 = si, pop, native, y, J0
        self.E = native - y
        pools = C.donor_pools([C.speed_tier(v) for v in pop.v0], list(pop.vday), J0, list(pop.keys))
        self.dons = [p[rng(*DONOR_STREAM, si, e).integers(0, len(p), size=R_DONOR)] if len(p) else np.zeros(0, np.int64) for e, p in enumerate(pools)]
        self.pool = np.array([len(p) > 0 for p in pools])

    def fields(self, e):
        return C.scaled_donor_fields(self.E[self.dons[e]], self.J0[e]) if len(self.dons[e]) else None


def hindsight(tr, e, Y, sw, swr, der, L, kind):
    """(H_1, H'_1, jobs) of one replaceable window; jobs = [(arm, draw, key, ledger rows)]."""
    ep = tr.fields(e)
    h1 = float(C.pos_max(C.gains(Y, 0, tr.y[e])[sw]))
    hp1 = float(np.mean(C.window_hw(C.gains(Y, 0, tr.native[e][None] - ep), kind, int(L))[0])) if ep is not None else math.nan
    picks, gains = M.greedy(Y, 0, sw, int(L), tr.E[e][None] if ep is None else np.concatenate([tr.E[e][None], ep]))
    Dt = M.delete_order(C.gains(Y, 0, tr.y[e])[der])
    Dd = [M.delete_order(d) for d in C.gains(Y, 0, tr.native[e][None] - ep)[:, der]] if ep is not None else []
    jobs = []

    def swaps(nm, d, p, g, k):
        if g[0] > 0:
            qs = M.prefix(p, k)
            jobs.append((nm, d, swap_key(qs, L), [int(swr[q]) for q in qs]))

    def dele(nm, d, order, k):
        os_ = sorted(int(o) for o in order[:k])
        jobs.append((nm, d, M.combo_key(os_, ()), [int(der[o - 1]) for o in os_]))
    for k in KS:
        swaps('H_%d' % k, 0, picks[0], gains[0], k)
        dele('DEL_true_%d' % k, 0, Dt, k)
        for d in range(len(Dd)):
            swaps('Hp_%d' % k, d, picks[1 + d], gains[1 + d], k)
            dele('DEL_donor_%d' % k, d, Dd[d], k)
    return h1, hp1, jobs


def need_keys(jobs):
    return sorted({key for _, _, key, rows in jobs if len(rows) >= 2})


class Scores:
    """Per-window gains of the descriptive arms, from real forwards (val) and from additive outputs (add), in mm."""

    def __init__(self, n):
        self.n, self.val, self.add, self.approx, self.nf = n, {}, {}, {}, np.zeros(n)

    def arm(self, nm):
        if nm not in self.val:
            self.val[nm], self.add[nm], self.approx[nm] = np.zeros(self.n), np.zeros(self.n), []
        return self.val[nm], self.add[nm], self.approx[nm]

    def score(self, tr, e, Y, jobs, out):
        ep = None
        for nm, d, key, rows in jobs:
            v, a, ap = self.arm(nm)
            Yadd = M.additive(Y, 0, rows)
            Yout = Y[rows[0]] if len(rows) == 1 else out[key]
            fam = nm.rsplit('_', 1)[0]
            yt, w = tr.y[e], 1.0
            if fam in ('Hp', 'DEL_donor'):
                w = 1.0 / R_DONOR
            if fam == 'Hp':
                ep = tr.fields(e) if ep is None else ep
                yt = Y[0] - ep[d]
            gr, ga = M.realized(Y[0], Yout, yt), M.realized(Y[0], Yadd, yt)
            v[e] += w * gr
            a[e] += w * ga
            if len(rows) >= 2:
                ap.append((1000.0 * float(np.linalg.norm(Yout - Yadd, axis=-1).mean()), ga, gr))
        self.nf[e] += len(need_keys(jobs))


def approx_summary(rows):
    if not rows:
        return {'n_combinations': 0}
    a = np.array(rows)
    return {'n_combinations': len(rows), 'traj_abs_diff_mm': C.quantiles(a[:, 0]), 'gain_additive_minus_real_mm': C.quantiles(a[:, 1] - a[:, 2]),
            'pearson_additive_vs_real_gain': C.pearson(a[:, 1], a[:, 2])}


# ------------------------------------------------------------------------------------------------ registered tables
def losses(pop, y, arms):
    """{arm: (n,) loss in mm} with the registered formula; arms {name: (n, 30, 2)}."""
    from join_labels import ade_mm
    return {nm: np.array([float(ade_mm(X[e], y[e])) for e in range(pop.n)]) for nm, X in arms.items()}


class Tables:
    """Day series by the registered daily(); a contrast 'a minus b' is loss(b) - loss(a): positive = a is better.
    daily() knows only its own names, so every pair is passed as its S-N6 entry: baseline -> 'N6', treatment -> 'S'."""

    def __init__(self, pop, m):
        self.pop, self.PA, self.DB, self.SI = pop, m.PA, m.DB, m.SI
        self.win = [{'key': k, 'city': pop.city[e], 'vehicle_day': pop.vday[e], 'vehicle': pop.vehicle[e], 'date': pop.date[e],
                     'recording': pop.recording[e], 'arms': {'N6': 'b', 'S': 't'}} for e, k in enumerate(pop.keys)]

    def series(self, base, treat):
        """{system: (n,)} twice -> {system or 'average': day rows}."""
        out = {s: self.PA.daily({'windows': self.win, 'unavailable': set()},
                                {k: {'b': float(base[s][e]), 't': float(treat[s][e])} for e, k in enumerate(self.pop.keys)}, 'S-N6') for s in SYSTEMS}
        out['average'] = self.DB.shared_mean([out[s] for s in SYSTEMS])
        return out

    def bands(self, groups):
        """{name: series} -> {name: {system: entry}}; one bundle per day support, allocated as in the registered run."""
        self.bound = self.DB.allocate([d for g in groups.values() for d in g.values()], self.SI)
        return {nm: {str(s): self.entry(d) for s, d in g.items()} for nm, g in groups.items()}

    def entry(self, days):
        day = self.DB.call(days, self.SI, self.bound[self.DB.signature(days)])
        clu = self.PA.two_way(days)
        point = self.PA.mean([r.value for r in self.DB.validated(days)])
        o = {'point': point, 'day': day, 'cluster': clu, 'positions': None}
        if day['usable'] and clu['usable']:
            o['positions'] = [dict(zip(('case', 'reference_lies'), self.PA.positions(ref, day, clu)), reference=ref) for ref in (0.0, self.PA.DELTA)]
        return o


def registered_part(entry):
    """The fields of a registered table entry this code recomputes."""
    return {k: entry[k] for k in ('point', 'day', 'cluster')}


def ratio(tab, PC, num, den, keep):
    """Registered supplementary (a) form: day means of both on the kept windows, theta of the frozen ratio function."""
    pop = tab.pop
    B, D = (PC.agg3(pop, np.where(keep, v, 0.0), keep)['day_values'] for v in (den, num))
    data = [{'city': pop.day_city[d], 'vehicle_day': pop.day_names[d], 'B': float(B[d]), 'D': float(D[d])} for d in sorted(B)]
    r = tab.SI.analyze_effect(data, expected_cities=tab.DB.CITIES, replicates=tab.DB.REPLICATES, seed=tab.DB.SEED)
    return {'theta': r['theta_hat'], 'usable': r['usable'], **({'low': r['ci_low'], 'high': r['ci_high']} if r['usable'] else {'reasons': r['reasons']})}
