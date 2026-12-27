"""Geometry null model, the shared computation (research 11, 2026-12-26).

Order: main board (2) note NOTE_TO_COORDINATOR_SEC2_AND_BATCH2_SUPP_20261225.md (470048123279...), section 3, added
item 1: "只靠响应几何和误差幅度、误差方向随机，事后上界有多大".  The note asks that this program be fixed (digest recorded and
reported) as soon as it is final and then used unchanged, also on cells whose labels are not yet open; it has no fitted
parameter.  This file opens nothing and takes no path: a model's reader passes, per window and seed, the stored native
error r (mm), the registered Top-1 trajectories of S0 and of the window's replacement actions over the 30 scored frames
(metres, float64, the ledger's order), and optionally the stored Top-1 errors of those actions (mm) for the actual bound.

Definitions
  frames      t = 1..30 (the 30 scored frames, in order).
  shapes      s(t), each with mean exactly 1 over the 30 frames:
                linear   t / 15.5                      (primary; the note: "线性增长（均值为 1）")
                constant 1
                square   t^2 / (31 * 61 / 6)
  angles      phi_k = 2 pi k / 72, k = 0..71; u_k = (cos phi_k, sin phi_k).
  displacement of replacement a: d_a(t) = 1000 (T_a(t) - T_S0(t)) in mm (ledgers store metres).
  null value of a set M of replacements, for one shape:
                V(M) = (1/72) sum_k max(0, max_{a in M} [ r - (1/30) sum_t || r s(t) u_k + d_a(t) || ])
              (native error vector r s(t) u_k has mean norm r; replacing the input moves the output by d_a).
  menus       all      every replacement of the window (the menu of the registered hindsight bound H)
              maxdisp  the replacement whose Top-1 is farthest from S0's (distance below), first in ledger order on ties
                       (the note's "位移最大的一步")
              rep8     the replacements among the first 8 greedy representatives of the menu S0 + replacements; greedy
                       as deep_02.py (batch 1): start at S0, then repeatedly add the non-representative farthest from
                       the representatives (first in ledger order on ties).  S0 counts as the first representative, so
                       rep8 holds 7 replacements (all of them if the window has fewer); maxdisp is always in rep8.
  distance    1000 x mean over the 30 frames of the Euclidean distance between two Top-1 trajectories (mm).
  actual      g_a = r - e_a (e_a the stored Top-1 error of a, mm); actual value of a menu = max(0, max_{a in M} g_a);
              the actual value of 'all' is the registered H (the reader checks that against the record).
  aggregate   over the replaceable windows of one (model, seed): mean null value per shape and menu, mean actual
              value per menu, their ratio (mean null / mean actual), Spearman rank correlation over windows between the
              null value and the actual value of the same menu (average ranks for ties; NA if either side is constant).
Checks (selftest(); a reader runs it before its first ledger byte)
  property    one replacement, constant shape, displacement a constant vector of norm r in any direction: V / r
              equals the 72-angle closed form (1/72) sum_k max(0, 1 - 2|cos((phi_k - alpha)/2)|) to 1e-12 and is
              within 5e-5 of the continuum value 1/3 - 2(2 - sqrt 3)/pi = 0.1627516, which rounds to the note's 0.1628
              (checked).  On the 72-angle grid V / r ranges about 0.162739 to 0.162779 with the direction alpha.
  must fail   the same window with r given in metres while the trajectories are metres (the note's example: r in
              metres against a displacement in mm) must fail the property check.
  others      mean of each shape is 1; zero displacement gives 0 up to rounding (1e-9 mm; floating sums leave about
              1e-14); V(all) >= V(rep8) >= V(maxdisp) >= 0; vectorised
              values equal a plain-Python recomputation (1e-9 mm); greedy against a separate implementation; Spearman
              on known vectors."""
import math

import numpy as np

VERSION = 'null_core r1 2026-12-26'
FRAMES = 30
NANG = 72
NREP = 8
NOTE_CONST = 0.1628
CONTINUUM = 1.0 / 3.0 - 2.0 * (2.0 - math.sqrt(3.0)) / math.pi
PROP_TOL = 5e-5
SHAPES = ('linear', 'constant', 'square')
MENUS = ('all', 'maxdisp', 'rep8')
CHUNK = 256


