"""CL999G supplement 04: the supplementary analysis plan (02e6fcfd) items (a), (b), (c) and their band batch.
v02 supersedes v01 4e648692 (deployed at #6525-#6538, never reached): skip records also carry the message (300
characters) and the last four frames.

Runs only after join_entry has sealed the registered outputs (join_entry.run_supplementary checks the receipt).  One
extra pass over the ledgers collects the window parts; every item has its own guard, so a failing item is skipped
with its exception class and location and the others go on.  Readings: acceptance plan D2, D8, D9 and section 4.
"""

import math
import sys
import traceback
from collections import defaultdict

import numpy as np

import join_labels as jl
import join_stats as st

STREAM = (20261208, 7)
R_DONOR = 20
ITEM_ORDER = ('a', 'b', 'c')


def where(exc):
    tb = traceback.extract_tb(exc.__traceback__)
    last = tb[-1] if tb else None
    return {'class': type(exc).__name__, 'at': '%s:%d' % (last.filename.rsplit('/', 1)[-1], last.lineno) if last else None,
            'reason': str(exc)[:300], 'where': ['%s:%d' % (f.filename.rsplit('/', 1)[-1], f.lineno) for f in tb[-4:]]}


def stream(s_index, window_no):
    return np.random.Generator(np.random.PCG64(np.random.SeedSequence([STREAM[0], STREAM[1], int(s_index),
                                                                       int(window_no)])))


# ------------------------------------------------------------------------------------------------ window pass
def collect(ctx):
    """One pass per system over the ledgers; per item a failure flag instead of an exception."""
    C, N7, CL485 = ctx.C240, ctx.C247, ctx.CL485
    pop = ctx.pop
    data = {'a': {}, 'b': {}, 'c': {}}
    errors = {}
    for s, sid in enumerate(ctx.sids):
        acts = ctx.actions[s]
        S0, Cm = acts['S0'], acts['C_med']
        J0 = ctx.arms[s]['S0']
        ok = ctx.valid & np.isfinite(J0)
        e_field = S0 - ctx.y
        pools = [None] * pop.n
        try:
            fin = np.flatnonzero(ok & np.isfinite(pop.v0))
            tiers = [C.speed_tier(pop.v0[e]) for e in fin]
            sub = C.donor_pools(tiers, [pop.vday[e] for e in fin], J0[fin], [pop.keys[e] for e in fin])
            for j, e in enumerate(fin):
                pools[e] = fin[sub[j]] if len(sub[j]) else np.zeros(0, dtype=np.int64)
        except Exception as exc:                                          # noqa: BLE001  (item a only)
            errors.setdefault('a', where(exc))
        a_rows = {'Hp': np.full(pop.n, np.nan), 'Hn': np.full(pop.n, np.nan), 'Hnp': np.full(pop.n, np.nan),
                  'pool': np.zeros(pop.n, dtype=bool), 'nonfinite_v0': int((ok & ~np.isfinite(pop.v0)).sum())}
        b_rows = {m: {arm: np.full(pop.n, np.nan) for arm in ('C-med', 'N6', 'S')} for m in ('pw', 'min6', 'fde')}
        b_rows['H_fde'] = np.full(pop.n, np.nan)
        seed = CL485.Seed()
        c_rows = {}
        for e, key in enumerate(pop.keys):
            if not ok[e]:
                continue
            arrays, _ = ctx.ledgers[s].shard(key)
            Y, k = jl.top1(arrays)
            s0, swaps, dels = ctx.meta[s][key]
            kind = np.asarray(arrays['a_type'])
            y = ctx.y[e]
            if 'a' not in errors:
                try:
                    M = np.asarray(arrays['traj'][s0, :, :30, :2], dtype=np.float64)
                    k0 = int(k[s0])
                    a_rows['Hn'][e] = N7_true(ctx, M, k0, y)
                    pool = pools[e]
                    if pool is not None and len(pool):
                        draws = pool[stream(s, e).integers(0, len(pool), size=R_DONOR)]
                        ep = C.scaled_donor_fields(e_field[draws], J0[e])
                        if pop.repl[e]:
                            Dp = C.gains(Y, s0, S0[e][None] - ep)
                            a_rows['Hp'][e] = float(np.mean(C.window_hw(Dp, kind, int(pop.L[e]))[0]))
                        else:
                            a_rows['Hp'][e] = 0.0
                        a_rows['Hnp'][e] = float(np.mean(ctx.C253.hnat_placebo(M, k0, ep)))
                        a_rows['pool'][e] = True
                except Exception as exc:                                  # noqa: BLE001
                    errors['a'] = where(exc)
            if 'b' not in errors:
                try:
                    b_window(ctx, s, e, arrays, Y, s0, swaps, y, b_rows)
                except Exception as exc:                                  # noqa: BLE001
                    errors['b'] = where(exc)
            if 'c' not in errors:
                try:
                    seed.add(key, arrays['traj'], arrays['probs'], y, kind, int(pop.L[e]),
                             {'min6': np.zeros((0, 30, 2)), 'top1': np.zeros((0, 30, 2))})
                    c_rows[e] = seed.rows[key][:2].copy()
                except Exception as exc:                                  # noqa: BLE001
                    errors['c'] = where(exc)
        data['a'][s] = a_rows
        data['b'][s] = b_rows
        data['c'][s] = (seed, c_rows)
    return data, errors


