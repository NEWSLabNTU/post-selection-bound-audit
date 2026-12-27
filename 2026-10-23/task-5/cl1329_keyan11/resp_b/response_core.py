"""Model response table, the shared computation (research 11, 2026-12-25).

Order: coordinator 2026-12-25 (ORDER_TONGCHOU_REJOIN_SCOPE_RESPONSE_TABLE_20261225.md part 2): "计算那一段代码单独成一个
文件 ... MTR 会话要用同一段"; science: main board note NOTE_TO_COORDINATOR_MODEL_RESPONSE_TABLE_20261225.md
(c1c9e9c7...), sections 3 to 5.  This file opens nothing and takes no path: each model's reader passes, per window,
the ledger's own action keys mapped to (kind, slot, candidate), the registered Top-1 trajectories and the stored
output bytes; the functions here compute the per-window record, the per-seed aggregates and the cross-seed lines.

Definitions (note section 3):
  actions     S0, each deletion D(i) (i = 1..n) and each replacement R(i, j) (j = 0..L-1).  Any other action of a
              ledger (NDPNet's own-slot control O(i)) is not passed.  The keys must be exactly one S0, D(1..n) and
              R(1..n x 0..L-1), each once, in whatever order the ledger has them (note 5.4): otherwise Mismatch.
  Top-1       the registered Top-1 trajectory over the 30 scored frames, float64 (30, 2), chosen by the reader.
  identical   equal bytes of those float64 arrays; no tolerance (note 5.2).  Whole stored output: equal bytes of
              what the reader passes as the action's stored output (all modes and scores).
  displacement of an action: 1000 * fsum_t sqrt(dx_t*dx_t + dy_t*dy_t) / 30 against S0's Top-1, float64, where
              fsum is exactly rounded; independent_displacement() recomputes it in plain Python (note 5.3).
  effective candidates: distinct Top-1 trajectories among the n*L replacements; per slot, among its L.
  invisible incoming object j: R(i, j) identical to D(i) for every slot i (the whole column equals the deletion column).
  duplicate groups: within the replacements, sets of >= 2 identical Top-1 trajectories not identical to S0's,
              as positions p = (i-1)*L + j (the flat index of the CL176 / K3a gain table).
Quantiles use numpy's default (linear) method at QUANTS."""
import hashlib
import json
import math

import numpy as np

VERSION = 'response_core r1 2026-12-25'
QUANTS = (0.0, 0.01, 0.05, 0.25, 0.5, 0.75, 0.95, 0.99, 1.0)
THRESH = (1.0, 10.0, 100.0, 1000.0)
FRAMES = 30


class Mismatch(Exception):
    """Action keys and rows do not correspond one to one (note 5.4): stop and report, never skip."""


def displacement(T, s0):
    """T: float64 (m, 30, 2); s0: float64 (30, 2).  Returns a list of m floats (mm)."""
    diff = T - s0
    d = np.sqrt(diff[..., 0] * diff[..., 0] + diff[..., 1] * diff[..., 1])
    return [math.fsum(row) / 30.0 * 1000.0 for row in d.tolist()]


def independent_displacement(rows, s0):
    """Separate code for note 5.3: plain Python floats, one frame at a time."""
    out = []
    for traj in rows:
        acc = []
        for t in range(FRAMES):
            dx = float(traj[t][0]) - float(s0[t][0])
            dy = float(traj[t][1]) - float(s0[t][1])
            acc.append(math.sqrt(dx * dx + dy * dy))
        out.append(math.fsum(acc) / 30.0 * 1000.0)
    return out


