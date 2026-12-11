"""CL307 independent reference (SPEC_CL307_v0_3.md 5201393e...).  STAND-IN，仅验证流程，无科学含义.

Written from the definitions in SPEC_CL307_v0_3.md sections 1-5.  Imports only generic libraries (hashlib, json, math,
numpy) and the generic manifest module cl307_env; no CL1xx/CL2xx/CL279/CL298 module, no shared reader, fit or random
stream object, no call into the port.  It opens only the authenticated cache index and its named history members and
the two ledgers' HEADER/INDEX and their named prediction members (never the CL279 CSVs, never a label).

Numerical contract: the primitive sequence of the cited bindings (generic NumPy calls on identically ordered and shaped
operands), so that the result can be compared bit for bit (route (a)).

Run mode (inside the confined reference view):  python -I -B cl307_ref.py CONFIG.json OUT_FD
All results are streamed as frames to OUT_FD (volatile IPC to the adjudicator); nothing is written to disk.
"""
import hashlib
import json
import math
import os
import stat
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cl307_env as ENV  # noqa: E402

# ------------------------------------------------------------------------------------------------ fixed definitions
N_FOLDS = 5
K14 = 14
ANCHOR = 20
PAST = 21
DT = 0.1
ALPHAS = (0.1, 10.0, 1e3, 1e5, 1e7)
LAMS = (0.1, 0.2, 0.3, 0.5, 0.7, 1.0, 1.5, 2.0)
KAPPAS = (0.05, 0.1, 0.2, 0.3, 0.5, 0.75, 1.0)
RHOS = (0.01, 0.02, 0.05, 0.10, 0.15, 0.25, 0.35, 0.50, 0.75, 1.00)
TOL_MM = 1e-6
DECILES = tuple(k / 10.0 for k in range(1, 10))
FUTURE_PREFIX = (20261118, 279)
FOLD_PREFIX = 'womd-fold-v1|'
N_NEAREST = 20
AB = tuple((a, al) for a in range(N_FOLDS) for al in ALPHAS)          # pass-2 prior rows, (outer fold, alpha)
LANES = len(AB) * len(LAMS)                                          # 200


class RefError(RuntimeError):
    """A reference-side input or degeneracy stop; carries a key, never a protected value."""


# ------------------------------------------------------------------------------------------------ file identity
def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


def confined(root, rel):
    if not isinstance(rel, str) or rel.startswith('/') or '\\' in rel or any(p in ('..', '') for p in rel.split('/')):
        raise RefError('member name rejected: %r' % (rel,))
    path = os.path.join(root, rel)
    real = os.path.realpath(path)
    if not real.startswith(os.path.realpath(root) + os.sep):
        raise RefError('member escapes its root: %r' % (rel,))
    st = os.lstat(path)
    if not stat.S_ISREG(st.st_mode):
        raise RefError('member is not a regular file: %r' % (rel,))
    return path


def authenticate(path, want):
    st = os.lstat(path)
    if not stat.S_ISREG(st.st_mode):
        raise RefError('not a regular file: %s' % os.path.basename(path))
    got = sha256_file(path)
    if got != want:
        raise RefError('SHA-256 differs: %s' % os.path.basename(path))
    st2 = os.stat(path)
    if (st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns) != (st2.st_dev, st2.st_ino, st2.st_size, st2.st_mtime_ns):
        raise RefError('file identity changed during authentication: %s' % os.path.basename(path))
    return (st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns)


def pinned(path, ident):
    st = os.stat(path)
    if (st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns) != ident:
        raise RefError('file identity changed after authentication: %s' % os.path.basename(path))


def load_npz(path, schema):
    """Read only the named members (numeric, no pickle); validate dtype and shape before any cast."""
    out = {}
    with np.load(path, allow_pickle=False) as z:
        for key, (dt, shape) in schema.items():
            if key not in z.files:
                raise RefError('member array missing: %s' % key)
            a = z[key]
            if a.dtype.str != dt:
                raise RefError('unexpected on-disk dtype for %s: %s' % (key, a.dtype.str))
            if shape is not None and tuple(a.shape) != tuple(shape):
                raise RefError('unexpected shape for %s' % key)
            out[key] = a
    return out


def canon(a):
    """Canonical SHA-256 of an array: complete little-endian C-order bytes (float64 / int64 / bool as given)."""
    a = np.ascontiguousarray(a)
    if a.dtype.byteorder == '>':
        a = a.astype(a.dtype.newbyteorder('<'))
    return hashlib.sha256(a.tobytes()).hexdigest()


def id_stream_digest(ids):
    h = hashlib.sha256()
    for s in ids:
        b = s.encode('utf-8')
        h.update(len(b).to_bytes(8, 'little'))
        h.update(b)
    return h.hexdigest()


# ------------------------------------------------------------------------------------------------ section 2 identities
def fold_of(scenario_id):
    d = hashlib.sha256((FOLD_PREFIX + scenario_id).encode('utf-8')).digest()
    return int.from_bytes(d, 'big') % N_FOLDS


def tier_of(v0):
    v0 = float(v0)
    if v0 < 0.5:
        return 0
    if v0 < 5.0:
        return 1
    return 2


def valid_idx(mask):
    return np.flatnonzero(np.asarray(mask).astype(bool))


def stand_in_future(hist32, mask, stored_index):
    """Section 2.2: CV from the last two valid ego frames + the keyed PCG64 noise.  None if fewer than two."""
    v = valid_idx(mask)
    if len(v) < 2:
        return None
    kprev, klast = int(v[-2]), int(v[-1])
    p = np.asarray(hist32, dtype=np.float64)
    vel = (p[klast] - p[kprev]) / (DT * (klast - kprev))
    tt = DT * (ANCHOR - klast) + DT * np.arange(1, 31)
    cv = p[klast][None] + tt[:, None] * vel[None]
    g = np.random.Generator(np.random.PCG64(np.random.SeedSequence([FUTURE_PREFIX[0], FUTURE_PREFIX[1], int(stored_index)])))
    na, nb, nc = g.normal(0, 0.4), g.normal(0, 0.15), g.normal(0, 0.3)
    t = np.arange(1, 31, dtype=float) / 10
    return cv + np.column_stack((na * t + 0.5 * nb * t ** 2, 0.5 * nc * t ** 2))


def _seg_path(p, V):
    return math.fsum(float(np.hypot(*(p[V[j + 1]] - p[V[j]]))) for j in range(len(V) - 1))


def _last_two_speed(p, V):
    kl, kp = int(V[-1]), int(V[-2])
    vel = (p[kl] - p[kp]) / (DT * (kl - kp))
    return float(np.hypot(*vel))


def slot_summary(traj32, mask):
    """F0 columns 1-16 for one occupied S0 slot (section 3 table)."""
    traj32 = np.asarray(traj32)
    V = valid_idx(mask)
    if len(V) == 0:
        raise RefError('occupied slot without a valid history frame')
    p = traj32[:, 0:2].astype(np.float64)
    kf, kl = int(V[0]), int(V[-1])
    last = p[kl]
    nv = len(V)
    span = DT * (kl - kf)
    vavg = (last - p[kf]) / span if nv >= 2 else np.zeros(2)
    dist = np.hypot(p[V, 0], p[V, 1])
    if nv >= 2:
        speed = _last_two_speed(p, V)
        rate = _seg_path(p, V) / span
    else:
        speed, rate = 0.0, 0.0
    t6, t7, t8 = (float(traj32[kl, c]) for c in (6, 7, 8))
    return np.array([last[0], last[1], vavg[0], vavg[1], dist[-1], dist.min(), dist.mean(), t6, t7, t8, speed, rate,
                     float(traj32[kl, 33]), float(traj32[kl, 34]), nv / PAST, span], dtype=np.float64)