def N7_true(ctx, M, k0, y):
    return ctx.C253.hnat_true(M, k0, y)


def b_window(ctx, s, e, arrays, Y, s0, swaps, y, rows):
    """Plan (b): pw ADE, minADE@6 and 3 s Top-1 FDE of C-med, N6 and S; the shift is applied to all six modes of the
    action the arm uses (C-med, N6: S0's modes; S: the chosen swap's modes)."""
    acts = ctx.actions[s]
    S0, Cm = acts['S0'][e], acts['C_med'][e]
    corr = S0 - Cm
    traj = np.asarray(arrays['traj'][:, :, :30, :2], dtype=np.float64)
    probs = np.asarray(arrays['probs'], dtype=np.float64)
    modes = {'C-med': (traj[s0] - corr, probs[s0])}
    step = acts['N6']['ungated_step'][e] if acts['N6']['acted'][e] else 0.0
    modes['N6'] = (modes['C-med'][0] - step, probs[s0])
    if acts['S']['acted'][e]:
        j = int(acts['S']['ungated_row'][e])
        modes['S'] = (traj[j] - corr, probs[j])
    else:
        modes['S'] = modes['C-med']
    outputs = {'C-med': Cm, 'N6': acts['N6']['output'][e], 'S': acts['S']['output'][e]}
    for arm, (m, p) in modes.items():
        ade = 1000.0 * np.linalg.norm(m - y[None], axis=-1).mean(axis=-1)
        rows['pw'][arm][e] = float((ade * p).sum() / p.sum())
        rows['min6'][arm][e] = float(ade.min())
        rows['fde'][arm][e] = float(1000.0 * np.linalg.norm(outputs[arm][29] - y[29]))
    if len(swaps):
        f = 1000.0 * np.linalg.norm(Y[:, 29] - y[29][None], axis=-1)
        rows['H_fde'][e] = max(0.0, float((f[s0] - f[swaps]).max()))
    else:
        rows['H_fde'][e] = 0.0


# ------------------------------------------------------------------------------------------------ bands
class Batch:
    """Supplementary band batch: its own PCG64(20261021) stream, signatures de-duplicated and sorted by repr."""

    def __init__(self, ctx):
        self.ctx, self.series = ctx, []

    def day_rows(self, values, keep):
        pop, PC = self.ctx.pop, self.ctx.PC
        a = PC.agg3(pop, np.where(keep, values, 0.0), keep)
        return [self.ctx.DB.Day(pop.day_city[d], pop.day_names[d], *pop.day_meta[d], v)
                for d, v in sorted(a['day_values'].items())]

    def add(self, days):
        self.series.append(days)
        return days

    def bands(self):
        self.bound = self.ctx.DB.allocate([d for d in self.series if d], self.ctx.SI)
        return self.bound

    def mean_band(self, days):
        DB, PA = self.ctx.DB, self.ctx.PA
        if not days:
            return {'point': None, 'day': {'usable': False, 'reasons': ['no evaluable days']}}
        sig = DB.signature(days)
        return {'point': math.fsum(d.value for d in days) / len(days),
                'day': DB.call(days, self.ctx.SI, self.bound.get(sig)), 'cluster': PA.two_way(days)}

    def ratio_band(self, rows_bd):
        """rows_bd: [(Day for metadata, B, D)]; day band from the frozen ratio code, cluster band linearised."""
        DB, SI = self.ctx.DB, self.ctx.SI
        if not rows_bd:
            return {'theta': None, 'day': {'usable': False, 'reasons': ['no evaluable days']}}
        days = [r[0] for r in rows_bd]
        binding = self.bound.get(DB.signature(days))
        data = [{'city': d.city, 'vehicle_day': d.identity, 'B': float(b), 'D': float(v)} for d, b, v in rows_bd]
        raw = SI.analyze_effect(data, expected_cities=DB.CITIES, replicates=DB.REPLICATES, seed=DB.SEED,
                                bundle=binding.bundle if binding else None)
        day = {'usable': raw['usable'], 'reasons': raw['reasons'], 'theta_hat': raw.get('theta_hat')}
        if raw['usable']:
            day.update(low=raw['ci_low'], high=raw['ci_high'], se=raw['se'])
        from scipy.stats import t
        cl = st.ratio_cluster_band([(d.vehicle, d.date, d.identity, b, v) for d, b, v in rows_bd],
                                   lambda df: float(t.ppf(.99375, df)))
        return {'theta': raw.get('theta_hat'), 'day': day, 'cluster': cl}


