"""CL739 v1.3 r3/r4: the secondary readings of the frozen ADDENDUM_07 (its SHA-256 is bound by the CL739 unlock key
addendum07_sha256 and recorded in the output by cl162.run_planted.section3_phase; r3 followed draft v0.14) section 3,
items 1-8, computed in the identity run (family 1, draw 0, level 0) from the in-memory derived table, which equals the
real table byte for byte (P02).  One output file per identity run; nothing printed.

Readings per identity run (the run's own policy; section 3 item 1):
  P_del    : deletion table Top-1, slot level (entries (w, slot); pairs = slot-role adjacent pairs);
             alignment form f_del on the same slot entries (item 8).
  G_direct : replacement table Top-1, action level (entries (w, o, i); pairs = (o, i) in both adjacent windows),
             plus the slot marginal (mean over the L_w candidates; slot-role pairs) and the candidate marginal (mean
             over the 14 slots; candidate-role pairs); alignment forms f (main) and f_g (sparse) on the action entries.
Definitions (07 s3):
  centring  : per replaceable window subtract the mean of all its entries (marginals: of its marginal values, which
              equals the window mean of the table);
  pairs     : derivation v1.2 s2 items 1-2 via stage0.adjacent_pairs (same identity, same role, adjacent windows with
              derived tables); product = x~(w) x~(w') (real: the object itself);
  T         : two aggregations - nested equal weight (pair -> adjacent window pair -> recording -> vehicle-day; only
              units with >= 1 pair; dropped counts reported) and pair-equal; per system, then the mean of the three;
  V, rho    : V = same aggregation of (x~1^2 + x~2^2)/2; rho = T/V (V = 0: undefined);
  reference : M = 999 family-1 permutations from an independent stream SeedSequence([739, 11, m, w]) (m = 1..M;
              pi then rho as planted.family1_window); the same permutations serve items 4 and 8; registered family-1
              draws 1-19 (stream 1) reported separately;
  position  : g = #(T_m >= T_real), h = #(T_m <= T_real), full precision, ties counted on both sides; (1 + g)/(M + 1);
              reference mean and 2.5% / 97.5% quantiles (Hyndman-Fan type 7, as core.quantile7);
  item 6    : (training-weighted mean of x~^2 over covered entries, any-two version) / (same over all entries);
  item 7    : sum_i w_i^2 s_w(i)^2 / sum_k (sum_{i in k} w_i s_w(i))^2, s_w = sqrt(equal-weight mean of x~^2 over the
              window's entries at that level); reported for any-two identities and for adjacent-chain identities;
  item 8    : beta_F = sum w x~ F / sum w F^2 per system; beta_bar = mean of the three; k_bar = beta_bar A(F)/Delta;
              k_bar < 0: k_{-F} = |beta_bar| A(-F)/Delta; reference: same rule per permutation (signed k), g', h',
              quantiles; beta_bar = 0: 'projection zero'; sum w F^2 = 0: 'undefined'.
  weights   : training weights (core.py:460-462): slot entry share/14, candidate entry share/L_w, action share/(14 L_w).
"""
import math

import numpy as np

from . import core as C
from . import planted as P
from . import stage0 as S0

# r4: no addendum-07 digest constant here (bound by the unlock; supplement 08 s1 item 3)
M_REF = 999
STREAM_REF = 11
OUTPUT_NAME = 'supp07_readings.json'
K = C.K


def perm_window(stream, m, w, L):
    """pi (14) then rho (L) from SeedSequence([739, stream, m, w]); stream 1 reproduces planted.family1_window."""
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([P.SEED_BASE, int(stream), int(m), int(w)])))
    return rng.permutation(K).astype(np.int64), rng.permutation(L).astype(np.int64)


def q7(v, p):
    v = sorted(v)
    return C.quantile7(np.asarray(v, dtype=np.float64), p) if v else math.nan


def isnum(x):
    return isinstance(x, (int, float)) and math.isfinite(x)


