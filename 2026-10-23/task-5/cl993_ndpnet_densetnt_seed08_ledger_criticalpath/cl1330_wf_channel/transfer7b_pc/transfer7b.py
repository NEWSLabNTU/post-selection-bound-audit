"""WF nuPlan K31 supplement. Private, in-memory, after primary and choice.
No opener, persistence, input selection, permission or resampling stream here.
Caller authenticates the three ledgers, scale, common valid mask and same-pass ADE.
"""
import hashlib
import itertools
import json
import math

import numpy as np

SEEDS = (20261006, 20261007, 20261008)
PAIRS = tuple(itertools.combinations(SEEDS, 2))
CROSS = tuple(itertools.permutations(SEEDS, 2))
DIRS = CROSS + tuple((s, s) for s in SEEDS)
TERMS = ('mu', 'out', 'in', 'resid', 'l1')
TOL = 1e-9


def need(ok, field):
    if not ok:
        raise ValueError(field)


def extract(row, w, metrics):
    """audit22.fullpass.all_metrics output. Copy only raw Top1 S0 and R, in mm."""
    m = np.asarray(metrics)
    need(m.dtype == np.float64 and m.shape == (len(w['actions']), 3), 'metrics')
    return row['key'], w['window_id'], float(m[0, 0]), m[32:, 0].copy()


def _menu(r, w):
    rec, anchor, center = json.loads(r['key'])
    key = dict(recording_id=rec, anchor_us=anchor, center_id=center)
    canon = json.dumps(key, ensure_ascii=False, allow_nan=False, sort_keys=True,
                       separators=(',', ':')).encode('utf8')
    need(w['key'] == key and rec == r['recording'] and w['vehicle_day'] == r['day']
         and w['window_id'] == hashlib.sha256(canon).hexdigest(), 'window identity')
    slots, ids = tuple(w['slot_ids']), tuple(w['candidate_ids'])
    n = next((i for i, x in enumerate(slots) if x is None), len(slots))
    need(len(slots) == 32 and n >= 1 and not any(x is not None for x in slots[n:])
         and len(ids) == r['excess'] and (not ids or n == 32), 'occupancy')
    active = slots[:n] + ids
    need(all(isinstance(x, str) and x for x in active) and len(set(active)) == len(active)
         and tuple(sorted(ids, key=str.encode)) == ids, 'object order')
    # wfledger.history.actions_for and ledger.py:94–100, including both IDs.
    actions = w['actions']
    need(len(actions) == n + 31 * len(ids), 'action count')
    for j, a in enumerate(actions):
        if j == 0:
            kind, o, k = 'S0', -1, -1
        elif j < n:
            kind, o, k = 'D', j, -1
        else:
            i, k = divmod(j - n, len(ids))
            kind, o = 'R', i + 1
        need(a == dict(kind=kind, slot=o, candidate=k, object_id=slots[o] if o >= 0 else None,
                       candidate_id=ids[k] if k >= 0 else None), 'action order')
    return slots, ids


def _rho(x, y):
    # CL168:66–82. Pair by the checked menu, average ranks, exact ties.
    def ranks(v):
        _, i, c = np.unique(v, return_inverse=True, return_counts=True)
        q = (np.cumsum(c) - (c - 1) / 2.0)[i]
        return q - q.mean()
    if len(x) < 2 or np.all(x == x[0]) or np.all(y == y[0]):
        return None
    a, b = ranks(x), ranks(y)
    return float(np.dot(a, b) / math.sqrt(float(np.dot(a, a)) * float(np.dot(b, b))))


def _one(r, w, entry, L):
    key, wid, s0, raw = entry
    need(key == r['key'] and wid == w['window_id'], 'loss identity')
    a = np.asarray(raw)
    need(a.shape == (31*L,) and a.dtype == np.float64 and np.isfinite(a).all()
         and (a >= 0).all() and type(s0) in (float, np.float64)
         and math.isfinite(s0) and s0 >= 0, 'raw Top1 ADE mm')
    d = float(s0) - a
    h = max(0., float(s0) - float(a.min())) if L else 0.
    # WF ledger order proven above: ascending slot then candidate ID UTF8.
    j = int(d.argmax()) if L and d.max() > 0 else None
    need(abs(h - (float(d[j]) if j is not None else 0.)) <= TOL, 'self H')
    tied = j is not None and np.count_nonzero(d == d[j]) > 1
    fit = None
    if L >= 2:
        t = d.reshape(31, L)
        fit = float(t.mean()), t.mean(axis=1), t.mean(axis=0)
    return d, h, j, tied, fit


def _parts(j, target, L):
    if j is None:
        return (0.,)*5
    d, _, _, _, fit = target
    value = float(d[j])
    if L == 1:
        return 0., 0., 0., 0., value
    mu, rm, cm = fit
    o, k = divmod(j, L)
    a, b = float(rm[o]), float(cm[k])
    # CL172:85–96 and CL176:163–179. Preserve the Dhat operation order.
    parts = mu, a - mu, b - mu, value - (a + b - mu), 0.
    need(abs(math.fsum(parts) - value) <= TOL, 'split per window')
    return parts


def _name(s, t):
    return str(s) + '->' + str(t)