class Bad(Exception):
    """Input that the definitions do not cover: stop and report, never skip."""


def shape(name):
    t = np.arange(1, FRAMES + 1, dtype=np.float64)
    if name == 'linear':
        return t / 15.5
    if name == 'constant':
        return np.ones(FRAMES)
    if name == 'square':
        return t * t / (31.0 * 61.0 / 6.0)
    raise Bad('shape ' + repr(name))


def angles():
    phi = 2.0 * math.pi * np.arange(NANG, dtype=np.float64) / NANG
    return np.cos(phi), np.sin(phi)


def dist_to(P, a):
    """mm; P (A, 30, 2) metres."""
    return 1000.0 * np.sqrt(((P - P[a]) ** 2).sum(axis=-1)).mean(axis=-1)


def greedy(P, k):
    """First min(k, len(P)) greedy representatives of P (row 0 = S0), as indices into P."""
    A = len(P)
    d = dist_to(P, 0)
    rep = np.zeros(A, dtype=bool)
    rep[0] = True
    reps = [0]
    while len(reps) < min(A, k):
        sel = np.where(rep, -1.0, d)
        j = int(np.argmax(sel))
        reps.append(j)
        rep[j] = True
        d = np.minimum(d, dist_to(P, j))
    return reps


def ade_matrix(r, D, s):
    """(72, m): (1/30) sum_t || r s(t) u_k + D_a(t) ||, D (m, 30, 2) mm."""
    c, sn = angles()
    m = len(D)
    out = np.empty((NANG, m))
    rs = r * s
    ex = c[:, None, None] * rs[None, None, :]
    ey = sn[:, None, None] * rs[None, None, :]
    for a0 in range(0, m, CHUNK):
        Dx = D[a0:a0 + CHUNK, :, 0][None]
        Dy = D[a0:a0 + CHUNK, :, 1][None]
        out[:, a0:a0 + CHUNK] = np.hypot(ex + Dx, ey + Dy).mean(axis=-1)
    return out


def value_from(r, ade, cols):
    best = (r - ade[:, cols]).max(axis=1)
    return math.fsum(np.maximum(best, 0.0).tolist()) / NANG


def window(r, T, e=None):
    """r: stored native error (mm); T: float64 (1 + m, 30, 2) metres, row 0 = S0, rows 1..m = replacements in ledger
    order (m >= 1); e: None or float64 (1 + m,) stored Top-1 errors (mm), e[0] = r.  Returns a dict."""
    r = float(r)
    T = np.asarray(T)
    if not (math.isfinite(r) and r >= 0.0):
        raise Bad('r')
    if T.dtype != np.float64 or T.ndim != 3 or T.shape[1:] != (FRAMES, 2) or len(T) < 2 or not np.isfinite(T).all():
        raise Bad('trajectories')
    m = len(T) - 1
    D = 1000.0 * (T[1:] - T[0])
    reps = greedy(T, NREP)
    d0 = dist_to(T, 0)
    mx = 1 + int(np.argmax(d0[1:]))
    cols = {'all': np.arange(m), 'maxdisp': np.array([mx - 1]),
            'rep8': np.array(sorted(j - 1 for j in reps if j != 0))}
    if mx not in reps:
        raise Bad('maxdisp outside rep8')
    null = {}
    for sh in SHAPES:
        A = ade_matrix(r, D, shape(sh))
        null[sh] = {mn: value_from(r, A, cols[mn]) for mn in MENUS}
        v = null[sh]
        if not (v['all'] >= v['rep8'] >= v['maxdisp'] >= 0.0):
            raise Bad('menu order')
    rec = dict(m=m, r=r, maxdisp=mx, reps=[int(j) for j in reps], null=null, actual=None)
    if e is not None:
        e = np.asarray(e, dtype=np.float64)
        if e.shape != (1 + m,) or not np.isfinite(e).all() or float(e[0]) != r:
            raise Bad('stored errors')
        g = r - e[1:]
        rec['actual'] = {mn: max(0.0, float(g[cols[mn]].max())) for mn in MENUS}
    return rec


def ranks(x):
    x = np.asarray(x, dtype=np.float64)
    o = np.argsort(x, kind='mergesort')
    rk = np.empty(len(x))
    i = 0
    while i < len(x):
        j = i
        while j + 1 < len(x) and x[o[j + 1]] == x[o[i]]:
            j += 1
        rk[o[i:j + 1]] = (i + j) / 2.0 + 1.0
        i = j + 1
    return rk