def window(keys, top1, full, n, L):
    """keys: list of (kind, slot, candidate) in ledger order; top1: float64 array (len(keys), 30, 2); full: list of
    bytes (whole stored output per action, same order) or None.  Returns (record, deletion displacements,
    replacement displacements, duplicate groups)."""
    keys = [tuple(k) for k in keys]
    want = [('S0', -1, -1)] + [('D', i, -1) for i in range(1, n + 1)] + \
        [('R', i, j) for i in range(1, n + 1) for j in range(L)]
    if len(keys) != len(want) or len(set(keys)) != len(keys) or set(keys) != set(want):
        raise Mismatch('action keys n=%d L=%d: %d keys, %d expected' % (n, L, len(keys), len(want)))
    top1 = np.asarray(top1)
    if top1.dtype != np.float64 or top1.shape != (len(keys), FRAMES, 2) or not np.isfinite(top1).all():
        raise Mismatch('Top-1 array')
    if full is not None and len(full) != len(keys):
        raise Mismatch('stored output rows')
    pos = {k: x for x, k in enumerate(keys)}
    idx = [pos[k] for k in want]
    T = np.ascontiguousarray(top1[idx])
    m = len(want)
    first = {}
    lab = [first.setdefault(T[x].tobytes(), x) for x in range(m)]
    disp = displacement(T, T[0])
    if disp[0] != 0.0:
        raise Mismatch('S0 against itself')
    dD, dR = disp[1:1 + n], disp[1 + n:]
    r0 = 1 + n
    rec = dict(n=n, L=L, deletions=n, replacements=n * L)
    if L:
        eq_s0 = eq_d = 0
        inv_cols = 0
        col_ok = [True] * L
        for i in range(1, n + 1):
            for j in range(L):
                x = r0 + (i - 1) * L + j
                a = lab[x] == lab[0]
                b = lab[x] == lab[i]
                eq_s0 += a
                eq_d += b
                if not b:
                    col_ok[j] = False
        inv_cols = sum(col_ok)
        rset = lab[r0:]
        eff = len(set(rset))
        per_slot = [len(set(rset[(i - 1) * L:i * L])) for i in range(1, n + 1)]
        f_s0 = f_d = None
        if full is not None:
            F = [full[x] for x in idx]
            f_s0 = sum(F[r0 + (i - 1) * L + j] == F[0] for i in range(1, n + 1) for j in range(L))
            f_d = sum(F[r0 + (i - 1) * L + j] == F[i] for i in range(1, n + 1) for j in range(L))
        groups = {}
        for p, v in enumerate(rset):
            if v != lab[0]:
                groups.setdefault(v, []).append(p)
        dup = sorted(g for g in groups.values() if len(g) >= 2)
        rec.update(eq_s0=eq_s0, eq_d=eq_d, full_s0=f_s0, full_d=f_d, effective=eff, per_slot=per_slot,
                   invisible=inv_cols, max_r=max(dR))
    else:
        dup = []
        rec.update(eq_s0=0, eq_d=0, full_s0=0 if full is not None else None, full_d=0 if full is not None else None,
                   effective=None, per_slot=[], invisible=0, max_r=None)
    rec.update(max_d=max(dD) if n else None, max_all=max(dD + dR) if n else None,
               partition=hashlib.sha256(np.asarray(lab, '<i4').tobytes()).hexdigest()[:32],
               dup_sig=hashlib.sha256(json.dumps(dup).encode()).hexdigest()[:32], dup_groups=len(dup))
    return rec, dD, dR, dup


def quant(x):
    x = np.asarray(x, float)
    if not len(x):
        return None
    return [float(v) for v in np.quantile(x, QUANTS)]


def shares(x):
    x = np.asarray(x, float)
    if not len(x):
        return None
    out = {'=0': float(np.mean(x == 0.0))}
    for t in THRESH:
        out['<%g' % t] = float(np.mean(x < t))
    return out


class Seed:
    """Per-seed accumulation; per-window records stay with the caller's host table."""

    def __init__(self):
        self.recs, self.ids, self.dD, self.dR = [], [], [], []

    def add(self, wid, rec, dD, dR):
        self.ids.append(wid)
        self.recs.append(rec)
        self.dD.extend(dD)
        self.dR.extend(dR)

    def summary(self):
        R = [r for r in self.recs if r['L']]
        nR = sum(r['replacements'] for r in R)
        out = dict(windows=len(self.recs), replaceable_windows=len(R),
                   deletion_actions=sum(r['deletions'] for r in self.recs), replacement_actions=nR,
                   windows_without_deletion=sum(1 for r in self.recs if not r['n']))
        ident = {}
        for k, lab in (('eq_s0', 'Top-1 identical to S0'), ('eq_d', 'Top-1 identical to the same-slot deletion'),
                       ('full_s0', 'whole stored output identical to S0'),
                       ('full_d', 'whole stored output identical to the same-slot deletion')):
            if any(r[k] is None for r in R):
                ident[k] = None
                continue
            c = sum(r[k] for r in R)
            w = sum(1 for r in R if r[k])
            ident[k] = dict(label=lab, actions=c, share_of_replacements=c / nR if nR else None,
                            windows=w, share_of_replaceable_windows=w / len(R) if R else None)
        out['identical'] = ident
        ratio = [r['effective'] / r['replacements'] for r in R]
        out['effective'] = dict(ratio_quantiles=quant(ratio),
                                windows_effective_le_slots=sum(1 for r in R if r['effective'] <= r['n']),
                                share_effective_le_slots=(sum(1 for r in R if r['effective'] <= r['n']) / len(R))
                                if R else None,
                                per_slot_distinct_share_quantiles=quant([v / r['L'] for r in R for v in r['per_slot']]))
        inv = sum(r['invisible'] for r in R)
        inc = sum(r['L'] for r in R)
        out['invisible'] = dict(incoming_objects=inc, invisible=inv, share=inv / inc if inc else None,
                                windows_with_any=sum(1 for r in R if r['invisible']),
                                per_window_share_quantiles=quant([r['invisible'] / r['L'] for r in R]))
        out['displacement'] = dict(deletion=dict(actions=len(self.dD), quantiles=quant(self.dD), shares=shares(self.dD)),
                                   replacement=dict(actions=len(self.dR), quantiles=quant(self.dR),
                                                    shares=shares(self.dR)))
        mx = {}
        for k in ('max_d', 'max_r', 'max_all'):
            for scope, rows in (('all_windows', self.recs), ('replaceable_windows', R)):
                v = [r[k] for r in rows if r[k] is not None]
                mx['%s|%s' % (k, scope)] = dict(windows=len(v), mean=math.fsum(v) / len(v) if v else None,
                                                quantiles=quant(v))
        out['window_max_displacement'] = mx
        out['duplicate_groups'] = dict(windows=sum(1 for r in R if r['dup_groups']),
                                       groups=sum(r['dup_groups'] for r in R))
        return out