def ego_history(trajs32, masks):
    """(last-two speed, valid-history path length) of the ego (slot 0)."""
    p = trajs32[0, :, :2].astype(np.float64)
    V = valid_idx(masks[0])
    if len(V) == 0:
        raise RefError('ego without a valid history frame')
    speed = _last_two_speed(p, V) if len(V) >= 2 else 0.0
    return speed, _seg_path(p, V)


def anchor_speed(trajs32, masks):
    t = np.asarray(trajs32[0], dtype=np.float64)
    m = np.asarray(masks[0]).astype(bool)
    return float(np.hypot(t[ANCHOR, 35], t[ANCHOR, 36])) if m[ANCHOR] else float('nan')


def context18(trajs32, masks):
    H = np.stack([slot_summary(trajs32[s], masks[s]) for s in range(1, K14 + 1)])
    if not bool(np.asarray(masks[0])[ANCHOR]):
        raise RefError('ego invalid at the anchor frame')
    speed, path = ego_history(trajs32, masks)
    return np.concatenate([H.mean(axis=0), [speed, path]])


def s0_summary15(traj_s0, probs_s0):
    """F0 columns 22-36 from the stored S0 output."""
    pr = np.asarray(probs_s0, dtype=np.float64)
    tr = np.asarray(traj_s0, dtype=np.float64)[:, :30, :2]
    k = int(np.argmax(pr))
    srt = np.sort(pr)[::-1]
    top = tr[k]
    pts = np.concatenate([top[f] for f in (9, 19, 29)])
    end = tr[:, 29, :]
    return np.concatenate([pr, [srt[0] - srt[1]], pts, end.std(axis=0)])


def top1_axis(traj, probs):
    pk = np.asarray(probs, dtype=np.float64)
    k = np.argmax(pk, axis=1)
    Y = np.asarray(traj)[np.arange(len(k)), k, :30, :2].astype(np.float64)
    return Y, k


def expected_triples(q, L):
    t = [(0, -1, -1)] + [(1, o, -1) for o in range(1, q + 1)]
    if L >= 1:
        t += [(2, o, i) for o in range(1, K14 + 1) for i in range(L)]
    return np.array(t, dtype=np.int64)


# ------------------------------------------------------------------------------------------------ section 3 arithmetic
def ade_mm(Y, y):
    return 1000.0 * np.linalg.norm(Y - y, axis=-1).sum(axis=-1) / 30


def realized(e, c):
    """H(e, c) = 1000 (M(e) - M(e - c)) mm, M = mean of the 30 framewise norms."""
    e = np.asarray(e, dtype=np.float64)
    c = np.asarray(c, dtype=np.float64)
    return 1000.0 * (np.linalg.norm(e, axis=-1).mean(axis=-1) - np.linalg.norm(e - c, axis=-1).mean(axis=-1))


def mag_mm(p):
    return 1000.0 * np.linalg.norm(np.asarray(p, dtype=np.float64), axis=-1).mean(axis=-1)


def layer10(v0, cuts):
    return np.searchsorted(np.asarray(cuts), np.asarray(v0, dtype=np.float64), side='right').astype(np.int64)


def tier_vec(v0):
    return np.array([tier_of(v) for v in np.asarray(v0, dtype=np.float64)], dtype=np.int64)


def all_keys():
    import itertools
    out = []
    for m in (1, 2, 3):
        out += [frozenset(c) for c in itertools.combinations(range(N_FOLDS), m)]
    return out


def mkey(a, g):
    return frozenset({int(a), int(g)})


def key_name(K):
    return '-'.join(str(x) for x in sorted(K))


def cmed_tables(E, v0, eligible_by_key, strict=True):
    """C-med per exclusion key: P10 coordinatewise median of the eligible training scenes, P3 fallback; strict stop on
    any nonfinite lookup.  Returns per key: values (n,30,2), strata10, cuts, layer counts, fallback flags."""
    n = len(v0)
    st3 = tier_vec(v0)
    out = {}
    for K, elig in eligible_by_key.items():
        cuts = np.quantile(np.asarray(v0)[elig], DECILES)
        st10 = layer10(v0, cuts)
        present10 = sorted(set(st10[elig].tolist()))
        present3 = sorted(set(st3[elig].tolist()))
        med10 = {s: np.median(E[np.flatnonzero(elig & (st10 == s))], axis=0) for s in present10}
        med3 = {s: np.median(E[np.flatnonzero(elig & (st3 == s))], axis=0) for s in present3}
        vals = np.empty_like(E)
        fb = np.zeros(n, dtype=bool)
        bad = []
        for i in range(n):
            s = int(st10[i])
            if s in med10:
                vals[i] = med10[s]
            else:
                fb[i] = True
                t = int(st3[i])
                if t in med3:
                    vals[i] = med3[t]
                else:
                    vals[i] = np.nan
                    bad.append(i)
        if strict and (bad or not np.isfinite(vals).all()):
            badw = np.flatnonzero(~np.isfinite(vals).all(axis=(1, 2)))
            raise RefError('C-eval nonfinite lookup for key %s, affected windows %d, first ordinal %d'
                           % (key_name(K), len(badw), int(badw[0])))
        out[K] = {'values': vals, 'strata10': st10, 'cuts': cuts, 'fallback': fb,
                  'count10': {int(s): int(np.sum(elig & (st10 == s))) for s in present10},
                  'count3': {int(s): int(np.sum(elig & (st3 == s))) for s in present3},
                  'n_train': int(elig.sum())}
    return out


def standin_table(v0, E):
    v0 = np.asarray(v0, dtype=np.float64)
    active = v0 >= 0.5
    if not active.any():
        raise RefError('stand-in external table: empty active layer')
    cuts = np.quantile(v0[active], DECILES)
    lay = layer10(v0, cuts)
    med = np.empty((10, 30, 2))
    counts = []
    for i in range(10):
        mem = np.flatnonzero(active & (lay == i))
        counts.append(int(len(mem)))
        if len(mem) == 0:
            raise RefError('stand-in external table: empty layer %d' % i)
        med[i] = np.median(E[mem], axis=0)
    vals = 0.5 * med
    if not (np.isfinite(cuts).all() and np.isfinite(vals).all()) or np.any(np.diff(cuts) < 0):
        raise RefError('stand-in external table: invalid')
    corr = np.where((v0 >= 0.5)[:, None, None], vals[lay], 0.0)
    return {'cuts': cuts, 'values': vals, 'layers': lay, 'counts': counts, 'active': active, 'correction': corr}


class RidgeRef:
    """Standardize with training mean / population SD (zero-SD columns forced to 0); (Z'Z + alpha I) b = Z'(Y - Ybar)."""

    def __init__(self, X, Y, alpha):
        X = np.asarray(X, dtype=np.float64)
        Y = np.asarray(Y, dtype=np.float64)
        self.mu = X.mean(axis=0)
        sd = X.std(axis=0)
        self.keep = sd > 0
        self.sd = np.where(self.keep, sd, 1.0)
        Z = self.z(X)
        self.ybar = Y.mean(axis=0)
        G = Z.T @ Z + alpha * np.eye(X.shape[1])
        self.beta = np.linalg.solve(G, Z.T @ (Y - self.ybar))

    def z(self, X):
        Z = (np.asarray(X, dtype=np.float64) - self.mu) / self.sd
        Z[:, ~self.keep] = 0.0
        return Z

    def predict(self, X):
        return self.ybar + self.z(X) @ self.beta