class Structure:
    """Label-free structure shared by all readings of one run: windows, weights, pairs per role, identities."""

    def __init__(self, dev, objects):
        self.dev, self.ob = dev, objects
        self.n_repl = dev.n_repl
        self.L = np.array([int(dev.n_rows[w] // K) for w in range(dev.n_repl)], dtype=np.int64)
        self.off = dev.row_off.astype(np.int64)
        self.share = np.array([float(dev.win_share[dev.repl_eval[w]]) for w in range(dev.n_repl)])
        self.rec = np.array([int(dev.rec[dev.repl_eval[w]]) for w in range(dev.n_repl)], dtype=np.int64)
        self.day = np.array([int(dev.day[dev.repl_eval[w]]) for w in range(dev.n_repl)], dtype=np.int64)
        pairs, stop = S0.adjacent_pairs(dev, objects)
        if stop:
            raise RuntimeError('adjacent pairs: %s' % stop)
        self.n_adjacent_all = len(pairs)
        self.wpairs = []                                  # adjacent window pairs with derived tables
        for e, e2 in pairs:
            if dev.repl[e] and dev.repl[e2]:
                t1 = objects.windows[dev.window_id[e]]['start_time']
                t2 = objects.windows[dev.window_id[e2]]['start_time']
                self.wpairs.append((int(dev.widx[e]), int(dev.widx[e2]), (t2 - t1) / 1e6))

    def role_pairs(self, role):
        """[(wpair index, w, p, w2, p2, gap_s)] for objects of `role` present in both windows (positions in id lists)."""
        out = []
        for j, (w, w2, gap) in enumerate(self.wpairs):
            a, b = self.ob.ids(w, role), self.ob.ids(w2, role)
            pb = {x: q for q, x in enumerate(b)}
            for p, x in enumerate(a):
                if x in pb:
                    out.append((j, w, p, w2, pb[x], gap))
        return out


# ================================================================================================ levels
class Level:
    """Entries of one (table, level): value index per entry, weight, window, identity; centred values per system."""

    def __init__(self, st, kind, table):
        self.st, self.kind = st, kind
        dev = st.dev
        if kind == 'pdel_slot':                         # Gdel Top-1, (w, slot)
            self.win = np.repeat(np.arange(st.n_repl), K)
            self.w = np.repeat(st.share / K, K)
            self.raw = table['Gdel'][:, 0, :]
        elif kind == 'gd_action':                       # D Top-1, (w, o, i)
            self.win = dev.row_window.astype(np.int64)
            self.w = (st.share / (K * st.L))[self.win]
            self.raw = table['D'][:, 0, :]
        elif kind == 'gd_slot_marginal':                # mean over candidates of each slot row
            D = table['D'][:, 0, :]
            vals = np.empty((3, st.n_repl * K))
            for w in range(st.n_repl):
                a, L = int(st.off[w]), int(st.L[w])
                vals[:, w * K:(w + 1) * K] = D[:, a:a + K * L].reshape(3, K, L).mean(axis=2)
            self.win = np.repeat(np.arange(st.n_repl), K)
            self.w = np.repeat(st.share / K, K)
            self.raw = vals
        elif kind == 'gd_cand_marginal':                # mean over slots of each candidate column
            D = table['D'][:, 0, :]
            parts, wins, ws = [], [], []
            for w in range(st.n_repl):
                a, L = int(st.off[w]), int(st.L[w])
                parts.append(D[:, a:a + K * L].reshape(3, K, L).mean(axis=1))
                wins.append(np.full(L, w)); ws.append(np.full(L, st.share[w] / L))
            self.raw = np.concatenate(parts, axis=1)
            self.win = np.concatenate(wins)
            self.w = np.concatenate(ws)
        else:
            raise ValueError(kind)
        self.start = np.concatenate([[0], np.cumsum(np.bincount(self.win, minlength=st.n_repl))[:-1]]).astype(np.int64)
        self.n_per = np.bincount(self.win, minlength=st.n_repl).astype(np.int64)
        self.xt = self.center(self.raw)

    def center(self, raw):
        out = np.empty_like(raw, dtype=np.float64)
        for w in range(self.st.n_repl):
            a, n = int(self.start[w]), int(self.n_per[w])
            seg = raw[:, a:a + n]
            out[:, a:a + n] = seg - np.array([math.fsum(seg[s].tolist()) / n for s in range(seg.shape[0])])[:, None]
        return out

    def entry(self, w, p, q=None):
        """Entry index of slot position p (and candidate position q) in window w at this level."""
        if self.kind in ('pdel_slot', 'gd_slot_marginal'):
            return int(self.start[w]) + p
        if self.kind == 'gd_cand_marginal':
            return int(self.start[w]) + q
        return int(self.start[w]) + p * int(self.st.L[w]) + q

    def identities(self, version):
        """Identity id per entry: any-two (recording, object, role-specific) or adjacent chain (union-find)."""
        st, ob = self.st, self.st.ob
        keys = []
        for w in range(st.n_repl):
            r, s, c = int(st.rec[w]), ob.slot[w], ob.cand[w]
            if self.kind in ('pdel_slot', 'gd_slot_marginal'):
                keys += [(r, x) for x in s]
            elif self.kind == 'gd_cand_marginal':
                keys += [(r, x) for x in c]
            else:
                keys += [(r, o, i) for o in s for i in c]
        if version == 'any_two':
            idmap = {}
            return np.array([idmap.setdefault(k, len(idmap)) for k in keys], dtype=np.int64)
        parent = list(range(len(keys)))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        for a, b in self.pair_entries(real_only=True):
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb
        roots = {}
        return np.array([roots.setdefault(find(i), len(roots)) for i in range(len(keys))], dtype=np.int64)

    def pairs(self):
        """[(wpair, w, w2, p1, q1, p2, q2, gap)] - the level's object pairs (q = None for slot levels)."""
        st = self.st
        if hasattr(self, '_pairs'):
            return self._pairs
        if self.kind in ('pdel_slot', 'gd_slot_marginal'):
            pr = [(j, w, w2, p, None, p2, None, g) for j, w, p, w2, p2, g in st.role_pairs(P.ROLE_SLOT)]
        elif self.kind == 'gd_cand_marginal':
            pr = [(j, w, w2, None, p, None, p2, g) for j, w, p, w2, p2, g in st.role_pairs(P.ROLE_CAND)]
        else:
            sp = {}
            for j, w, p, w2, p2, g in st.role_pairs(P.ROLE_SLOT):
                sp.setdefault(j, []).append((p, p2))
            pr = []
            for j, w, q, w2, q2, g in st.role_pairs(P.ROLE_CAND):
                for p, p2 in sp.get(j, []):
                    pr.append((j, w, w2, p, q, p2, q2, g))
        self._pairs = pr
        return pr

    def pair_entries(self, real_only=True):
        return [(self.entry(w, p, q), self.entry(w2, p2, q2)) for j, w, w2, p, q, p2, q2, g in self.pairs()]


# ================================================================================================ aggregation
def aggregate(st, pairs, vals):
    """vals[k]: per pair value.  Returns (nested equal weight, pair-equal)."""
    if not pairs:
        return math.nan, math.nan
    by_wp = {}
    for (j, w, w2, *_), v in zip(pairs, vals):
        by_wp.setdefault(j, []).append(v)
    by_rec = {}
    for j, vs in by_wp.items():
        w = st.wpairs[j][0]
        by_rec.setdefault((int(st.day[w]), int(st.rec[w])), []).append(math.fsum(vs) / len(vs))
    by_day = {}
    for (d, r), vs in by_rec.items():
        by_day.setdefault(d, []).append(math.fsum(vs) / len(vs))
    nested = math.fsum(math.fsum(v) / len(v) for v in by_day.values()) / len(by_day)
    return nested, math.fsum(vals) / len(vals)


def units(st, pairs):
    """r4 (supplement 08 s1 item 2; frozen 07 s3 item 1): dropped counts relative to ALL adjacent window pairs of the
    evaluation windows, ALL recordings and ALL vehicle-days of the dev structure (cl162.core.Dev), read from the data."""
    wp = {p[0] for p in pairs}
    recs = {(int(st.day[st.wpairs[j][0]]), int(st.rec[st.wpairs[j][0]])) for j in wp}
    days = {d for d, _ in recs}
    n_rec, n_day = len(st.dev.rec_names), len(st.dev.day_names)
    return {'pairs': len(pairs), 'window_pairs_kept': len(wp), 'window_pairs_with_derived_tables': len(st.wpairs),
            'adjacent_pairs_all': st.n_adjacent_all, 'window_pairs_dropped': st.n_adjacent_all - len(wp),
            'recordings_total': n_rec, 'recordings_kept': len(recs), 'recordings_dropped': n_rec - len(recs),
            'vehicle_days_total': n_day, 'vehicle_days_kept': len(days), 'vehicle_days_dropped': n_day - len(days),
            'denominators': 'all adjacent evaluation-window pairs / all recordings / all vehicle-days of the dev structure'}


def position(real, ref):
    ref = [x for x in ref if isnum(x)]
    if not isnum(real) or not ref:
        return {'g': None, 'h': None, 'position': None, 'n_ref': len(ref)}
    g = sum(1 for x in ref if x >= real)
    h = sum(1 for x in ref if x <= real)
    return {'g': g, 'h': h, 'position': (1 + g) / (len(ref) + 1), 'n_ref': len(ref),
            'ref_mean': math.fsum(ref) / len(ref), 'ref_q025': q7(ref, 0.025), 'ref_q975': q7(ref, 0.975)}


# ================================================================================================ permutations
def window_perms(st, stream, m):
    """pi, rho for every replaceable window under (stream, m)."""
    return [perm_window(stream, m, w, int(st.L[w])) for w in range(st.n_repl)]


def substitute_entry(lv, perms, w, p, q):
    pi, rho = perms[w]
    if lv.kind in ('pdel_slot', 'gd_slot_marginal'):
        return int(lv.start[w]) + int(pi[p])
    if lv.kind == 'gd_cand_marginal':
        return int(lv.start[w]) + int(rho[q])
    return int(lv.start[w]) + int(pi[p]) * int(lv.st.L[w]) + int(rho[q])


def src_index(lv, perms):
    """Global source entry for every entry of the level under perms (for item 8 on whole tables)."""
    st = lv.st
    out = np.empty(len(lv.w), dtype=np.int64)
    for w in range(st.n_repl):
        pi, rho = perms[w]
        a = int(lv.start[w])
        if lv.kind in ('pdel_slot', 'gd_slot_marginal'):
            out[a:a + K] = a + pi
        elif lv.kind == 'gd_cand_marginal':
            out[a:a + int(st.L[w])] = a + rho
        else:
            L = int(st.L[w])
            out[a:a + K * L] = a + (pi[:, None] * L + rho[None, :]).reshape(-1)
    return out


def covariance_T(lv, perms):
    """T (nested, pair-equal) averaged over the three systems for one permutation (None = real)."""
    pr = lv.pairs()
    if perms is None:
        e1 = np.array([lv.entry(w, p, q) for j, w, w2, p, q, p2, q2, g in pr], dtype=np.int64)
        e2 = np.array([lv.entry(w2, p2, q2) for j, w, w2, p, q, p2, q2, g in pr], dtype=np.int64)
    else:
        e1 = np.array([substitute_entry(lv, perms, w, p, q) for j, w, w2, p, q, p2, q2, g in pr], dtype=np.int64)
        e2 = np.array([substitute_entry(lv, perms, w2, p2, q2) for j, w, w2, p, q, p2, q2, g in pr], dtype=np.int64)
    per = []
    for s in range(3):
        prod = (lv.xt[s, e1] * lv.xt[s, e2]).tolist() if len(pr) else []
        per.append(aggregate(lv.st, pr, prod))
    return per, e1, e2


def mean3(xs):
    return math.fsum(xs) / 3.0 if all(isnum(x) for x in xs) else math.nan


# ================================================================================================ items 6, 7
def item6(lv, ids_any):
    counts = np.bincount(ids_any)
    covered = counts[ids_any] >= 2
    out = []
    for s in range(3):
        x2 = lv.xt[s] ** 2
        num = math.fsum((lv.w[covered] * x2[covered]).tolist()) / math.fsum(lv.w[covered].tolist()) if covered.any() else math.nan
        den = math.fsum((lv.w * x2).tolist()) / math.fsum(lv.w.tolist())
        out.append(num / den if den > 0 and isnum(num) else math.nan)
    return {'per_system': out, 'mean_of_systems': mean3(out), 'covered_entries': int(covered.sum()), 'entries': int(len(lv.w))}


def item7(lv, ids):
    out = []
    for s in range(3):
        x2 = lv.xt[s] ** 2
        sw = np.sqrt(np.array([float(np.mean(x2[int(lv.start[w]):int(lv.start[w] + lv.n_per[w])])) for w in range(lv.st.n_repl)]))
        ws = lv.w * sw[lv.win]
        num = math.fsum((ws ** 2).tolist())
        Wk = np.bincount(ids, weights=ws)
        den = math.fsum((Wk ** 2).tolist())
        out.append(num / den if den > 0 else 'undefined')   # every window scale 0: undefined (07 s3 item 7)
    eq = math.fsum((lv.w ** 2).tolist()) / math.fsum((np.bincount(ids, weights=lv.w) ** 2).tolist())
    return {'per_system': out, 'mean_of_systems': mean3(out) if all(isnum(x) for x in out) else 'undefined',
            'equal_scale_value_n_corr_over_n_ind': eq}


# ================================================================================================ item 8
def form_surface(surf, form):
    return {'main': surf.f, 'sparse': surf.f_g, 'del': surf.fdel}[form]


def size_of(surf, form, v):
    return surf.size_del(v) if form == 'del' else surf.size_swap(v)


def item8_beta(lv, F, src=None):
    """per-system beta_F; src = permuted source entries (None = real)."""
    wF = lv.w * F
    den = math.fsum((lv.w * F * F).tolist())
    if den == 0:
        return None, den
    out = []
    for s in range(3):                                   # np.dot for the real value and every permutation alike
        x = lv.xt[s] if src is None else lv.xt[s, src]
        out.append(float(np.dot(wF, x)) / den)
    return out, den


def k_of(beta_bar, A):
    return beta_bar * A / P.DELTA_MM if isnum(A) and A > 0 else math.nan


# ================================================================================================ the run
def compute(dev, derived, objects, surf, policy, M=M_REF, registered=19):
    st = Structure(dev, objects)
    kinds = ['pdel_slot'] if policy == 'P_del' else ['gd_action', 'gd_slot_marginal', 'gd_cand_marginal']
    forms = [('del', 'pdel_slot')] if policy == 'P_del' else [('main', 'gd_action'), ('sparse', 'gd_action')]
    levels = {k: Level(st, k, derived) for k in kinds}
    out = {'format': 'cl739-supp07-readings-v1', 'policy': policy,
           'M': M, 'reference_stream': 'SeedSequence([739, %d, m, w]) m = 1..M; pi = permutation(14) then '
                                      'rho = permutation(L_w) (as planted.family1_window)' % STREAM_REF,
           'registered_draws': registered, 'levels': {}, 'alignment': {}}
    # real
    real = {}
    for k, lv in levels.items():
        per, e1, e2 = covariance_T(lv, None)
        pr = lv.pairs()
        V = []
        for s in range(3):
            sq = ((lv.xt[s, e1] ** 2 + lv.xt[s, e2] ** 2) / 2.0).tolist() if len(pr) else []
            V.append(aggregate(st, pr, sq))
        real[k] = (per, V)
    betas = {}
    for form, k in forms:
        F = form_surface(surf, form)
        b, den = item8_beta(levels[k], F)
        betas[form] = (b, den)
    # reference and registered draws (same permutations for covariance and alignment)
    refT = {k: {'nested': [], 'pair_equal': []} for k in levels}
    refk = {form: [] for form, _ in forms}
    regT = {k: {'nested': [], 'pair_equal': []} for k in levels}
    regk = {form: [] for form, _ in forms}
    A = {form: size_of(surf, form, form_surface(surf, form)) for form, _ in forms}
    Aneg = {form: size_of(surf, form, -form_surface(surf, form)) for form, _ in forms}
    for stream, count, Tdst, kdst in ((STREAM_REF, M, refT, refk), (P.STREAM_FAMILY1, registered, regT, regk)):
        for m in range(1, count + 1):
            perms = window_perms(st, stream, m)
            for k, lv in levels.items():
                per, _, _ = covariance_T(lv, perms)
                Tdst[k]['nested'].append(mean3([x[0] for x in per]))
                Tdst[k]['pair_equal'].append(mean3([x[1] for x in per]))
            srcs = {}
            for form, k in forms:
                F = form_surface(surf, form)
                if k not in srcs:
                    srcs[k] = src_index(levels[k], perms)
                b, den = item8_beta(levels[k], F, srcs[k])
                kdst[form].append(k_of(math.fsum(b) / 3.0, A[form]) if b is not None else math.nan)
    for k, lv in levels.items():
        per, V = real[k]
        pr = lv.pairs()
        rec = {'units': units(st, pr), 'gaps_s': {'min': min(p[7] for p in pr) if pr else None,
                                                  'q25': q7([p[7] for p in pr], .25), 'median': q7([p[7] for p in pr], .5),
                                                  'q75': q7([p[7] for p in pr], .75), 'max': max(p[7] for p in pr) if pr else None}}
        for a, idx in (('nested', 0), ('pair_equal', 1)):
            T = [x[idx] for x in per]
            Vs = [x[idx] for x in V]
            Treal = mean3(T)
            Vbar = mean3(Vs)
            rho = [t / v if isnum(t) and isnum(v) and v != 0 else None for t, v in zip(T, Vs)]
            rec[a] = {'T_per_system': T, 'T_real': Treal, 'V_per_system': Vs, 'V_mean': Vbar,
                      'rho_per_system': rho, 'rho': (Treal / Vbar) if isnum(Treal) and isnum(Vbar) and Vbar != 0 else 'undefined',
                      'reference': position(Treal, refT[k][a]),
                      'registered_draws_T': regT[k][a]}
        ids_any = lv.identities('any_two')
        ids_adj = lv.identities('adjacent')
        rec['item6_covered_over_all_mean_square'] = item6(lv, ids_any)
        rec['item7_scale_weighted_ratio'] = {'any_two': item7(lv, ids_any), 'adjacent_chain': item7(lv, ids_adj)}
        out['levels'][k] = rec
    for form, k in forms:
        b, den = betas[form]
        if b is None:
            out['alignment'][form] = {'status': 'undefined', 'sum_wF2': den}
            continue
        bbar = math.fsum(b) / 3.0
        kbar = k_of(bbar, A[form])
        r = {'level': k, 'beta_per_system': b, 'beta_bar': bbar, 'sum_wF2': den, 'A_F': A[form], 'A_minus_F': Aneg[form],
             'k_bar': kbar, 'reference': position(kbar, refk[form]), 'registered_draws_k': regk[form]}
        if bbar == 0:
            r['status'] = 'projection zero'
        elif kbar < 0:
            r['status'] = 'opposite'
            r['k_minus_F'] = abs(bbar) * Aneg[form] / P.DELTA_MM if isnum(Aneg[form]) and Aneg[form] > 0 else math.nan
        else:
            r['status'] = 'same direction'
        out['alignment'][form] = r
    out['status'] = 'complete'
    return out