def ranks(x):
    x = np.asarray(x, float)
    order = np.argsort(x, kind='mergesort')
    r = np.empty(len(x))
    sx = x[order]
    i = 0
    while i < len(x):
        j = i
        while j + 1 < len(x) and sx[j + 1] == sx[i]:
            j += 1
        r[order[i:j + 1]] = (i + j) / 2.0 + 1.0
        i = j + 1
    return r


def spearman(u, v):
    a, b = ranks(u), ranks(v)
    a, b = a - a.mean(), b - b.mean()
    den = math.sqrt(float((a * a).sum()) * float((b * b).sum()))
    return float((a * b).sum()) / den if den > 0 else None


def cross(seeds):
    """seeds: {label: Seed} with the same window order.  Cross-seed lines of note section 4."""
    labs = sorted(seeds)
    ids = seeds[labs[0]].ids
    if any(seeds[s].ids != ids for s in labs):
        raise Mismatch('window order differs between seeds')
    out = {}
    for k, name in (('partition', 'identical-output groups over S0, D and R'),
                    ('dup_sig', 'duplicate groups among replacements (not S0)')):
        same = diff = 0
        nontrivial_same = nontrivial_diff = 0
        for x in range(len(ids)):
            vals = {seeds[s].recs[x][k] for s in labs}
            if len(vals) == 1:
                same += 1
            else:
                diff += 1
            if k == 'dup_sig' and any(seeds[s].recs[x]['dup_groups'] for s in labs):
                if len(vals) == 1:
                    nontrivial_same += 1
                else:
                    nontrivial_diff += 1
        out[k] = dict(label=name, windows_same_in_all_seeds=same, windows_differ_in_some_seed=diff)
        if k == 'dup_sig':
            out[k].update(windows_with_groups_in_some_seed=nontrivial_same + nontrivial_diff,
                          of_which_same_in_all_seeds=nontrivial_same)
    rho = {}
    for scope in ('all_windows', 'replaceable_windows'):
        for x in range(len(labs)):
            for y in range(x + 1, len(labs)):
                a, b = seeds[labs[x]], seeds[labs[y]]
                keep = [z for z in range(len(ids)) if a.recs[z]['max_all'] is not None
                        and (scope == 'all_windows' or a.recs[z]['L'])]
                rho['%s|%s-%s' % (scope, labs[x], labs[y])] = dict(
                    windows=len(keep), spearman=spearman([a.recs[z]['max_all'] for z in keep],
                                                         [b.recs[z]['max_all'] for z in keep]))
    out['window_max_displacement_rank_correlation'] = rho
    return out