def n4_projection(rhat, M6, k0):
    M6 = np.asarray(M6, dtype=np.float64)
    k0 = int(k0)
    B = np.stack([(M6[k] - M6[k0]).reshape(-1) for k in range(len(M6)) if k != k0], axis=1)
    coef = np.linalg.lstsq(B, np.asarray(rhat, dtype=np.float64).reshape(-1), rcond=None)[0]
    return (B @ coef).reshape(30, 2)


def n6_layers(res, layers):
    """Per P10 layer: leading right singular vector (uncentred), sign by x-sum, unit mean frame norm; median scale."""
    res = np.asarray(res, dtype=np.float64)
    layers = np.asarray(layers)
    fit, info = {}, {}
    for k in sorted(set(layers.tolist())):
        rows = res[layers == k]
        _, sv, vh = np.linalg.svd(rows.reshape(len(rows), 60), full_matrices=False)
        v = vh[0].reshape(30, 2)
        xs = v[:, 0].sum()
        degenerate = bool(sv[0] == 0 or (len(sv) > 1 and sv[0] == sv[1]) or xs == 0)
        if xs < 0:
            v = -v
        v = v / np.linalg.norm(v, axis=-1).mean()
        m = float(np.median(mag_mm(rows)))
        fit[int(k)] = (v, m)
        info[int(k)] = {'count': int(len(rows)), 'degenerate': degenerate, 'single_sv': bool(len(sv) == 1)}
    return fit, info


def n6_correction(ip, V, mk, has, kappa):
    ip = np.asarray(ip, dtype=np.float64)
    ok = np.asarray(has, dtype=bool) & (ip != 0)
    c = (kappa * np.asarray(mk) / 1000.0 * np.sign(ip))[:, None, None] * np.asarray(V, dtype=np.float64)
    return np.where(ok[:, None, None], c, 0.0), np.abs(ip), ok


def with_nan(score, ok):
    return np.where(np.asarray(ok, dtype=bool), np.asarray(score, dtype=np.float64), np.nan)


def gate(inc, score, tau):
    inc = np.asarray(inc, dtype=np.float64)
    act = np.isfinite(score) & (np.asarray(score) > tau)
    return np.where(act, inc, 0.0), act


def q7(s, p):
    n = len(s)
    if n == 1:
        return float(s[0])
    h = (n - 1) * p
    i = int(math.floor(h))
    if i >= n - 1:
        return float(s[-1])
    return float(s[i] + (h - i) * (s[i + 1] - s[i]))


def p6_thresholds(S):
    S = np.sort(np.asarray(S, dtype=np.float64))
    if len(S) == 0:
        return [(g, math.inf) for g in range(1, 13)]
    out = [(1, math.inf)]
    for j, rho in enumerate(RHOS):
        out.append((j + 2, -math.inf if rho == 1.00 else q7(S, 1.0 - rho)))
    out.append((12, 0.0))
    return out


def p6_rows(sc, u, eidx, keep, n):
    fin = np.isfinite(sc)
    S = sc[fin]
    rows = []
    for grid, tau in p6_thresholds(S):
        act = np.isfinite(sc) & (sc > tau)
        inc = np.zeros(n)
        g = np.zeros(n)
        inc[eidx[act]] = u[act]
        g[eidx[act]] = 1.0
        rows.append({'grid': grid, 'tau': tau, 'U': float(inc[keep].mean()), 'rate': float(g[keep].mean()),
                     'acted': int(np.sum(g.astype(bool) & keep)), 'S_size': int(len(S))})
    return rows


def kept_rows(cands, tol=TOL_MM):
    umax = max(c['U'] for c in cands)
    return [c for c in cands if umax - c['U'] <= tol]


def choose_S(cands):           # CG / S / S_donor: smaller lam, larger alpha, smaller rate, smaller grid
    return min(kept_rows(cands), key=lambda c: (c['lam'], -c['alpha'], c['rate'], c['grid']))


def choose_N6(cands):          # N1-N4, N6: smaller step, larger alpha, smaller rate, smaller grid
    return min(kept_rows(cands), key=lambda c: (c['p'], -c['alpha'], c['rate'], c['grid']))


def choose_1se(rows, u_star, se):
    ok = [c for c in rows if c['U'] >= u_star - se]
    return min(ok, key=lambda c: (c['rate'], c['grid']))


def donors_ranked(tier, v0, ids, repl, depth=2):
    """Section 4: within the recipient's P3 among final R (any fold), rank all by (1 + |v0|, ID UTF-8 bytes); donors
    by |rank distance| then lower rank.  Returns arrays first (n,), second (n,) (-1 if absent) and pool sizes."""
    n = len(ids)
    first = np.full(n, -1, dtype=np.int64)
    second = np.full(n, -1, dtype=np.int64)
    pool = np.zeros(n, dtype=np.int64)
    r_idx = np.flatnonzero(np.asarray(repl, dtype=bool))
    for t in sorted(set(int(tier[k]) for k in r_idx)):
        mem = [int(k) for k in r_idx if int(tier[k]) == t]
        seq = sorted(mem, key=lambda k: (1.0 + abs(float(v0[k])), ids[k].encode('utf-8')))
        for r, k in enumerate(seq):
            order = sorted(((abs(r2 - r), r2) for r2 in range(len(seq)) if r2 != r))[:N_NEAREST]
            pool[k] = len(order)
            if order:
                first[k] = seq[order[0][1]]
            if len(order) > 1:
                second[k] = seq[order[1][1]]
    return first, second, pool


# ------------------------------------------------------------------------------------------------ pass 2 (menus)
def menu_scores(Y, sw, pri, chunk=64):
    """Predicted gains D (mm) of every action under every prior, first maximum over the swap rows in stored order."""
    sc = np.empty(len(pri))
    jj = np.empty(len(pri), dtype=np.int64)
    for c0 in range(0, len(pri), chunk):
        ystar = Y[0][None] - pri[c0:c0 + chunk]
        J = 1000.0 * np.linalg.norm(Y[None] - ystar[:, None], axis=-1).sum(axis=-1) / 30
        D = J[:, 0:1] - J
        for q in range(len(D)):
            row = D[q][sw]
            j = int(np.argmax(row))
            sc[c0 + q], jj[c0 + q] = float(row[j]), j
    return sc, jj


def menu_realized5(Y, sw, res5):
    ystar = np.stack([Y[0] - res5[a] for a in range(len(res5))])
    J = 1000.0 * np.linalg.norm(Y[None] - ystar[:, None], axis=-1).sum(axis=-1) / 30
    return (J[:, 0:1] - J)[:, sw]


_P2 = None


def _p2_one(k):
    G = _P2
    base = np.stack([G['BASEB'][al][a][k] for a, al in AB])
    pri = np.stack([lam * base[i] for i in range(len(base)) for lam in LAMS])
    Y, sw = G['menus'][k]
    sS, jS = menu_scores(Y, sw, pri, G['chunk'])
    d = int(G['donor'][k])
    res5 = np.stack([G['R_of'][mkey(a, G['fold'][k])][k] for a in range(N_FOLDS)])
    a_lane = G['a_lane']
    uS = menu_realized5(Y, sw, res5)[a_lane, jS]
    if d >= 0:
        Yd, swd = G['menus'][d]
        sD, jD = menu_scores(Yd, swd, pri, G['chunk'])
        uD = menu_realized5(Yd, swd, res5)[a_lane, jD]
    else:
        sD = np.full(LANES, np.nan)
        jD = np.full(LANES, -1, dtype=np.int64)
        uD = np.full(LANES, np.nan)
    return k, (sS, jS, uS), (sD, jD, uD)