# ------------------------------------------------------------------------------------------------ items
def supp_a(ctx, data, batch):
    """(a) donor-placebo ratio for H (replaceable, 0 elsewhere) and H_nat (all windows) on non-empty-pool windows."""
    R = ctx.reporter_fn(ctx)
    plans = {}
    for s, sid in enumerate(ctx.sids):
        a = data['a'][s]
        keep = a['pool']
        H = R.H[s, 0]
        r = {'windows_with_pool': int(keep.sum()), 'windows_without_pool': int((ctx.valid & ~keep).sum()),
             'nonfinite_v0_excluded': a['nonfinite_v0']}
        for name, true, plac in (('H', H, a['Hp']), ('H_nat', a['Hn'], a['Hnp'])):
            B = batch.day_rows(true, keep)
            Dd = batch.day_rows(plac, keep)
            diff = batch.add(batch.day_rows(true - plac, keep))
            r[name] = {'_ratio_rows': [(b, b.value, d.value) for b, d in zip(B, Dd)], '_mean_days': diff}
            batch.add(B)
        plans[str(sid)] = r
    return plans


def supp_b(ctx, data, batch):
    R = ctx.reporter_fn(ctx)
    out = {}
    for s, sid in enumerate(ctx.sids):
        rows = data['b'][s]
        r = {}
        for m, mi in (('pw', 1), ('min6', 2), ('fde', None)):
            v = rows[m]
            keep = ctx.valid & np.isfinite(v['C-med']) & np.isfinite(v['N6']) & np.isfinite(v['S'])
            r[m] = {'N6 - C-med': {'_days': batch.add(batch.day_rows(v['C-med'] - v['N6'], keep))},
                    'S - N6': {'_days': batch.add(batch.day_rows(v['N6'] - v['S'], keep))}}
            H = R.H[s, mi] if mi is not None else rows['H_fde']
            hk = keep & np.isfinite(H)
            r[m]['H'] = {'_days': batch.add(batch.day_rows(H, hk))}
        out[str(sid)] = r
    return out


def supp_c(ctx, data, batch):
    pop = ctx.pop
    out = {}
    for s, sid in enumerate(ctx.sids):
        seed, rows = data['c'][s]
        primary, _ = seed.finish()
        per_day = defaultdict(lambda: np.zeros(2, dtype=np.int64))
        for e, v in rows.items():
            per_day[int(pop.day[e])] += v
        tot = sum(per_day.values()) if per_day else np.zeros(2, dtype=np.int64)
        day_rows = [(ctx.DB.Day(pop.day_city[d], pop.day_names[d], *pop.day_meta[d], 0.0), int(v[1]), int(v[0]))
                    for d, v in sorted(per_day.items())]
        batch.add([r[0] for r in day_rows])
        out[str(sid)] = {'merged_L': primary['primary']['L'], 'merged_counts': {'loss_hits': int(tot[0]),
                                                                              'losses': int(tot[1])},
                         'windows': int(primary['windows']), '_ratio_rows': day_rows}
    return out


ITEMS = {'a': supp_a, 'b': supp_b, 'c': supp_c}


def finish(batch, result):
    """Replace the private day series by points and bands (after the batch bundles are allocated)."""
    if isinstance(result, dict):
        out = {}
        for k, v in result.items():
            if k == '_ratio_rows':
                out['ratio'] = batch.ratio_band(v)
            elif k == '_mean_days':
                out['mean_type_difference'] = batch.mean_band(v)
            elif k == '_days':
                out.update(batch.mean_band(v))
            else:
                out[k] = finish(batch, v)
        return out
    return result


def three_system_points(res):
    """Arithmetic means of the three system points where every system has one (descriptive, no band)."""
    def walk(nodes):
        if all(isinstance(n, dict) for n in nodes):
            keys = set(nodes[0]).intersection(*nodes[1:])
            return {k: walk([n[k] for n in nodes]) for k in sorted(keys)}
        if all(isinstance(n, (int, float)) and not isinstance(n, bool) and n is not None and math.isfinite(n)
               for n in nodes):
            return math.fsum(nodes) / 3.0
        return None
    sys_nodes = [res[k] for k in sorted(res) if k != 'average']
    return walk(sys_nodes) if len(sys_nodes) == 3 else None


def run(ctx):
    """Returns ({item: result or skip record}, skipped count)."""
    data, errors = collect(ctx)
    batch = Batch(ctx)
    raw, results = {}, {}
    for item in ITEM_ORDER:
        if item in errors:
            results[item] = {'skipped': True, **errors[item]}
            continue
        try:
            raw[item] = ITEMS[item](ctx, data, batch)
        except Exception as exc:                                          # noqa: BLE001
            results[item] = {'skipped': True, **where(exc)}
    batch.bands()
    for item, r in raw.items():
        try:
            done = finish(batch, r)
            done['average_points'] = three_system_points(done)
            results[item] = done
        except Exception as exc:                                          # noqa: BLE001
            results[item] = {'skipped': True, **where(exc)}
    skipped = sum(1 for r in results.values() if r.get('skipped'))
    return {k: results[k] for k in ITEM_ORDER}, skipped