def spearman(u, v):
    a, b = ranks(u), ranks(v)
    a, b = a - a.mean(), b - b.mean()
    den = math.sqrt(float((a * a).sum()) * float((b * b).sum()))
    return None if den == 0.0 else float((a * b).sum()) / den


def aggregate(recs):
    """recs: window() results of one (model, seed) over its replaceable windows, each with 'actual'."""
    if not recs or any(x['actual'] is None for x in recs):
        raise Bad('aggregate input')
    out = dict(windows=len(recs), r_mean=math.fsum(x['r'] for x in recs) / len(recs), menus={})
    for mn in MENUS:
        act = [x['actual'][mn] for x in recs]
        am = math.fsum(act) / len(act)
        row = dict(actual_mean=am, shapes={})
        for sh in SHAPES:
            nv = [x['null'][sh][mn] for x in recs]
            nm = math.fsum(nv) / len(nv)
            row['shapes'][sh] = dict(null_mean=nm, ratio=(nm / am if am > 0 else None), spearman=spearman(nv, act))
        out['menus'][mn] = row
    return out


def property_ok(v, r):
    """The note's property for one window built as in selftest(): V / r within PROP_TOL of the continuum value
    (which rounds to the note's 0.1628)."""
    return r > 0 and abs(v / r - CONTINUUM) <= PROP_TOL


# ------------------------------------------------------------------------------------------------ selftest
def _plain_value(r, T, cols, sname):
    s = shape(sname).tolist()
    best = []
    for k in range(NANG):
        phi = 2.0 * math.pi * k / NANG
        cu, su = math.cos(phi), math.sin(phi)
        b = -math.inf
        for a in cols:
            acc = []
            for t in range(FRAMES):
                dx = 1000.0 * (float(T[a][t][0]) - float(T[0][t][0]))
                dy = 1000.0 * (float(T[a][t][1]) - float(T[0][t][1]))
                acc.append(math.hypot(r * s[t] * cu + dx, r * s[t] * su + dy))
            b = max(b, r - math.fsum(acc) / FRAMES)
        best.append(max(0.0, b))
    return math.fsum(best) / NANG


def _plain_greedy(P, k):
    A = len(P)

    def dd(i, j):
        return 1000.0 * math.fsum(math.hypot(P[i][t][0] - P[j][t][0], P[i][t][1] - P[j][t][1])
                                  for t in range(FRAMES)) / FRAMES
    reps = [0]
    while len(reps) < min(A, k):
        best, bj = -1.0, None
        for j in range(A):
            if j in reps:
                continue
            v = min(dd(j, q) for q in reps)
            if v > best:
                best, bj = v, j
        reps.append(bj)
    return reps


def _one(rmm, alpha, s0, r_given=None):
    T = np.stack([s0, s0 + (rmm / 1000.0) * np.array([math.cos(alpha), math.sin(alpha)])[None, :]])
    rg = rmm if r_given is None else r_given
    D = 1000.0 * (T[1:] - T[0])
    A = ade_matrix(rg, D, shape('constant'))
    return value_from(rg, A, np.arange(1)), rg


