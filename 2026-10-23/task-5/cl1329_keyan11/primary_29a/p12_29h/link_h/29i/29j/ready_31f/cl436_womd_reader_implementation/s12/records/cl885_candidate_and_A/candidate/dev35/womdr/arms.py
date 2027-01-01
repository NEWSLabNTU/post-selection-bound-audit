"""Items 13-14 per seed (rows 209-227): adapter around the frozen CL298 v3 core (cl298_core.score_ext, a197e7db...).

Unchanged core; the adapter supplies the formal inputs (A:331-383; spec "Folds and fit", "Tuning and realization"):
  dev        adapters.womd_table on the final roster in compact order (folds reused from the mapping)
  X          F0: CL279 history table + the seed's S0 table, assembled by features.assemble (36 columns, replaceable rows)
  Y0, E      S0 Top-1 xy (cl240_core.top1_xy) and E = Y0 - y in seed RAM (y = truth)
  acts       full Top-1 action axis per replaceable scene, S0 six modes, Top-1 index
  external   CL429 C-train analysis_core.CorrectionTable (cuts, values; minimum speed 0.5) - replaces the stand-in table
  donor      cl259_core.first_donor (P3 tier, ordering key 1 + |v0|)
Outputs: ARM_GAINS.csv (per-scene full-precision gains, K/J) and per-seed descriptive A95 bands in SEED_AGGREGATES.
"""
import json
import math
from functools import partial

import numpy as np

from . import draws as DR
from . import endpoints as EP
from .writers import addendum_cell
from .common import Stop
from . import inputs as IN

ARMS = ('C|F0', 'CG|F0', 'S|F0', 'N1|F0', 'N2|F0', 'N3|F0', 'N4|F0', 'N5|F0', 'N6|F0', 'Sdonor|F0', 'M1', 'M2', 'N6-1se')
CONTRASTS = {                       # per-seed descriptive paired contrasts (rows 224-227), gains in mm
    'C-eval-C-train': ('C-eval', 'C-train'), 'N6-M1': ('N6|F0', 'M1'), 'N6-M2': ('N6|F0', 'M2'),
    'N6-1se-N6': ('N6-1se', 'N6|F0'),
}


def strip_choice(o):
    """cl244_run.strip semantics: drop '_' keys, numpy scalars to Python, non-finite floats as their repr string."""
    if isinstance(o, dict):
        return {str(k): strip_choice(v) for k, v in o.items() if not str(k).startswith('_')}
    if isinstance(o, (list, tuple)):
        return [strip_choice(v) for v in o]
    if isinstance(o, np.floating):
        o = float(o)
    if isinstance(o, np.integer):
        return int(o)
    if isinstance(o, float) and not math.isfinite(o):
        return repr(o)
    return o


class EndpointCollector:
    """Take owned frame-30 slices at the frozen end-of-core observation point."""

    def __init__(self):
        self.rout = self.correction = None

    def update(self, *, Rout, c6_out, **_):
        self.rout = Rout[:, 29, :].copy(order='C')
        self.correction = c6_out[:, 29, :].copy(order='C')

    def paired(self, acts, selected, n):
        if self.rout is None or self.correction is None or self.rout.shape != (n, 2) or self.correction.shape != (n, 2):
            raise Stop('fde_support', 'endpoint observer did not receive the final scene slices')
        c_eval = 1000.0 * np.linalg.norm(self.rout, axis=1)
        n6 = 1000.0 * np.linalg.norm(self.rout - self.correction, axis=1)
        s_f0 = c_eval.copy()
        for i in np.flatnonzero(selected >= 0):
            y = acts[i]['Y']
            displacement = y[selected[i], 29, :] - y[0, 29, :]
            s_f0[i] = 1000.0 * np.linalg.norm(self.rout[i] + displacement)
        return {'W4_FDE': EP.scene_summary(c_eval - n6, n), 'W2_FDE': EP.scene_summary(n6 - s_f0, n)}

    def clear(self):
        self.rout = self.correction = None


def selected_rows(res, acts, n, replacement):
    """Map S(F0)'s replacement-submenu choice to the bound original ledger axis."""
    acted = np.asarray(res.acted['S|F0'])
    choices = np.asarray(res.s_choice)
    if acted.shape != (n,) or acted.dtype.kind != 'b' or choices.shape != (n,) or choices.dtype.kind not in 'iu':
        raise Stop('arms_action_identity', 'S action result shape or type')
    selected = np.full(n, -1, dtype=np.int64)
    for i in np.flatnonzero(acted):
        if i not in acts:
            raise Stop('arms_action_identity', 'S acted without a replacement menu')
        rows = np.flatnonzero(acts[i]['kind'] == replacement)
        j = int(choices[i])
        if not 0 <= j < len(rows):
            raise Stop('arms_action_identity', 'S choice outside replacement menu')
        selected[i] = rows[j]
    return selected


