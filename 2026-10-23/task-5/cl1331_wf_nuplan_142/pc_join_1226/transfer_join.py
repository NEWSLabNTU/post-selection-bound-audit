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


def _one(r, w, entry, ids):
    L = len(ids)
    key, wid, s0, raw = entry
    need(key == r['key'] and wid == w['window_id'], 'loss identity')
    a = np.asarray(raw)
    need(a.shape == (31*L,) and a.dtype == np.float64 and np.isfinite(a).all()
         and (a >= 0).all() and type(s0) in (float, np.float64)
         and math.isfinite(s0) and s0 >= 0, 'raw Top1 ADE mm')
    d = float(s0) - a
    h = max(0., float(s0) - float(a.min())) if L else 0.
    # Resolve an exact positive tie by physical slot and incoming ID, not
    # array position. This menu has been checked against every seed.
    hits = np.flatnonzero(d == h) if h > 0 else ()
    j = min((int(k) for k in hits), key=lambda k: (1 + k // L, ids[k % L].encode('utf8')),
            default=None)
    need(abs(h - (float(d[j]) if j is not None else 0.)) <= TOL, 'self H')
    tied = len(hits) > 1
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
    return parts


def _name(s, t):
    return str(s) + '->' + str(t)


def _inbound(sec, base, incoming):
    """v2 section 5. Align full days before forming the two-source daily D."""
    if not base or len(incoming) != 2:
        return None, 'missing day support or incoming direction'
    if any(sec.day.signature(v) != sec.day.signature(base) for v in incoming):
        return None, 'incomplete common day support'
    if sec.daily_mean(base) == 0:
        return None, 'zero target H'
    out = []
    for b, x, y in zip(base, *incoming):
        key = (b.city, b.identity, b.vehicle, b.date)
        need(all((r.city, r.identity, r.vehicle, r.date) == key for r in (x, y)),
             'inbound day identity')
        out.append(sec.day.Day(*key, math.fsum((x.value, y.value)) / 2))
    return out, None


def _daily_parts(pop, matrix, avg, ok, tie_free, use, Ls, sec):
    status = dict(label=sec.LABEL, cl176_no_positive_ties=tie_free)
    if ok:
        days = [pop.daily(v, pop.valid) for v in matrix]
        total = math.fsum(sec.daily_mean(v) for v in days)
        if abs(total - avg) <= TOL:
            return dict(status, usable=True, sum_mm=total, terms={},
                        L1_acted=int((use & (Ls == 1)).sum()),
                        L2plus_acted=int((use & (Ls >= 2)).sum())), days
    return dict(status, usable=False, reason='five-term identity mismatch'), []


class Batch:
    def __init__(self, meta, valid, windows, losses, scale, secondary):
        sec = self.sec = secondary
        need(sec.SEEDS == SEEDS and set(windows) == set(losses) == set(SEEDS), 'seeds')
        m = None
        if scale is not None:
            need(scale['seed'] == 20261007 and scale['reading'] == 'main', 'dev07 scale')
            m = .01 * scale['S0_top1_day_equal_mm']
            need(math.isfinite(m) and m > 0, 'threshold')
        pop = sec.Population(meta, valid)
        n, mask = pop.n, pop.valid
        need(n and all(len(windows[s]) == len(losses[s]) == n for s in SEEDS), 'cardinality')
        self.spent = False
        self.series, self.plans, self.ratios = [], [], []
        out = self.result = dict(label=sec.LABEL, units='mm', counts=dict(pop.counts),
                                 m_mm=m, pairs={}, directions={}, self_checks={}, missing_directions={})
        self.selected = {s: [None]*n for s in SEEDS}
        h = {s: np.zeros(n) for s in SEEDS}
        tied = {s: 0 for s in SEEDS}
        missing = {s: 0 for s in SEEDS}
        acted = {s: np.zeros(n, bool) for s in SEEDS}
        Ls = np.asarray([r['excess'] for r in meta])
        rho = {p: np.full(n, np.nan) for p in PAIRS}
        same = {p: 0 for p in PAIRS}
        gain = {p: np.zeros(n) for p in DIRS}
        parts = {p: np.zeros((5, n)) for p in DIRS}
        check = {p: True for p in DIRS}
        seen = set()
        for i, row in enumerate(meta):
            menus = [_menu(row, windows[s][i]) for s in SEEDS]
            wid = windows[SEEDS[0]][i]['window_id']
            need(menus[0] == menus[1] == menus[2] and wid not in seen, 'common menu')
            seen.add(wid)
            if not mask[i]:
                need(all(losses[s][i] is None for s in SEEDS), 'invalid window placeholder')
                continue
            ids = menus[0][1]
            L = len(ids)
            vals = {}
            for s in SEEDS:
                if losses[s][i] is None:
                    missing[s] += 1
                    continue
                vals[s] = _one(row, windows[s][i], losses[s][i], ids)
                _, H, j, tie, _ = vals[s]
                self.selected[s][i] = (row["key"],wid,j,H)
                h[s][i], acted[s][i] = H, j is not None
                tied[s] += int(tie)
            if L:
                for s, t in PAIRS:
                    if s not in vals or t not in vals:
                        continue
                    same[s, t] += int(vals[s][2] is not None and vals[s][2] == vals[t][2])
                    v = _rho(vals[s][0], vals[t][0])
                    if v is not None:
                        rho[s, t][i] = v
            for s, t in DIRS:
                if s not in vals or t not in vals:
                    continue
                j = vals[s][2]
                if j is not None:
                    o, k = divmod(j, L)
                    a = windows[t][i]['actions'][32+j]
                    need((a['slot'], a['object_id'], a['candidate_id']) ==
                         (o+1, menus[0][0][o+1], ids[k]), 'winner identity')
                    gain[s, t][i] = vals[t][0][j]
                terms = _parts(j, vals[t], L)
                parts[s, t][:, i] = terms
                check[s, t] &= abs(math.fsum(terms) - float(gain[s, t][i])) <= TOL

        def reason(s, t):
            if not mask.any():
                return 'no valid days'
            if missing[s] or missing[t]:
                return 'missing raw prediction for ' + ','.join(str(x) for x in SEEDS
                                                               if x in (s, t) and missing[x])
            return None

        out['missing_windows'] = {str(s): missing[s] for s in SEEDS}
        out['positive_tie_windows'] = {str(s): tied[s] if not missing[s] else None for s in SEEDS}
        rep = mask & (Ls > 0)
        out['counts'].update(replaceable=int(rep.sum()), structural_zero=int((mask & ~rep).sum()))
        for s, t in PAIRS:
            why = reason(s, t)
            if why:
                out['pairs'][_name(s, t)] = dict(label=sec.LABEL, reason=why)
                continue
            x = rho[s, t]
            kept = rep & np.isfinite(x)
            days = pop.daily(x, kept)
            # Among replaceable windows 31*L >= 31. Empty menus are outside
            # the within-window estimand, counted separately above.
            out['pairs'][_name(s, t)] = dict(label=sec.LABEL,
                H_rho_replaceable=_rho(h[s][rep], h[t][rep]),
                H_rho_all=_rho(h[s][mask], h[t][mask]),
                D_rho_mean=sec.daily_mean(days), D_rho_days=len(days),
                D_rho_windows=int(kept.sum()), D_rho_excluded=int((rep & ~kept).sum()),
                D_rho_exclusions=dict(too_few_actions=0, constant=int((rep & ~kept).sum())),
                same_winner=same[s, t], both_abstain=int((rep & ~acted[s] & ~acted[t]).sum()))

        def register(dest, field, days):
            self.plans.append((dest, field, days))
            self.series.append(days)

        inward = {s: [] for s in SEEDS}
        for s, t in DIRS:
            cell = dict(label=sec.LABEL)
            if s == t:
                out['self_checks'][str(s)] = cell
            else:
                out['directions'][_name(s, t)] = cell
            why = reason(s, t)
            if why:
                cell.update(reason=why)
                if s != t:
                    out['missing_directions'][_name(s, t)] = why
                continue
            g, use = gain[s, t], acted[s]
            daily = pop.daily(g, mask)
            avg = sec.daily_mean(daily)
            H = sec.daily_mean(pop.daily(h[t], mask))
            cell.update(H_target_mm=H, mean_mm=avg, ratio=avg/H if H else None,
                        ratio_reason=None if H else 'zero target H')
            if s != t:
                register(cell, 'mean', daily)
                inward[t].append(daily)
                z = g[use]
                if m is None:
                    cell['acted_counts'] = dict(n=len(z), reason='missing dev07 scale')
                else:
                    cell['acted_counts'] = dict(n=len(z), win=int((z > m).sum()),
                        flat=int((np.abs(z) <= m).sum()), loss=int((z < -m).sum()),
                        at_boundary=int((np.abs(z) == m).sum()))
            else:
                need(np.array_equal(g[mask], h[s][mask]), 'self transfer')
                cell['self_ratio_verified'] = bool(H and abs(cell['ratio'] - 1.) <= TOL)
            split, terms = _daily_parts(pop, parts[s, t], avg, check[s, t],
                                         not (tied[s] or tied[t]), use, Ls, sec)
            cell['split'] = split
            for term, days in zip(TERMS, terms):
                register(split['terms'], term, days)

        out['T'] = {}
        for t in SEEDS:
            B = pop.daily(h[t], mask) if not missing[t] else []
            D, why = _inbound(sec, B, inward[t])
            if why:
                out['T'][str(t)] = sec.absent(why)
                continue
            self.ratios.append((str(t), D, B))
            self.series.append(D)

        # Private same-pass references only. No added scoring or output.
        self.v2_rows = (meta, mask, windows, losses, gain, h, missing)

    def finish(self, bindings):
        need(not self.spent, 'spent')
        self.spent = True
        for dest, field, days in self.plans:
            try:
                effect = self.sec.effect(days, bindings)
                need(effect['point'] is not None and
                     abs(effect['point'] - self.sec.daily_mean(days)) <= TOL, 'day point')
                dest[field] = effect
            except (ArithmeticError, RuntimeError) as exc:
                dest[field] = dict(self.sec.failure(exc), label=self.sec.LABEL,
                                   point=self.sec.daily_mean(days))
        results = self.result['T']
        for name, D, B in self.ratios:
            # B and D share a complete signature with all full-support means.
            value = self.sec.daily_mean(D) / self.sec.daily_mean(B)
            self.sec.check_bundle(D, bindings)
            effect = self.sec.safe_effect(D, bindings, B)
            if effect['point'] is None:
                # Band failures do not erase a defined point.
                effect['point'] = value
            else:
                need(math.isclose(value, effect['point'], rel_tol=1e-12, abs_tol=1e-12),
                     'inbound ratio')
            results[name] = effect
        pts = [results[str(s)]['point'] for s in SEEDS]
        # Never pool the three amounts, and never average interval endpoints.
        self.result['T_mean'] = dict(label=self.sec.LABEL,
            point=None if None in pts else math.fsum(pts)/3.,
            reason='missing target T' if None in pts else None)
        self.ratios.clear()
        self.plans.clear()
        self.series.clear()
        return self.result


def prepare(meta, valid, windows, losses, scale, secondary):
    return Batch(meta, valid, windows, losses, scale, secondary)