class Batch:
    def __init__(self, meta, valid, windows, losses, scale, secondary):
        sec = self.sec = secondary
        need(sec.SEEDS == SEEDS and set(windows) == set(losses) == set(SEEDS), 'seeds')
        need(scale['seed'] == 20261007 and scale['reading'] == 'main', 'dev07 scale')
        m = .01 * scale['S0_top1_day_equal_mm']
        need(math.isfinite(m) and m > 0, 'threshold')
        pop = sec.Population(meta, valid)
        n, mask = pop.n, pop.valid
        need(n and all(len(windows[s]) == len(losses[s]) == n for s in SEEDS), 'cardinality')
        self.spent = False
        self.series, self.plans = [], []
        out = self.result = dict(label=sec.LABEL, units='mm', counts=dict(pop.counts),
                                 m_mm=float(m), pairs={}, directions={}, self_checks={})
        h = {s: np.zeros(n) for s in SEEDS}
        tied = {s: 0 for s in SEEDS}
        acted = {s: np.zeros(n, bool) for s in SEEDS}
        Ls = np.asarray([r['excess'] for r in meta])
        rho = {p: np.full(n, np.nan) for p in PAIRS}
        same = {p: 0 for p in PAIRS}
        gain = {p: np.zeros(n) for p in DIRS}
        parts = {p: np.zeros((5, n)) for p in DIRS}
        seen = set()
        for i, row in enumerate(meta):
            menus = [_menu(row, windows[s][i]) for s in SEEDS]
            wid = windows[SEEDS[0]][i]['window_id']
            need(menus[0] == menus[1] == menus[2] and wid not in seen, 'common menu')
            seen.add(wid)
            if not mask[i]:
                need(all(losses[s][i] is None for s in SEEDS), 'invalid window placeholder')
                continue
            L = len(menus[0][1])
            vals = {s: _one(row, windows[s][i], losses[s][i], L) for s in SEEDS}
            for s, (d, H, j, tie, _) in vals.items():
                h[s][i], acted[s][i] = H, j is not None
                tied[s] += int(tie)
            if L:
                for s, t in PAIRS:
                    same[s, t] += int(vals[s][2] is not None and vals[s][2] == vals[t][2])
                    v = _rho(vals[s][0], vals[t][0])
                    if v is not None:
                        rho[s, t][i] = v
            for s, t in DIRS:
                j = vals[s][2]
                if j is not None:
                    gain[s, t][i] = vals[t][0][j]
                parts[s, t][:, i] = _parts(j, vals[t], L)

        out['positive_tie_windows'] = {str(s): tied[s] for s in SEEDS}
        rep = mask & (Ls > 0)
        out['counts'].update(replaceable=int(rep.sum()), structural_zero=int((mask & ~rep).sum()))
        for s, t in PAIRS:
            x = rho[s, t]
            kept = rep & np.isfinite(x)
            days = pop.daily(x, kept)
            out['pairs'][_name(s, t)] = dict(
                H_rho_replaceable=_rho(h[s][rep], h[t][rep]),
                H_rho_all=_rho(h[s][mask], h[t][mask]),
                D_rho_mean=sec.daily_mean(days), D_rho_days=len(days),
                D_rho_windows=int(kept.sum()), D_rho_excluded=int((rep & ~kept).sum()),
                same_winner=same[s, t], both_abstain=int((rep & ~acted[s] & ~acted[t]).sum()))

        def register(dest, field, days):
            self.plans.append((dest, field, days))
            if days:
                self.series.append(days)

        for s, t in DIRS:
            g, use = gain[s, t], acted[s]
            daily = pop.daily(g, mask)
            avg = sec.daily_mean(daily)
            H = sec.daily_mean(pop.daily(h[t], mask))
            cell = dict(H_target_mm=H, mean_mm=avg, ratio=avg/H if H else None,
                        ratio_reason=None if H else ('zero target H' if H == 0 else 'no valid days'))
            if s != t:
                out['directions'][_name(s, t)] = cell
                register(cell, 'mean', daily)
                z = g[use]
                cell['acted_counts'] = dict(n=len(z), win=int((z > m).sum()),
                    flat=int((np.abs(z) <= m).sum()), loss=int((z < -m).sum()),
                    at_boundary=int((np.abs(z) == m).sum()))
            else:
                out['self_checks'][str(s)] = cell
                need(np.array_equal(g[mask], h[s][mask]), 'self transfer')
                cell['self_ratio_verified'] = bool(H and abs(cell['ratio'] - 1.) <= TOL)
            if tied[s] or tied[t] or not daily:
                cell['split'] = dict(usable=False, reason='positive maximum tie' if daily else 'no valid days')
                continue
            terms = [pop.daily(v, mask) for v in parts[s, t]]
            total = math.fsum(sec.daily_mean(v) for v in terms)
            need(abs(total - avg) <= TOL, 'five-term mean')
            split = cell['split'] = dict(usable=True, sum_mm=total, terms={},
                L1_acted=int((use & (Ls == 1)).sum()), L2plus_acted=int((use & (Ls >= 2)).sum()))
            for term, days in zip(TERMS, terms):
                register(split['terms'], term, days)

    def finish(self, bindings):
        need(not self.spent, 'spent')
        self.spent = True
        for dest, field, days in self.plans:
            effect = self.sec.effect(days, bindings)
            if days:
                need(effect['point'] is not None and
                     abs(effect['point'] - self.sec.daily_mean(days)) <= TOL, 'day point')
            dest[field] = effect
        return self.result


def prepare(meta, valid, windows, losses, scale, secondary):
    return Batch(meta, valid, windows, losses, scale, secondary)