class ArmsHook:
    name = 'arms'

    def __init__(self, *, observe=None):
        self.observe = observe

    def prepare(self, seed, cfg, cache, metas, *, s0_rows=None):
        hist = IN.load_table_csv(cfg['history'], 'history features')
        if s0_rows is None:
            s0_rows = IN.load_table_csv(cfg['s0_features'][str(seed)], 's0 features')
        tables = IN.Cl429Tables(cfg['cl429'])
        arr, meta = tables.c_train(seed)
        if set(arr) != {'cuts', 'values'} or arr['cuts'].shape != (9,) or arr['values'].shape != (10, 30, 2):
            raise Stop('c_train_table', 'layout')
        counts = meta.get('layer_counts') or []
        if len(counts) != 10 or min(counts) < 5 or not np.isfinite(arr['values']).all() or \
                not np.isfinite(arr['cuts']).all() or np.any(np.diff(arr['cuts']) < 0):
            raise Stop('c_train_table', 'layer below 5 records or non-finite (A:335)')
        if float(meta.get('minimum_speed', 0.5)) != 0.5:
            raise Stop('c_train_table', 'minimum speed')
        return {'hist': hist, 's0': s0_rows, 'c_train': arr}

    def run(self, ctx):
        import adapters as AD
        import analysis_core as ANC
        import cl240_core as C
        import cl243_core as P
        import cl259_core as K9
        import cl298_core as X8
        import stand_in as SI
        from cl162 import core as PC
        from features import ALL_NAMES, S0_NAMES, assemble
        seed, final, scenes, truth = ctx['seed'], ctx['final'], ctx['scenes'], ctx['truth']
        ex = ctx['extra'][self.name]
        cfg = ctx['cfg']
        hist = {r['scenario_id']: r for r in ex['hist']}
        s0f = {r['scenario_id']: r for r in ex['s0']}
        if not set(final) <= set(hist) or not set(final) <= set(s0f):
            raise Stop('f0_identity', 'feature rows missing for a final scene')
        n = len(final)
        fold = np.array([ctx['mapping']['fold'][w] for w in final])
        L = np.array([scenes[w]['L'] for w in final])
        common = np.array([[float(hist[w][c]) for c in ALL_NAMES[:5]] for w in final])
        ctx_cols = AD.CTX_CSV_NAMES
        ctxm = np.array([[float(hist[w][c]) for c in ctx_cols] for w in final if int(hist[w]['L_w']) >= 1])
        if any(int(hist[w]['L_w']) != scenes[w]['L'] for w in final):
            raise Stop('f0_identity', 'feature L differs from the cache')
        summary = np.array([[float(s0f[w][c]) for c in S0_NAMES] for w in final])
        indices = np.array([ctx['cache'].indices[ctx['cache'].pos[w]] for w in final])
        dev = AD.womd_table(final, fold, common[:, 4], L, indices)
        _, rep = assemble(common, ctxm, summary, dev.repl)
        X = np.full((n, rep.shape[1]), np.nan)
        X[np.flatnonzero(dev.repl)] = rep
        ledger = IN.Ledger(dict(cfg['ledgers'][str(seed)], cache_index_sha256=cfg['cache']['index_sha256']),
                           ctx['cache'], seed)
        Y0 = np.empty((n, 30, 2))
        acts = {}
        for i, w in enumerate(final):
            arrays, _ = ledger.load(w)
            Y, kk = C.top1_xy(arrays['traj'], arrays['probs'])
            if not np.array_equal(kk, arrays['top1']):
                raise Stop('ledger_top1', 'stored Top-1 differs')
            Y0[i] = Y[0]
            if dev.repl[i]:
                acts[i] = {'Y': Y, 'kind': np.asarray(arrays['a_type']).astype(np.int64),
                           'M6': np.asarray(arrays['traj'][0])[:, :30, :2].astype(np.float64), 'k0': int(kk[0]),
                           'row_offset': 0}
        y = np.stack([truth[w] for w in final])
        E = Y0 - y
        external = ANC.CorrectionTable(np.asarray(ex['c_train']['cuts']), np.asarray(ex['c_train']['values']))
        donor = K9.first_donor(P.stratum_p3(dev.v0), dev.day, dev.v0, list(dev.window_id), dev.repl)

        def keep_of(a):
            return ~np.isin(dev.fold, [a])
        observe = partial(self.observe, seed) if self.observe is not None else None
        if observe is not None:
            observe('arm_inputs', dev=dev, features=X, native=Y0, native_residual=E,
                    menus=acts, donor=donor, draws=ctx['D'])
        mechanism_only = ctx.get('mechanism_only', False)
        collector = EndpointCollector() if not mechanism_only and ctx['gate']['pass'] else None
        try:
            res = X8.score_ext(dev, X, Y0, E, acts, donor, PC, SI.scenario_agg, keep_of, strict_tables=True,
                               external=external, n6_1se_units=X8.scenario_units, workers=1,
                               chunk=int(cfg.get('chunk', 64)), log=lambda m: None, _debug=collector,
                               observe=observe)
            if ctx['mode'] == 'standin':
                print(json.dumps({'seed': seed, 'arm_core_end_rss_gib': res.checks['rss_gb']['end'],
                                  'endpoint_observer': collector is not None}, allow_nan=False), flush=True)
            selected = selected_rows(res, acts, n, C.A_REP)
            if observe is not None:
                observe('arm_results', dev=dev, increments=res.increments, acted=res.acted,
                        chosen=res.per_fold, s_ledger_row=selected)
            if collector is not None:
                ctx['endpoint_products'].update(collector.paired(acts, selected, n))
        finally:
            if collector is not None:
                collector.clear()
        if mechanism_only:
            return
        del E, acts, y
        G = np.asarray(res.baseline, dtype=np.float64)
        gains = {'C-eval': G, 'C-train': np.asarray(res.external, dtype=np.float64)}
        for a in ARMS:
            gains[a] = np.asarray(res.totals[a], dtype=np.float64)
        E_s0 = np.array([scenes[w]['q152']['S0_top1'] for w in final])
        cols = ['scenario_id', 'compact_ordinal', 'fold', 'replaceable', 'S0_ADE_mm', 'C_train_minus_S0_mm',
                'C_eval_minus_S0_mm']
        for a in ARMS:
            nm = a.replace('|', '_')
            cols += ['%s_total_mm' % nm, '%s_increment_mm' % nm]          # authorized keys and gains only (finding 9)
        cols.append('S_F0_action_row')
        rows = []
        for i, w in enumerate(final):
            r = [w, i, int(fold[i]), int(dev.repl[i]), E_s0[i], gains['C-train'][i], G[i]]
            for a in ARMS:
                r += [gains[a][i], float(res.increments[a][i])]
            r.append(int(selected[i]))
            rows.append(r)
        ctx['W'].csv('seed/%d/ARM_GAINS.csv' % seed, cols, rows, 'KJ')
        D, M = ctx['D'], ctx['M']
        desc = {}
        series = {'C-train-S0': gains['C-train'], 'C-eval-S0': G}
        for a in ARMS:
            series['%s-C-eval' % a] = gains[a] - G
        for nm, (x, z) in CONTRASTS.items():
            series[nm] = gains[x] - gains[z]
        series['W1:S-C-eval'] = gains['S|F0'] - G
        series['W2:S-N6'] = gains['S|F0'] - gains['N6|F0']
        series['W3:C-train-S0'] = gains['C-train']
        series['W4:N6-C-eval'] = gains['N6|F0'] - G
        for nm, v in series.items():
            dm, _, _ = DR.mean_draws(D, v, M.shape[0])
            band, bad = DR.strict_band(dm, 'A95')
            desc[nm] = addendum_cell({'n': n, 'point': math.fsum(v.tolist()) / n, 'A95': band, 'undefined_draws': bad,
                                      'level': '95% descriptive'}, n)
        ctx['aggregates']['arms'] = {
            'descriptive': desc, 'checks': {k: v for k, v in res.checks.items() if k != 'rss_gb'},
            'per_fold': {a: strip_choice(res.per_fold[a]) for a in res.per_fold},
            'acted_counts': {a: int(np.sum(res.acted[a])) for a in ARMS},
            'replaceable': int(np.sum(dev.repl)), 'donor_empty_pool': int(np.sum(dev.repl & (donor < 0)))}
        ctx['arm_gains'] = gains