def pass2(menus, donor, BASEB, R_of, fold, r_idx, workers, chunk):
    global _P2
    a_lane = np.array([a for a, _ in AB for _ in LAMS], dtype=np.int64)
    _P2 = {'menus': menus, 'donor': donor, 'BASEB': BASEB, 'R_of': R_of, 'fold': fold, 'chunk': int(chunk), 'a_lane': a_lane}
    n = len(fold)
    SS = {nm: (np.full((LANES, n), np.nan), np.full((LANES, n), -1, dtype=np.int64), np.full((LANES, n), np.nan))
          for nm in ('S', 'donor')}

    def put(res):
        k, s_, d_ = res
        for nm, v in (('S', s_), ('donor', d_)):
            for t in range(3):
                SS[nm][t][:, k] = v[t]
    ks = [int(k) for k in r_idx]
    if workers > 1:
        import multiprocessing as mp
        with mp.get_context('fork').Pool(int(workers)) as pool:
            for res in pool.imap(_p2_one, ks, chunksize=4):
                put(res)
    else:
        for k in ks:
            put(_p2_one(k))
    _P2 = None
    return SS


# ------------------------------------------------------------------------------------------------ the computation
class Ref:
    def __init__(self, cfg, emit=None, log=None):
        self.cfg = cfg
        self.emit = emit or (lambda name, meta, arrays=None: None)
        self.log = log or (lambda m: None)
        self.timing = {}
        self.counts = {}

    # ---------------------------------------------------------------- cache census (section 1, 2)
    def census(self):
        t0 = time.time()
        cfg = self.cfg
        root = cfg['cache_root']
        idx = confined(root, 'WINDOWS.jsonl')
        ident = authenticate(idx, cfg['cache_index_sha256'])
        with open(idx, encoding='utf-8') as f:
            rows = [json.loads(line) for line in f if line.strip()]
        pinned(idx, ident)
        ids = [r['scenario_id'] for r in rows]
        sidx = [int(r['superset_index']) for r in rows]
        if len(set(ids)) != len(ids) or len(set(sidx)) != len(sidx):
            raise RefError('cache source keys are not unique')
        order = sorted(range(len(rows)), key=lambda i: sidx[i])
        rows = [rows[i] for i in order]
        ids = [r['scenario_id'] for r in rows]
        sidx = np.array([int(r['superset_index']) for r in rows], dtype=np.int64)
        n_all = len(rows)
        lex = sorted(range(n_all), key=lambda i: ids[i].encode('utf-8'))
        lex_pos = np.empty(n_all, dtype=np.int64)
        lex_pos[np.array(lex, dtype=np.int64)] = np.arange(n_all)
        fold = np.array([fold_of(w) for w in ids], dtype=np.int64)
        N = np.zeros(n_all, dtype=np.int64)
        L = np.zeros(n_all, dtype=np.int64)
        v0 = np.full(n_all, np.nan)
        cv_ok = np.zeros(n_all, dtype=bool)
        reason = [''] * n_all
        futures = {}
        ctx = {}
        ego = np.zeros((n_all, 2))
        ident_cache = {}
        bad_mask = 0
        for i, r in enumerate(rows):
            mp_ = confined(root, r['meta_file'])
            ap = confined(root, r['npz_file'])
            im = authenticate(mp_, r['meta_sha256'])
            ia = authenticate(ap, r['npz_sha256'])
            ident_cache[i] = (im, ia)
            with open(mp_, encoding='utf-8') as f:
                meta = json.load(f)
            pinned(mp_, im)
            arr = load_npz(ap, {'s0_obj_trajs': ('<f4', (15, 21, 39)), 's0_obj_trajs_mask': ('|b1', (15, 21))})
            pinned(ap, ia)
            if not (meta['window_id'] == r['window_id'] == meta['scenario_id'] == r['scenario_id']
                    and int(meta['superset_index']) == int(r['superset_index']) and meta['future_zero'] is True):
                raise RefError('cache identity / history-only marker differs at stored index %d' % int(sidx[i]))
            n_w, l_w = int(meta['N_w']), int(meta['L_w'])
            q = min(n_w, K14)
            occupied = sum(1 for x in meta['slot_ids'] if x is not None) - 1
            if (l_w != max(n_w - K14, 0) or len(meta['cand_ids']) != l_w or int(meta['n_occ']) != q or occupied != q
                    or int(r['native']) != 1 or int(r['deletion']) != q or int(r['replacement']) != K14 * l_w
                    or int(r['order']) != q):
                raise RefError('inventory counts disagree at stored index %d' % int(sidx[i]))
            T = arr['s0_obj_trajs']
            M = arr['s0_obj_trajs_mask'].astype(bool)
            if any(not M[s].any() for s in range(1, q + 1)) or any(M[s].any() for s in range(q + 1, K14 + 1)):
                bad_mask += 1
            N[i], L[i] = n_w, l_w
            v0[i] = anchor_speed(T, M)
            if not bool(M[0][ANCHOR]):
                raise RefError('ego anchor invalid at stored index %d' % int(sidx[i]))
            ego[i] = ego_history(T, M)
            y = stand_in_future(T[0, :, :2], M[0], int(sidx[i]))
            if y is None:
                reason[i] = 'fewer_than_two_valid_ego_frames'
            else:
                cv_ok[i] = True
                futures[i] = y
            if l_w >= 1:
                ctx[i] = context18(T, M)
        if bad_mask:
            raise RefError('incompatible slot masks in %d cache rows' % bad_mask)
        offsets = np.concatenate(([0], np.cumsum(K14 * L[:-1]))).astype(np.int64)
        final = np.flatnonzero(cv_ok)                     # stored-index order (rows already sorted)
        self.pop = {'ids': ids, 'sidx': sidx, 'lex_pos': lex_pos, 'fold': fold, 'N': N, 'L': L, 'v0': v0,
                    'tier': tier_vec(np.where(np.isfinite(v0), v0, 0.0)), 'R': L >= 1, 'cv_ok': cv_ok, 'reason': reason,
                    'offsets': offsets, 'final_pos': final, 'rows': rows, 'ego': ego}
        self.futures = futures
        self.ctx = ctx
        n = len(final)
        self.dev = {'n': n, 'pos': final, 'ids': [ids[i] for i in final], 'fold': fold[final], 'v0': v0[final],
                    'L': L[final], 'N': N[final], 'repl': L[final] >= 1, 'sidx': sidx[final]}
        self.dev['tier'] = tier_vec(self.dev['v0'])
        self.timing['census'] = round(time.time() - t0, 1)
        self.counts.update(cache_rows=n_all, final=n, replaceable=int(self.dev['repl'].sum()), cv_excluded=int(n_all - n),
                           fold_counts=np.bincount(self.dev['fold'], minlength=5).tolist(),
                           actions_per_seed_main_plus_order=int(np.sum(1 + 2 * np.minimum(N, K14) + K14 * L)),
                           order_controls=int(np.sum(np.minimum(N, K14))))
        return self

    # ---------------------------------------------------------------- donors and the fixed sample (section 2.4, 4)
    def donors_and_sample(self):
        d = self.dev
        first, second, pool = donors_ranked(d['tier'], d['v0'], d['ids'], d['repl'])
        self.donor, self.donor2, self.pool = first, second, pool
        dig = [hashlib.sha256(w.encode('utf-8')).digest() for w in d['ids']]
        cells = {}
        for f in range(N_FOLDS):
            for t in range(3):
                mem = [k for k in range(d['n']) if d['fold'][k] == f and d['tier'][k] == t]
                rr = sorted([k for k in mem if d['repl'][k]], key=lambda k: (dig[k], d['ids'][k].encode('utf-8')))
                nn = sorted([k for k in mem if not d['repl'][k]], key=lambda k: (dig[k], d['ids'][k].encode('utf-8')))
                cells[(f, t)] = {'R_all': len(rr), 'nonR_all': len(nn), 'R': rr[:2], 'nonR': nn[:1]}
        sample = []
        for (f, t), c in sorted(cells.items()):
            for rank, k in enumerate(c['R']):
                sample.append({'scenario_id': d['ids'][k], 'k': int(k), 'cell': [f, t], 'kind': 'R', 'rank': rank})
            for rank, k in enumerate(c['nonR']):
                sample.append({'scenario_id': d['ids'][k], 'k': int(k), 'cell': [f, t], 'kind': 'nonR', 'rank': rank})
        total = sorted([s for s in sample], key=lambda s: (dig[s['k']], s['scenario_id'].encode('utf-8')))
        self.sample = {'cells': {'%d|%d' % ft: {kk: (vv if not isinstance(vv, list) else [d['ids'][x] for x in vv])
                                                for kk, vv in c.items()} for ft, c in cells.items()},
                       'members': sample, 'total_order': [s['scenario_id'] for s in total]}
        R_s = [s for s in total if s['kind'] == 'R']
        own14 = int(sum(K14 * int(d['L'][s['k']]) for s in R_s))
        donor14 = int(sum(K14 * int(d['L'][int(first[s['k']])]) for s in R_s if first[s['k']] >= 0))
        self.sample['cost'] = {'sampled_R': len(R_s), 'own_menus': len(R_s), 'own_swap_rows_14L': own14,
                               'donor_menus': sum(1 for s in R_s if first[s['k']] >= 0), 'donor_swap_rows_14L': donor14}
        two = [s for s in R_s if pool[s['k']] >= 2]
        self.sample['fault_targets'] = {'final_set': R_s[0]['scenario_id'] if R_s else None,
                                        'donor_routing': two[0]['scenario_id'] if two else None}
        blob = json.dumps(self.sample, sort_keys=True, ensure_ascii=False).encode('utf-8')
        self.sample['sha256'] = hashlib.sha256(blob).hexdigest()
        return self

    # ---------------------------------------------------------------- one seed (sections 1, 3, 4)
    def seed(self, seed):
        cfg = self.cfg
        d = self.dev
        n, rows = d['n'], self.pop['rows']
        T0 = time.time()
        sc = cfg['seeds'][str(seed)]
        root = sc['ledger_root']
        hp, ip_ = confined(root, 'HEADER.json'), confined(root, 'INDEX.json')
        ih = authenticate(hp, sc['header_sha256'])
        ii = authenticate(ip_, sc['index_sha256'])
        with open(hp, encoding='utf-8') as f:
            H = json.load(f)
        with open(ip_, encoding='utf-8') as f:
            I = json.load(f)
        pinned(hp, ih)
        pinned(ip_, ii)
        ck = H['checkpoint']
        att = sc['attestation']
        if not (H['seed'] == seed and H['store'] == 'xy30' and H['cache_index_sha256'] == cfg['cache_index_sha256']
                and H['tools_sha256'] == cfg['tools_sha256'] and ck['sha256'] == att['checkpoint_sha256']
                and ck['lineage_sha256'] == att['lineage_sha256'] and int(ck['epoch']) == int(att['epoch'])
                and ck['path'] == att['path'] and os.path.basename(ck['path']) == att['basename']):
            raise RefError('ledger HEADER provenance differs for seed %d' % seed)
        I = sorted(I, key=lambda r: int(r['superset_index']))
        if [(r['scenario_id'], int(r['superset_index'])) for r in I] != list(zip(self.pop['ids'], self.pop['sidx'].tolist())):
            raise RefError('ledger index and cache census differ for seed %d' % seed)
        Y0 = np.empty((n, 30, 2))
        menus, M6, k0 = {}, {}, {}
        s0sum = np.full((n, 15), np.nan)
        shard_sha = []
        menu_digest = {}
        n_act = 0
        for k in range(n):
            p = int(d['pos'][k])
            r = I[p]
            q = min(int(self.pop['N'][p]), K14)
            Lw = int(self.pop['L'][p])
            A = 1 + q + K14 * Lw
            if int(r['actions']) != A + q:
                raise RefError('index action count differs at stored index %d' % int(d['sidx'][k]))
            path = confined(root, r['file'])
            idn = authenticate(path, r['sha256'])
            arr = load_npz(path, {'traj': ('<f4', (A, 6, 30, 2)), 'probs': ('<f4', (A, 6)), 'top1': ('<i2', (A,)),
                                  'a_type': ('|i1', (A,)), 'o_slot': ('<i2', (A,)), 'i_index': ('<i4', (A,)),
                                  'full_s0': ('<f4', (6, 60, 5)), 'order_traj': ('<f4', (q, 6, 30, 2)),
                                  'order_probs': ('<f4', (q, 6)), 'order_top1': ('<i2', (q,))})
            pinned(path, idn)
            shard_sha.append(r['sha256'])
            trip = np.column_stack([arr['a_type'].astype(np.int64), arr['o_slot'].astype(np.int64), arr['i_index'].astype(np.int64)])
            if not np.array_equal(trip, expected_triples(q, Lw)):
                raise RefError('action triples differ at stored index %d' % int(d['sidx'][k]))
            for nm in ('traj', 'probs'):
                if not np.isfinite(arr[nm]).all():
                    raise RefError('nonfinite %s at stored index %d' % (nm, int(d['sidx'][k])))
            Y, kk = top1_axis(arr['traj'], arr['probs'])
            if not np.array_equal(kk, arr['top1']):
                raise RefError('first probability argmax differs from stored top1 at stored index %d' % int(d['sidx'][k]))
            if arr['traj'][0].tobytes() != np.ascontiguousarray(arr['full_s0'][:, :30, :2]).tobytes():
                raise RefError('S0 xy30 differs from full_s0 at stored index %d' % int(d['sidx'][k]))
            Y0[k] = Y[0]
            if d['repl'][k]:
                sw = arr['a_type'] == 2
                menus[k] = (Y, sw)
                menu_digest[k] = canon(Y)
                M6[k] = np.asarray(arr['traj'][0])[:, :30, :2].astype(np.float64)
                k0[k] = int(kk[0])
                s0sum[k] = s0_summary15(arr['traj'][0], arr['probs'][0])
                n_act += len(Y)
        t_ledger = time.time() - T0
        repl = d['repl']
        r_idx = np.flatnonzero(repl)
        n_rep = len(r_idx)
        pos_r = np.full(n, -1, dtype=np.int64)
        pos_r[r_idx] = np.arange(n_rep)
        y = np.stack([self.futures[int(p)] for p in d['pos']])
        E = Y0 - y
        s0_ade = ade_mm(Y0, y)
        ctx = np.stack([self.ctx[int(d['pos'][k])] for k in r_idx])
        counts = np.array([[int(d['N'][k]) / 100.0, int(d['L'][k]) / 100.0, float(d['v0'][k])] for k in r_idx])
        F0 = np.column_stack((ctx, counts, s0sum[r_idx]))
        if not np.isfinite(F0).all():
            raise RefError('nonfinite F0 for seed %d' % seed)
        X = np.full((n, 36), np.nan)
        X[r_idx] = F0
        fold, v0 = d['fold'], d['v0']
        keys = all_keys()
        allowed = {K: ~np.isin(fold, sorted(K)) for K in keys}
        elig = {K: repl & allowed[K] for K in keys}
        T1 = time.time()
        tables = cmed_tables(E, v0, elig, strict=True)
        R_of = {}
        for K in keys:
            if len(K) <= 2:
                R_of[K] = np.stack([E[k] - tables[K | {int(fold[k])}]['values'][k] for k in range(n)])
        Rout = np.stack([R_of[frozenset({int(fold[k])})][k] for k in range(n)])
        Etil = np.stack([tables[frozenset({int(fold[k])})]['values'][k] for k in range(n)])
        Gc = realized(E, Etil)
        ext = standin_table(v0, E)
        ext_gain = realized(E, ext['correction'])
        t_tables = time.time() - T1
        # ---- ridge, BASEB
        T2 = time.time()
        fits = {}

        def fit(K, al):
            if (K, al) not in fits:
                m = allowed[K] & repl
                fits[(K, al)] = (RidgeRef(X[m], R_of[K][m].reshape(-1, 60), al), canon(m))
            return fits[(K, al)][0]
        BASEB = {al: {a: np.zeros((n, 30, 2)) for a in range(N_FOLDS)} for al in ALPHAS}
        for a in range(N_FOLDS):
            for al in ALPHAS:
                for g in range(N_FOLDS):
                    rows_g = np.flatnonzero((fold == g) & repl)
                    if len(rows_g) == 0:
                        continue
                    K = frozenset({a}) if g == a else mkey(a, g)
                    BASEB[al][a][rows_g] = fit(K, al).predict(X[rows_g]).reshape(-1, 30, 2)
        t_ridge = time.time() - T2
        # ---- N4 projection at the fixed probe (a = 0, alpha = 10), every R
        n4 = np.stack([n4_projection(BASEB[10.0][0][k], M6[int(k)], k0[int(k)]) for k in r_idx])
        # ---- pass 2: every R, all 200 lanes, own and donor menus (scoring before realisation)
        T3 = time.time()
        SS = pass2(menus, self.donor, BASEB, R_of, fold, r_idx, int(cfg['workers']), int(cfg['chunk']))
        t_pass2 = time.time() - T3
        lane = {(a, al, li): (a * len(ALPHAS) + ai) * len(LAMS) + li for a in range(N_FOLDS)
                for ai, al in enumerate(ALPHAS) for li in range(len(LAMS))}
        out = {'seed': seed, 'n': n, 'r_idx': r_idx, 'Y0': Y0, 'y': y, 'E': E, 'S0_ADE': s0_ade, 'X': X, 'F0': F0,
               'tables': tables, 'R_of': R_of, 'Rout': Rout, 'Gc': Gc, 'ext': ext, 'ext_gain': ext_gain, 'BASEB': BASEB,
               'fits_mask_digest': {(key_name(K), al): v[1] for (K, al), v in fits.items()}, 'N4_probe': n4, 'SS': SS,
               'menu_digest': menu_digest, 'shard_sha': shard_sha, 'n_actions_kept': n_act, 'lane': lane,
               'M6k0_digest': {int(k): canon(M6[int(k)]) + ':%d' % k0[int(k)] for k in r_idx}}
        del menus
        # ---- S and S_donor (independent selection on the reference's own full lanes)
        T4 = time.time()
        Sarm = {}
        for nm in ('S', 'donor'):
            act = np.zeros(n, dtype=bool)
            inc = np.zeros(n)
            jch = np.full(n, -1, dtype=np.int64)
            sels, cand_tab = [], {}
            for a in range(N_FOLDS):
                keep = ~np.isin(fold, [a])
                tr = r_idx[fold[r_idx] != a]
                te = r_idx[fold[r_idx] == a]
                cands = []
                for ai, al in enumerate(ALPHAS):
                    for li, lam in enumerate(LAMS):
                        L_ = lane[(a, al, li)]
                        s_, u_ = SS[nm][0][L_], SS[nm][2][L_]
                        for c in p6_rows(s_[tr], u_[tr], tr, keep, n):
                            c['lam'] = lam
                            c['alpha'] = al
                            cands.append(c)
                ch = choose_S(cands)
                L_ = lane[(a, ch['alpha'], LAMS.index(ch['lam']))]
                s_, j_, u_ = SS[nm][0][L_], SS[nm][1][L_], SS[nm][2][L_]
                on = te[np.isfinite(s_[te]) & (s_[te] > ch['tau'])]
                act[on] = True
                inc[on] = u_[on]
                jch[on] = j_[on]
                sels.append({'outer_fold': a, 'chosen': dict(ch)})
                cand_tab[a] = cands
            tot = Gc.copy()
            tot[act] = tot[act] + inc[act]
            Sarm[nm] = {'act': act, 'inc': np.where(act, inc, 0.0), 'tot': tot, 'j': jch, 'per_fold': sels, 'cands': cand_tab}
        out['S'] = Sarm
        t_S = time.time() - T4
        # ---- N6 (full grids and choice from scratch), N6-1se, M1, M2
        T5 = time.time()
        strata10 = {K: tables[K]['strata10'] for K in keys if len(K) <= 2}
        n6fit, n6info = {}, {}
        for K in keys:
            if len(K) <= 2:
                n6fit[K], n6info[K] = n6_layers(R_of[K][elig[K]], strata10[K][elig[K]])
        degenerate = [(key_name(K), k) for K in n6info for k, v in n6info[K].items() if v['degenerate']]
        if degenerate:
            raise RefError('N6 degenerate leading singular vector at key %s layer %d' % degenerate[0])
        fields = {}
        for a in range(N_FOLDS):
            for al in ALPHAS:
                rh = BASEB[al][a][r_idx]
                V = np.zeros((n_rep, 30, 2))
                mk = np.zeros(n_rep)
                has = np.zeros(n_rep, dtype=bool)
                for g in range(N_FOLDS):
                    K = mkey(a, g)
                    m = np.flatnonzero(fold[r_idx] == g)
                    st = strata10[K][r_idx[m]]
                    for j, lay in zip(m, st.tolist()):
                        if int(lay) in n6fit[K]:
                            V[j], mk[j] = n6fit[K][int(lay)]
                            has[j] = True
                fields[(a, al)] = {'V': V, 'mk': mk, 'has': has, 'ip': np.einsum('mtc,mtc->m', rh, V)}
        inc6 = np.zeros(n)
        act6 = np.zeros(n, dtype=bool)
        c6_out = np.zeros((n, 30, 2))
        n6 = {}
        n6_cands = {}
        for a in range(N_FOLDS):
            keep = ~np.isin(fold, [a])
            tr = np.flatnonzero((fold != a) & repl)
            te = np.flatnonzero((fold == a) & repl)
            Rtr = np.stack([R_of[mkey(a, fold[k])][k] for k in tr])
            ptr, pte = pos_r[tr], pos_r[te]
            cands = []
            for al in ALPHAS:
                F = fields[(a, al)]
                for kap in KAPPAS:
                    c, aip, ok = n6_correction(F['ip'][ptr], F['V'][ptr], F['mk'][ptr], F['has'][ptr], kap)
                    sc_ = with_nan(aip, ok)
                    for cd in p6_rows(sc_, realized(Rtr, c), tr, keep, n):
                        cd['alpha'] = al
                        cd['p'] = kap
                        cands.append(cd)
            ch = choose_N6(cands)
            F = fields[(a, ch['alpha'])]
            c, aip, ok = n6_correction(F['ip'][pte], F['V'][pte], F['mk'][pte], F['has'][pte], ch['p'])
            sc_te = with_nan(aip, ok)
            gi, ga = gate(realized(Rout[te], c), sc_te, ch['tau'])
            inc6[te], act6[te] = gi, ga
            c6_out[te] = np.where(ga[:, None, None], c, 0.0)
            rows12 = [cd for cd in cands if cd['alpha'] == ch['alpha'] and cd['p'] == ch['p']]
            n6[a] = {'ch': ch, 'rows': rows12, 'tr': tr, 'te': te, 'Rtr': Rtr, 'ptr': ptr, 'pte': pte, 'keep': keep, 'c': c,
                     'sc': sc_te, 'forced_off_outer': int(np.sum(~np.isfinite(sc_te)))}
            n6_cands[a] = cands
        out['N6'] = {'inc': inc6, 'act': act6, 'tot': Gc + inc6, 'per_fold': [{'outer_fold': a, 'chosen': dict(n6[a]['ch'])}
                                                                               for a in range(N_FOLDS)],
                     'cands': n6_cands, 'fields': fields, 'fit_info': {key_name(K): v for K, v in n6info.items()},
                     'fit': {key_name(K): v for K, v in n6fit.items()}, 'forced_off_outer': sum(n6[a]['forced_off_outer'] for a in n6)}
        inc1 = np.zeros(n)
        act1 = np.zeros(n, dtype=bool)
        sel1 = []
        for a in range(N_FOLDS):
            x = n6[a]
            ch = x['ch']
            F = fields[(a, ch['alpha'])]
            ci, aipi, oki = n6_correction(F['ip'][x['ptr']], F['V'][x['ptr']], F['mk'][x['ptr']], F['has'][x['ptr']], ch['p'])
            gii, _ = gate(realized(x['Rtr'], ci), with_nan(aipi, oki), ch['tau'])
            z = np.zeros(n)
            z[x['tr']] = gii
            zu = np.asarray(z, dtype=np.float64)[np.asarray(x['keep'], dtype=bool)]
            D = int(len(zu))
            if D < 2:
                raise RefError('N6-1se: fewer than two units at outer fold %d' % a)
            se = float(np.std(zu, ddof=1) / math.sqrt(D))
            if len(x['rows']) != 12:
                raise RefError('N6-1se: %d rows at the selected (alpha, kappa)' % len(x['rows']))
            ch1 = choose_1se(x['rows'], ch['U'], se)
            gi1, ga1 = gate(realized(Rout[x['te']], x['c']), x['sc'], ch1['tau'])
            inc1[x['te']], act1[x['te']] = gi1, ga1
            o = dict(ch1)
            o.update({'U_star': ch['U'], 'tau_star': ch['tau'], 'SE': se, 'D_units': D,
                      'agg_z_equals_U_star': bool(float(zu.mean()) == ch['U'])})
            sel1.append({'outer_fold': a, 'chosen': o, 'z': z})
        out['N6-1se'] = {'inc': inc1, 'act': act1, 'tot': Gc + inc1, 'per_fold': sel1}
        incM1 = np.zeros(n)
        actM1 = np.zeros(n, dtype=bool)
        incM2 = np.zeros(n)
        actM2 = np.zeros(n, dtype=bool)
        m2_ops = {}
        n_g0, n_nod = 0, 0
        for a in range(N_FOLDS):
            ch = n6[a]['ch']
            te = np.flatnonzero((fold == a) & repl)
            pte = pos_r[te]
            F = fields[(a, ch['alpha'])]
            rh = BASEB[ch['alpha']][a][te]
            on6 = act6[te]
            g_ = mag_mm(rh)
            use = on6 & (g_ > 0)
            n_g0 += int(np.sum(on6 & ~(g_ > 0)))
            cM1 = np.where(use[:, None, None], (ch['p'] * (F['mk'][pte] / np.where(use, g_, 1.0)))[:, None, None] * rh, c6_out[te])
            cM1 = np.where(on6[:, None, None], cM1, 0.0)
            incM1[te] = np.where(on6, realized(Rout[te], cM1), 0.0)
            actM1[te] = on6
            dte = self.donor[te]
            hasd = dte >= 0
            n_nod += int(np.sum(~hasd))
            rhd = np.zeros((len(te), 30, 2))
            rhd[hasd] = BASEB[ch['alpha']][a][dte[hasd]]
            ip2 = np.einsum('mtc,mtc->m', rhd, F['V'][pte])
            c2, aip2, ok2 = n6_correction(ip2, F['V'][pte], F['mk'][pte], F['has'][pte] & hasd, ch['p'])
            gi2, ga2 = gate(realized(Rout[te], c2), with_nan(aip2, ok2), ch['tau'])
            incM2[te], actM2[te] = gi2, ga2
            m2_ops[a] = {'te': te, 'dte': dte, 'ip2': ip2, 'aip2': aip2, 'ok2': ok2, 'gi2': gi2, 'ga2': ga2,
                         'donor_fold': np.where(hasd, fold[np.where(hasd, dte, 0)], -1)}
        out['M1'] = {'inc': incM1, 'act': actM1, 'tot': Gc + incM1, 'g0_kept_c6': n_g0}
        out['M2'] = {'inc': incM2, 'act': actM2, 'tot': Gc + incM2, 'no_donor': n_nod, 'ops': m2_ops}
        t_N6 = time.time() - T5
        out['timing'] = {'ledger': round(t_ledger, 1), 'tables': round(t_tables, 1), 'ridge': round(t_ridge, 1),
                         'pass2': round(t_pass2, 1), 'S': round(t_S, 1), 'N6_M': round(t_N6, 1)}
        Lr = d['L'][r_idx]
        don = self.donor[r_idx]
        out['cost'] = {'own_menus': int(n_rep), 'own_swap_rows_14L': int(np.sum(K14 * Lr)), 'own_full_axis_rows': int(n_act),
                       'donor_menus': int(np.sum(don >= 0)),
                       'donor_swap_rows_14L': int(sum(K14 * int(d['L'][int(x)]) for x in don if x >= 0)),
                       'lanes_per_menu': LANES, 'chunk_shapes': [min(int(cfg['chunk']), LANES - c) for c in range(0, LANES, int(cfg['chunk']))],
                       'realization_batches_per_menu': 1, 'residuals_per_realization_batch': N_FOLDS}
        out['minimum_support'] = self.min_support(tables, ext, n6info, Sarm, n6_cands)
        return out

    @staticmethod
    def min_support(tables, ext, n6info, Sarm, n6_cands):
        """Smallest number of distinct contributing units among the distribution summaries this seed computed."""
        sup = {'cmed_layer_min': min(min(list(t['count10'].values()) + list(t['count3'].values())) for t in tables.values()),
               'standin_layer_min': min(ext['counts']),
               'n6_layer_min': min(v['count'] for d_ in n6info.values() for v in d_.values()),
               'p6_support_min': min(c['S_size'] for arm in Sarm.values() for cs in arm['cands'].values() for c in cs)}
        sup['p6_support_min'] = min(sup['p6_support_min'], min(c['S_size'] for cs in n6_cands.values() for c in cs))
        return sup