# --------------------------------------------------------------------------------------- synthetic checks (note 5)
def selftest(break_one=False):
    """Synthetic windows; returns [(name, ok, info)].  break_one flips one expectation (the check must then fail)."""
    rng = np.random.default_rng(11)
    res = []

    def mk(n, L):
        keys = [('S0', -1, -1)] + [('D', i, -1) for i in range(1, n + 1)] + \
            [('R', i, j) for i in range(1, n + 1) for j in range(L)]
        T = rng.normal(size=(len(keys), FRAMES, 2))
        full = [T[x].tobytes() + rng.normal(size=6).tobytes() for x in range(len(keys))]
        return keys, T, full

    def at(keys, k):
        return keys.index(k)
    n, L = 3, 4
    keys, T, full = mk(n, L)
    # an identical pair R(1,0) = R(2,1); a one-ulp pair R(1,1) ~ R(3,2)
    T[at(keys, ('R', 2, 1))] = T[at(keys, ('R', 1, 0))]
    T[at(keys, ('R', 3, 2))] = T[at(keys, ('R', 1, 1))]
    T[at(keys, ('R', 3, 2))][7, 1] = np.nextafter(T[at(keys, ('R', 3, 2))][7, 1], np.inf)
    rec, dD, dR, dup = window(keys, T, full, n, L)
    exp_eff = n * L - 1 + (1 if break_one else 0)
    res.append(('bitwise pair counted, one-ulp pair not', rec['effective'] == exp_eff and dup == [[0, 5]],
                '%s %s' % (rec['effective'], dup)))
    # invisible column, deletion identity, S0 identity, whole output
    keys, T, full = mk(n, L)
    for i in range(1, n + 1):
        T[at(keys, ('R', i, 2))] = T[at(keys, ('D', i, -1))]
    T[at(keys, ('R', 1, 3))] = T[0]
    full[at(keys, ('R', 1, 3))] = full[0]
    T[at(keys, ('R', 2, 3))] = T[0]
    rec, dD, dR, dup = window(keys, T, full, n, L)
    ok = (rec['invisible'], rec['eq_d'], rec['eq_s0'], rec['full_s0'], rec['full_d']) == (1, 3, 2, 1, 0)
    res.append(('invisible column, deletion and S0 identity, whole output', ok,
                str((rec['invisible'], rec['eq_d'], rec['eq_s0'], rec['full_s0'], rec['full_d']))))
    res.append(('S0-identical pair is not a duplicate group', dup == [], str(dup)))
    # displacement: S0 vs itself 0 (checked inside window()); a known value; the independent code agrees exactly
    keys, T, full = mk(1, 1)
    T[0] = 0.0
    T[1] = 0.0
    T[1][:, 0] = 3.0
    T[1][:, 1] = 4.0
    rec, dD, dR, dup = window(keys, T, full, 1, 1)
    res.append(('displacement of a 3-4-5 offset is 5000 mm', dD == [5000.0], str(dD)))
    keys, T, full = mk(5, 7)
    rec, dD, dR, dup = window(keys, T, full, 5, 7)
    canon = [T[keys.index(k)] for k in [('D', i, -1) for i in range(1, 6)] + [('R', i, j) for i in range(1, 6)
                                                                                for j in range(7)]]
    ind = independent_displacement([t.tolist() for t in canon], T[0].tolist())
    res.append(('independent displacement equal value by value', ind == dD + dR and dD + dR != [], ''))
    # ledger order is not reordered: a shuffled key order gives the same record
    perm = rng.permutation(len(keys))
    rec2, dD2, dR2, dup2 = window([keys[p] for p in perm], T[perm], [full[p] for p in perm], 5, 7)
    res.append(('shuffled ledger order: same record', rec2 == rec and dD2 == dD and dR2 == dR, ''))
    # mismatches refused
    for name, kk in (('missing replacement', keys[:-1]), ('duplicated key', keys[:-1] + [keys[1]]),
                     ('wrong slot', keys[:-1] + [('R', 6, 0)])):
        try:
            window(kk, T[:len(kk)], None, 5, 7)
            res.append(('refused: ' + name, False, 'accepted'))
        except Mismatch:
            res.append(('refused: ' + name, True, ''))
    # no replacement block
    keys, T, full = mk(2, 0)
    rec, dD, dR, dup = window(keys, T, full, 2, 0)
    res.append(('window without candidates', rec['effective'] is None and len(dD) == 2 and dR == [], ''))
    # aggregates and cross-seed on three tiny seeds
    seeds = {}
    for s in ('a', 'b', 'c'):
        S = Seed()
        for w in range(4):
            keys, T, full = mk(2, 3)
            if s != 'c':
                T[at(keys, ('R', 1, 1))] = T[at(keys, ('R', 2, 2))]
            rec, dD, dR, dup = window(keys, T, full, 2, 3)
            S.add('w%d' % w, rec, dD, dR)
        seeds[s] = S
    cx = cross(seeds)
    sm = seeds['a'].summary()
    res.append(('aggregate counts', (sm['windows'], sm['replacement_actions'], sm['duplicate_groups']['groups'])
                == (4, 24, 4), str((sm['windows'], sm['replacement_actions']))))
    res.append(('cross-seed: duplicate groups differ in seed c', cx['dup_sig']['windows_differ_in_some_seed'] == 4, ''))
    res.append(('rank correlation of identical vectors is 1', spearman([3, 1, 2, 2], [3, 1, 2, 2]) == 1.0, ''))
    return res