def selftest(break_one=False):
    """List of (name, ok, info).  break_one=True shifts the closed form's angle grid by half a step (must then fail)."""
    res = []
    rng = np.random.default_rng(20261226)
    res.append(('shapes mean 1', all(abs(shape(s).mean() - 1.0) <= 1e-12 for s in SHAPES), None))
    s0 = np.cumsum(rng.normal(0, 0.4, (FRAMES, 2)), axis=0)
    worst = 0.0
    for rmm in (1.0, 37.5, 1234.0):
        for alpha in (0.0, 0.3, 2.0, 4.4):
            v, _ = _one(rmm, alpha, s0)
            off = 0.5 if break_one else 0.0
            closed = math.fsum(max(0.0, 1.0 - 2.0 * abs(math.cos((2.0 * math.pi * (k + off) / NANG - alpha) / 2.0)))
                               for k in range(NANG)) / NANG
            ok = property_ok(v, rmm) and abs(v / rmm - closed) <= 1e-12
            worst = max(worst, abs(v / rmm - CONTINUUM))
            res.append(('property r=%g alpha=%g' % (rmm, alpha), ok, round(v / rmm, 8)))
    res.append(('property worst gap to the continuum below 5e-5', worst <= PROP_TOL, worst))
    res.append(('continuum rounds to the note value 0.1628', round(CONTINUUM, 4) == NOTE_CONST, CONTINUUM))
    v, rg = _one(250.0, 0.7, s0, r_given=0.25)
    res.append(('must fail: r in metres against mm displacement', not property_ok(v, rg), round(v / rg, 6)))
    T = np.stack([s0, s0, s0])
    w = window(100.0, T, np.array([100.0, 100.0, 100.0]))
    zmax = max(w['null'][s][mn] for s in SHAPES for mn in MENUS)
    res.append(('zero displacement gives 0 (1e-9 mm)', 0.0 <= zmax <= 1e-9
                and all(w['actual'][mn] == 0.0 for mn in MENUS), zmax))
    ok_ind = ok_order = ok_greedy = ok_act = True
    for case in range(6):
        m = int(rng.integers(1, 13))
        T = np.stack([s0] + [s0 + np.cumsum(rng.normal(0, 0.05 * (1 + case), (FRAMES, 2)), axis=0)
                             for _ in range(m)])
        if case == 3:
            T[2 % (m + 1)] = T[0]
        r = float(rng.uniform(50, 3000))
        e = np.concatenate(([r], r + rng.normal(0, 400, m)))
        w = window(r, T, e)
        cols = {'all': list(range(1, m + 1)), 'maxdisp': [w['maxdisp']], 'rep8': [j for j in w['reps'] if j != 0]}
        for sh in SHAPES:
            for mn in MENUS:
                pv = _plain_value(r, T.tolist(), cols[mn], sh)
                if abs(pv - w['null'][sh][mn]) > 1e-9:
                    ok_ind = False
            v = w['null'][sh]
            ok_order &= v['all'] >= v['rep8'] >= v['maxdisp'] >= 0.0
        ok_greedy &= _plain_greedy(T.tolist(), NREP) == w['reps']
        g = r - e
        ok_act &= all(abs(w['actual'][mn] - max(0.0, max(g[j] for j in cols[mn]))) <= 1e-12 for mn in MENUS)
    res.append(('vectorised equals plain recomputation', ok_ind, None))
    res.append(('menu order all >= rep8 >= maxdisp >= 0', ok_order, None))
    res.append(('greedy equals separate implementation', ok_greedy, None))
    res.append(('actual menus', ok_act, None))
    x = [3.0, 1.0, 2.0, 5.0]
    res.append(('spearman identical 1', abs(spearman(x, x) - 1.0) <= 1e-12, None))
    res.append(('spearman reversed -1', abs(spearman(x, [-v for v in x]) + 1.0) <= 1e-12, None))
    res.append(('spearman ties', abs(spearman([1, 2, 2, 3], [1, 2, 3, 4]) - 0.9486832980505138) <= 1e-12, None))
    res.append(('spearman constant NA', spearman([1, 1, 1], [1, 2, 3]) is None, None))
    agg = aggregate([window(100.0, np.stack([s0, s0 + 0.1]), np.array([100.0, 40.0])),
                     window(200.0, np.stack([s0, s0 - 0.05]), np.array([200.0, 260.0]))])
    res.append(('aggregate', agg['windows'] == 2 and agg['menus']['all']['actual_mean'] == 30.0, None))
    bad_in = 0
    for args in ((float('nan'), np.stack([s0, s0]), None), (1.0, np.stack([s0]), None),
                 (1.0, np.stack([s0, s0]).astype(np.float32), None), (1.0, np.stack([s0, s0]), np.array([2.0, 1.0]))):
        try:
            window(*args)
        except Bad:
            bad_in += 1
    res.append(('bad inputs refused', bad_in == 4, bad_in))
    return res


if __name__ == '__main__':
    import sys
    out = selftest('--break' in sys.argv[1:])
    for name, ok, info in out:
        print('SELFTEST', 'PASS' if ok else 'FAIL', name, '' if info is None else info)
    nf = sum(1 for x in out if not x[1])
    print('SELFTEST %d/%d PASS' % (len(out) - nf, len(out)), VERSION, 'numpy', np.__version__)
    sys.exit(0 if nf == 0 else 4)