# ------------------------------------------------------------------------------------------------ streaming
class Wire:
    def __init__(self, fd):
        self.f = os.fdopen(fd, 'wb', buffering=1 << 20)
        self.h = hashlib.sha256()
        self.frames = 0

    def send(self, name, meta, arrays=None):
        arrays = arrays or {}
        desc, views = [], []
        for k, a in arrays.items():
            a = np.ascontiguousarray(a)
            if a.dtype.byteorder == '>':
                a = a.astype(a.dtype.newbyteorder('<'))
            desc.append({'k': k, 'dtype': a.dtype.str, 'shape': list(a.shape), 'n': int(a.nbytes)})
            views.append(memoryview(a).cast('B') if a.nbytes else b'')
        head = json.dumps({'name': name, 'meta': meta, 'arrays': desc}, sort_keys=True, ensure_ascii=False).encode('utf-8')
        pre = len(head).to_bytes(8, 'little')
        for part in [pre, head] + views:
            self.f.write(part)
            self.h.update(part)
        self.frames += 1

    def close(self, extra):
        self.f.flush()
        seal = self.h.hexdigest()
        head = json.dumps({'name': 'SEAL', 'meta': dict(extra, frames=self.frames, stream_sha256=seal), 'arrays': []},
                          sort_keys=True).encode('utf-8')
        self.f.write(len(head).to_bytes(8, 'little'))
        self.f.write(head)
        self.f.flush()
        self.f.close()
        return seal


def jsonable(x):
    if isinstance(x, dict):
        return {(k if isinstance(k, str) else str(k)): jsonable(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [jsonable(v) for v in x]
    if isinstance(x, (np.integer,)):
        return int(x)
    if isinstance(x, (np.floating,)):
        return float(x)
    if isinstance(x, np.bool_):
        return bool(x)
    if isinstance(x, frozenset):
        return key_name(x)
    return x


def stream_seed(w, R, out):
    s = out['seed']
    w.send('seed_head', {'seed': s, 'n': out['n'], 'timing': out['timing'], 'n_actions_kept': out['n_actions_kept'],
                         'cost': out['cost'],
                         'minimum_support': out['minimum_support'], 'shard_sha': out['shard_sha'],
                         'menu_digest': {str(k): v for k, v in out['menu_digest'].items()},
                         'M6k0_digest': {str(k): v for k, v in out['M6k0_digest'].items()},
                         'fits_mask_digest': {'%s|%r' % k: v for k, v in out['fits_mask_digest'].items()}},
           {'r_idx': out['r_idx'], 'Y0': out['Y0'], 'y': out['y'], 'E': out['E'], 'S0_ADE': out['S0_ADE'], 'X': out['X'],
            'Rout': out['Rout'], 'Gc': out['Gc'], 'ext_gain': out['ext_gain'], 'N4_probe': out['N4_probe']})
    for K, t in out['tables'].items():
        w.send('table', {'seed': s, 'key': key_name(K), 'cuts': t['cuts'].tolist(), 'count10': t['count10'], 'count3': t['count3'],
                         'n_train': t['n_train']}, {'values': t['values'], 'strata10': t['strata10'], 'fallback': t['fallback']})
    for K, v in out['R_of'].items():
        w.send('R_of', {'seed': s, 'key': key_name(K)}, {'R': v})
    e = out['ext']
    w.send('ext', {'seed': s, 'cuts': e['cuts'].tolist(), 'counts': e['counts']},
           {'values': e['values'], 'layers': e['layers'], 'active': e['active'], 'correction': e['correction']})
    for al, d in out['BASEB'].items():
        for a, arr in d.items():
            w.send('BASEB', {'seed': s, 'alpha': al, 'a': a}, {'P': arr})
    for nm, (sc, jj, uu) in out['SS'].items():
        w.send('SS', {'seed': s, 'arm': nm}, {'score': sc, 'j': jj, 'real': uu})
    for nm, d in out['S'].items():
        w.send('S_arm', {'seed': s, 'arm': nm, 'per_fold': jsonable(d['per_fold']),
                         'cands': {str(a): jsonable(c) for a, c in d['cands'].items()}},
               {'act': d['act'], 'inc': d['inc'], 'tot': d['tot'], 'j': d['j']})
    n6 = out['N6']
    w.send('N6', {'seed': s, 'per_fold': jsonable(n6['per_fold']), 'cands': {str(a): jsonable(c) for a, c in n6['cands'].items()},
                  'fit_info': jsonable(n6['fit_info']), 'forced_off_outer': n6['forced_off_outer']},
           {'inc': n6['inc'], 'act': n6['act'], 'tot': n6['tot']})
    for kn, fit in n6['fit'].items():
        layers = sorted(fit)
        w.send('N6_fit', {'seed': s, 'key': kn, 'layers': layers, 'm': [fit[k][1] for k in layers]},
               {'V': np.stack([fit[k][0] for k in layers]) if layers else np.zeros((0, 30, 2))})
    for (a, al), F in n6['fields'].items():
        w.send('N6_field', {'seed': s, 'a': a, 'alpha': al}, F)
    x = out['N6-1se']
    w.send('N6-1se', {'seed': s, 'per_fold': jsonable([{k: v for k, v in p.items() if k != 'z'} for p in x['per_fold']])},
           dict({'inc': x['inc'], 'act': x['act'], 'tot': x['tot']}, **{'z%d' % p['outer_fold']: p['z'] for p in x['per_fold']}))
    for nm in ('M1', 'M2'):
        x = out[nm]
        meta = {'seed': s, 'g0_kept_c6': x.get('g0_kept_c6'), 'no_donor': x.get('no_donor')}
        arrays = {'inc': x['inc'], 'act': x['act'], 'tot': x['tot']}
        if nm == 'M2':
            for a, o in x['ops'].items():
                for kk, vv in o.items():
                    arrays['%s_%d' % (kk, a)] = vv
        w.send(nm, meta, arrays)
    w.send('seed_done', {'seed': s})


def main(argv):
    try:
        import cl307_cov
        cl307_cov.start('reference', os.environ.get('HOME', '/tmp'))
    except ImportError:
        pass
    cfg_path, fd = argv[1], int(argv[2])
    with open(cfg_path, encoding='utf-8') as f:
        cfg = json.load(f)
    hard = ENV.harden()
    w = Wire(fd)
    man = ENV.manifest('reference')
    man['hardening'] = hard
    w.send('manifest', man)
    t0 = time.time()
    R = Ref(cfg).census().donors_and_sample()
    pop = R.pop
    w.send('population', {'ids': pop['ids'], 'reason': pop['reason'], 'counts': R.counts, 'timing': R.timing,
                          'future_digest': {pop['ids'][i]: canon(y) for i, y in R.futures.items()}},
           {'sidx': pop['sidx'], 'lex_pos': pop['lex_pos'], 'fold': pop['fold'], 'N': pop['N'], 'L': pop['L'], 'v0': pop['v0'],
            'tier': pop['tier'], 'R': pop['R'], 'cv_ok': pop['cv_ok'], 'offsets': pop['offsets'], 'final_pos': pop['final_pos'],
            'ego': pop['ego'], 'future': np.stack([R.futures[i] for i in sorted(R.futures)]) if R.futures else np.zeros((0, 30, 2)),
            'future_pos': np.array(sorted(R.futures), dtype=np.int64),
            'ctx_pos': np.array(sorted(R.ctx), dtype=np.int64),
            'ctx': np.stack([R.ctx[i] for i in sorted(R.ctx)]) if R.ctx else np.zeros((0, 18))})
    w.send('donors', {}, {'first': R.donor, 'second': R.donor2, 'pool': R.pool})
    w.send('sample', jsonable(R.sample))
    for s in cfg['seed_order']:
        out = R.seed(int(s))
        stream_seed(w, R, out)
        del out
    seal = w.close({'elapsed_s': round(time.time() - t0, 1)})
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv))
    except RefError as e:
        sys.stderr.write('CL307-REF-STOP %s\n' % str(e)[:300])
        sys.exit(3)
    except Exception as e:           # never print values: type and location only
        tb = e.__traceback__
        while tb is not None and tb.tb_next is not None:
            tb = tb.tb_next
        sys.stderr.write('CL307-REF-FAIL %s at line %s\n' % (type(e).__name__, tb.tb_lineno if tb else '?'))
        sys.exit(4)
