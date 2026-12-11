"""CL240 driver (241): placebo-truth test PT-1..PT-5 (PLACEBO_TRUTH_SPEC_v1_0.md, dea61bbb...).

One process.  Per seed: construct cl131.scoring.H5Truth('dev', h5, cache, 'scoring', <the seed's existing unlock>)
(check_split first, then the H5), get (center_gt_trajs, center_gt_trajs_mask) once per window in sorted window order
(pass 1, together with the S0 Top-1 trajectory from the ledger), then a second pass over the ledger shards only (no
truth access) computes every per-window quantity from the in-memory truth.  e and truth coordinates never leave this
process: outputs hold only aggregates and per-window scalars.

Usage:  cl240_run.py run --config CONFIG.json --out DIR
        cl240_run.py synth-check ...   (see tests/)
"""
import argparse
import csv
import hashlib
import importlib.util
import json
import math
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cl240_core as C  # noqa: E402

TOL_RECON_MM = 1e-6        # recomputed J(S0), H, W, H_del vs the delivered window_quantities.csv (CL152 TOL_J_MM)
TOL_ID_MM = 1e-9           # e' = e through the placebo path vs D
TOL_SCALE_REL = 1e-12      # donor scaling: |1000 mean|e'| - J(S0)| / J(S0)
TOL_CL168 = 1e-9           # PT-4 all-window transfer ratio vs CL168 (seed pair 20261007/20261008)
PLACEBOS = ('donor', 'sign', 'rot')


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


def load_module(path, name, want=None):
    if want is not None and sha256_file(path) != want:
        raise RuntimeError('%s SHA differs from %s' % (path, want))
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def read_wq(path):
    with open(path, newline='', encoding='utf-8') as f:
        return {r['window_id']: r for r in csv.DictReader(f)}


# ------------------------------------------------------------------------------------------------ aggregation / bands
class Agg:
    def __init__(self, ES, SI, city_of_day, meta):
        self.ES, self.SI, self.city, self.meta = ES, SI, city_of_day, meta     # meta: wid -> (vehicle_day, recording)

    def agg(self, wids, vals):
        rows = [{'identity': w, 'vehicle_id': self.meta[w][0], 'date': self.meta[w][0], 'recording_id': self.meta[w][1],
                 'v': float(v)} for w, v in zip(wids, vals) if v is not None and math.isfinite(float(v))]
        if not rows:
            return None
        a = self.ES.aggregate(rows, 'v')
        return {'total': a['total'], 'days': {k[0]: v for k, v in a['days'].items()}, 'n_windows': a['n_windows'],
                'n_days': a['n_days'], 'n_recordings': a['n_recordings'], 'n_na_windows': len(wids) - len(rows)}

    def band(self, days):
        rows = [{'city': self.city[d], 'vehicle_day': d, 'B': 1.0, 'D': float(v)} for d, v in sorted(days.items())]
        e = self.SI.analyze_effect(rows, expected_cities=self.SI.EXPECTED_CITIES)
        out = {'usable': bool(e['usable']), 'estimate': e['theta_hat'], 'se': e['se'], 'n_days': e['n_days'],
               'interval_quantile': e['interval_quantile'], 'reasons': list(e['reasons'])}
        if e['usable']:
            out.update(low=e['ci_low'], high=e['ci_high'], q=e.get('q'))
        return out

    def mean(self, wids, vals, band=False):
        a = self.agg(wids, vals)
        if a is None:
            return {'value': None}
        r = {'value': a['total'], 'n_windows': a['n_windows'], 'n_days': a['n_days'], 'n_recordings': a['n_recordings'],
             'n_na_windows': a['n_na_windows'], '_days': a['days']}
        if band:
            r['band'] = self.band(a['days'])
        return r


def strip(o):
    if isinstance(o, dict):
        return {k: strip(v) for k, v in o.items() if not str(k).startswith('_')}
    if isinstance(o, (list, tuple)):
        return [strip(v) for v in o]
    if isinstance(o, (np.floating,)):
        return float(o)
    if isinstance(o, (np.integer,)):
        return int(o)
    return o


def ratio(a, b):
    return None if a is None or b in (None, 0) else a / b


# ------------------------------------------------------------------------------------------------ main run
def run(cfg, out_dir, log):
    from cl131 import ledger as L
    from cl131 import scoring as SC
    from cl131.common import tools_sha256
    started = time.strftime('%Y-%m-%d %H:%M:%S %z')
    if os.path.exists(out_dir):
        raise SystemExit('%s exists' % out_dir)
    if tools_sha256() != cfg['tools_sha256']:
        raise RuntimeError('tools_sha256 differs')
    ES = SC.load_ego_scorer(cfg['scorer_dir'])
    SI = load_module(cfg['stat_inference'], 'stat_inference_f102a34b', cfg['stat_inference_sha256'])
    if sha256_file(cfg['city_csv']) != cfg['city_csv_sha256']:
        raise RuntimeError('city table SHA')
    city = {}
    with open(cfg['city_csv'], newline='', encoding='utf-8') as f:
        for r in csv.DictReader(f):
            city.setdefault(r['vehicle_day'], r['city'])
    checks = {'inputs': {}, 'seeds': {}}
    seeds = cfg['seeds']                          # list of {no, system, ledger, ledger_header_sha256, unlock, unlock_sha256, wq, wq_sha256}
    WQ, ref_wids = {}, None
    for s in seeds:
        for k in ('ledger_header', 'unlock', 'wq'):
            p = os.path.join(s['ledger'], 'HEADER.json') if k == 'ledger_header' else s[k]
            got = sha256_file(p)
            if got != s[k + '_sha256']:
                raise RuntimeError('seed %s %s SHA %s' % (s['system'], k, got))
            checks['inputs']['%s_%s' % (s['system'], k)] = got
        WQ[s['system']] = read_wq(s['wq'])
        wids = sorted(L._ledger_rows(s['ledger']))
        if ref_wids is None:
            ref_wids = wids
        if wids != ref_wids or sorted(WQ[s['system']]) != wids:
            raise RuntimeError('window sets differ across seeds / window tables')
    wids = ref_wids
    dry = cfg.get('dryrun')                    # synthetic stand-in truth on a window subset; no H5, no check_split
    if dry:
        wids = wids[::int(dry['stride'])]
        checks['dryrun'] = {'stride': int(dry['stride']), 'windows': len(wids)}
    n = len(wids)
    wq0 = WQ[seeds[0]['system']]
    meta = {w: (wq0[w]['vehicle_day'], wq0[w]['recording_id']) for w in wids}
    for s in seeds:
        for w in wids:
            r = WQ[s['system']][w]
            if (r['vehicle_day'], r['recording_id']) != meta[w] or r['v0_mps'] != wq0[w]['v0_mps'] or r['L_w'] != wq0[w]['L_w']:
                raise RuntimeError('window table metadata differs across seeds: %s' % w)
    A = Agg(ES, SI, city, meta)
    days = [meta[w][0] for w in wids]
    tiers = [C.speed_tier(float(wq0[w]['v0_mps'])) for w in wids]
    Lw = [int(wq0[w]['L_w']) for w in wids]
    repl = [k for k in range(n) if Lw[k] >= 1]

    per_seed, E_all, Dsw_all, kind_fp = {}, {}, {}, {}
    y_digest = None
    for s in seeds:
        sysv, sno = s['system'], s['no']
        log('[cl240] seed %s: truth gate + pass 1' % sysv)
        with open(s['unlock'], encoding='utf-8') as f:
            unlock = json.load(f)
        if dry:
            truth = None
        else:
            truth = SC.H5Truth('dev', cfg['h5'], cfg['cache'], 'scoring', unlock)   # check_split first, then the H5
        lrows = L._ledger_rows(s['ledger'])
        E = np.empty((n, C.SCORE_FRAMES, 2)); J0 = np.empty(n)
        hy = hashlib.sha256()
        t0 = time.time()
        for k, w in enumerate(wids):
            arrays, side = L.load_shard(s['ledger'], lrows[w])
            if side['window_id'] != w:
                raise RuntimeError('shard window id')
            kind = np.asarray(arrays['a_type']).astype(np.int64)
            s0 = int(np.flatnonzero(kind == C.A_S0)[0])
            Y0, _ = C.top1_xy(arrays['traj'][s0:s0 + 1], arrays['probs'][s0:s0 + 1])
            if dry:
                tt = np.arange(1, C.SCORE_FRAMES + 1)[:, None] / C.SCORE_FRAMES
                y = np.round(Y0[0], 1) + tt * np.array([0.4 + 0.01 * (k % 7), -0.3])   # same for every seed
            else:
                gt, mask = truth.get(w)
                m30 = np.asarray(mask)[:C.SCORE_FRAMES].astype(bool)
                if not m30.all():
                    raise RuntimeError('%s: not all 30 scoring frames valid' % w)
                y = np.asarray(gt, dtype=np.float64)[:C.SCORE_FRAMES, :2]
            hy.update(np.ascontiguousarray(y).tobytes())
            E[k] = Y0[0] - y
            J0[k] = float(C.ade_mm(Y0[0], y))
            if (k + 1) % 500 == 0:
                log('[cl240]   pass 1 %d windows %.0f s' % (k + 1, time.time() - t0))
        truth_gate = {'dryrun': True} if dry else truth.gate
        del truth
        if y_digest is None:
            y_digest = hy.hexdigest()
        checks['seeds'][sysv] = {'truth_gate': truth_gate, 'truth_identical_to_first_seed': hy.hexdigest() == y_digest,
                                 'pass1_seconds': round(time.time() - t0, 1)}
        if hy.hexdigest() != y_digest and not dry:
            raise RuntimeError('truth differs across seeds')
        pools = C.donor_pools(tiers, days, J0, wids)
        pool_sizes = [len(p) for p in pools]
        log('[cl240] seed %s: pass 2' % sysv)
        rows, Dsw, fp = [], [], []
        pooled = {'D': [], 'g': [], 'cos': [], 'mabs': []}
        mx = {'J0': 0.0, 'H': 0.0, 'W': 0.0, 'Hdel': 0.0, 'id': 0.0, 'scale': 0.0}
        t0 = time.time()
        Eref = E

        def donor_e(idx):
            return Eref[idx]
        for k, w in enumerate(wids):
            arrays, side = L.load_shard(s['ledger'], lrows[w])
            kind = np.asarray(arrays['a_type']).astype(np.int64)
            s0 = int(np.flatnonzero(kind == C.A_S0)[0])
            Y, _ = C.top1_xy(arrays['traj'], arrays['probs'])
            y = Y[s0] - E[k]
            if len(side['cand_ids']) != Lw[k]:
                raise RuntimeError('%s: L_w differs from the window table' % w)
            out, D, per, _ = C.analyze_window(kind, arrays['o_slot'], arrays['i_index'], Y, s0, y, Lw[k], sno, k,
                                              donor_e, J0, pools[k])
            r = WQ[sysv][w]
            mx['J0'] = max(mx['J0'], abs(out['J0'] - float(r['S0_top1'])))
            mx['H'] = max(mx['H'], abs(out['H'] - float(r['H_top1'])))
            mx['W'] = max(mx['W'], abs(out['W'] - float(r['W_top1'])))
            mx['Hdel'] = max(mx['Hdel'], abs(out['Hdel'] - float(r['Hdel_top1'])))
            mx['id'] = max(mx['id'], out['id_maxabs_D'])
            if out['donor_scale_max_rel_dev'] is not None:
                mx['scale'] = max(mx['scale'], out['donor_scale_max_rel_dev'])
            out.update(window_id=w, tier=tiers[k], pool_size=pool_sizes[k])
            rows.append(out)
            sw = kind == C.A_REP
            Dsw.append(D[sw].copy())
            fp.append(hashlib.blake2b(np.ascontiguousarray(np.stack([kind, np.asarray(arrays['o_slot']).astype(np.int64),
                                                                       np.asarray(arrays['i_index']).astype(np.int64)])).tobytes(),
                                      digest_size=8).hexdigest())
            for key in pooled:
                if per:
                    pooled[key].append(per[key])
            if (k + 1) % 500 == 0:
                log('[cl240]   pass 2 %d windows %.0f s' % (k + 1, time.time() - t0))
        checks['seeds'][sysv].update({'pass2_seconds': round(time.time() - t0, 1),
                                      'max_abs_diff_vs_window_quantities_mm': mx,
                                      'donor_pool_size_min': int(min(pool_sizes)), 'donor_pool_size_max': int(max(pool_sizes)),
                                      'windows_with_pool_below_20': int(sum(1 for p in pool_sizes if p < C.N_NEAREST))})
        bad = [] if dry else [k for k in ('J0', 'H', 'W', 'Hdel') if mx[k] > TOL_RECON_MM]
        if bad or mx['id'] > TOL_ID_MM or mx['scale'] > TOL_SCALE_REL:
            raise RuntimeError('seed %s reconciliation failed: %s' % (sysv, json.dumps(mx)))
        per_seed[sysv] = {'rows': rows, 'pooled': {k: np.concatenate(v) if v else np.zeros(0) for k, v in pooled.items()}}
        E_all[sysv], Dsw_all[sysv], kind_fp[sysv] = E, Dsw, fp
    for s in seeds[1:]:
        if kind_fp[s['system']] != kind_fp[seeds[0]['system']]:
            raise RuntimeError('action identities differ across seeds')
    checks['action_identities_equal_across_seeds'] = True
    summary = summarize(A, wids, per_seed, seeds, repl, E_all, Dsw_all, checks, cfg)
    os.makedirs(out_dir)
    write_outputs(out_dir, wids, per_seed, seeds, summary, checks, cfg, started)
    return 0


def summarize(A, wids, per_seed, seeds, repl, E_all, Dsw_all, checks, cfg):
    systems = [s['system'] for s in seeds]
    S = {'per_seed': {}, 'three_seed': {}}
    keep = {}
    for sysv in systems:
        rows = per_seed[sysv]['rows']
        col = lambda k: [r[k] for r in rows]                                   # noqa: E731
        R = {}
        for key in ('H', 'W', 'Hdel', 'Wdel', 'J0'):
            R[key] = A.mean(wids, col(key), band=key in ('H', 'W', 'Hdel'))
        for p in PLACEBOS:
            for key in ('H', 'W', 'Hdel', 'Wdel'):
                R['%sp_%s' % (key, p)] = A.mean(wids, col('%sp_%s' % (key, p)), band=(p == 'donor' and key in ('H', 'Hdel')))
            for key, base in (('H', 'H'), ('Hdel', 'Hdel')):
                R['rho_%s_%s' % (key, p)] = ratio(R['%sp_%s' % (key, p)]['value'], R[base]['value'])
                diff = [a - b if (a is not None and b is not None) else None
                        for a, b in zip(col(base), col('%sp_%s' % (key, p)))]
                R['diff_%s_%s' % (key, p)] = A.mean(wids, diff, band=True)
            R['Wratio_%s' % p] = ratio(R['Wp_%s' % p]['value'], R['W']['value'])
            R['Wdelratio_%s' % p] = ratio(R['Wdelp_%s' % p]['value'], R['Wdel']['value'])
        # PT-1
        rep_rows = [rows[k] for k in repl]
        rw = [r['window_id'] for r in rep_rows]
        for key in ('pt1_pearson', 'pt1_spearman'):
            v = [r[key] for r in rep_rows]
            fin = [x for x in v if x is not None]
            R[key] = {'window_distribution': C.quantiles(fin), 'n_na_windows': len(v) - len(fin),
                      'day_equal_mean': strip(A.mean(rw, v))}
        P = per_seed[sysv]['pooled']
        D, g = P['D'], P['g']
        r_pool = C.pearson(D, g)
        sst = float(np.sum((D - D.mean()) ** 2))
        R['pt1_pooled'] = {'n_actions': int(len(D)), 'pearson': r_pool, 'R2_squared_pearson': None if r_pool is None else r_pool ** 2,
                           'R2_identity_D_eq_glin': 1.0 - float(np.sum((D - g) ** 2)) / sst if sst > 0 else None,
                           'spearman': C.spearman(D, g) if len(D) <= 5_000_000 else None}
        cos = P['cos'][np.isfinite(P['cos'])]
        R['pt1_cos_delta_minus_e'] = {'action_distribution': C.quantiles(cos), 'n_undefined': int(np.sum(~np.isfinite(P['cos'])))}
        R['pt1_mean_abs_delta_mm'] = {'action_distribution': C.quantiles(P['mabs'])}
        # PT-5
        R['pt5_mean_abs_delta_day_mean'] = A.mean(rw, [r['mean_abs_delta'] for r in rep_rows])
        # PT-3
        R['pt3'] = {}
        for m in list(C.PT3_M) + ['all']:
            R['pt3']['m=%s' % m] = {'true': A.mean(wids, col('pt3_true_m%s' % m)), 'donor': A.mean(wids, col('pt3_donor_m%s' % m))}
        S['per_seed'][sysv] = R
        keep[sysv] = R
    # three-seed averages (day-wise average series for bands, as P7 Reporter.average)
    T = {}

    def avg_q(key, band=False):
        qs = [keep[s][key] for s in systems]
        if any(q is None or q.get('value') is None for q in qs):
            return {'value': None}
        out = {'value': sum(q['value'] for q in qs) / 3.0}
        ds = [q['_days'] for q in qs]
        if band and all(set(d) == set(ds[0]) for d in ds):
            avg = {d: math.fsum(x[d] for x in ds) / 3.0 for d in ds[0]}
            out['band'] = A.band(avg)
        return out
    for key in ('H', 'W', 'Hdel', 'Wdel', 'J0', 'pt5_mean_abs_delta_day_mean'):
        T[key] = avg_q(key, band=key in ('H', 'W', 'Hdel'))
    for p in PLACEBOS:
        for key in ('H', 'W', 'Hdel', 'Wdel'):
            T['%sp_%s' % (key, p)] = avg_q('%sp_%s' % (key, p))
        for key in ('H', 'Hdel'):
            T['diff_%s_%s' % (key, p)] = avg_q('diff_%s_%s' % (key, p), band=True)
            T['rho_%s_%s_ratio_of_means' % (key, p)] = ratio(T['%sp_%s' % (key, p)]['value'], T[key]['value'])
            T['rho_%s_%s_mean_of_ratios' % (key, p)] = sum(keep[s]['rho_%s_%s' % (key, p)] for s in systems) / 3.0
        T['Wratio_%s_ratio_of_means' % p] = ratio(T['Wp_%s' % p]['value'], T['W']['value'])
        T['Wratio_%s_mean_of_ratios' % p] = sum(keep[s]['Wratio_%s' % p] for s in systems) / 3.0
    T['pt1_pooled_R2_mean'] = sum(keep[s]['pt1_pooled']['R2_squared_pearson'] for s in systems) / 3.0
    T['pt1_cos_mean_mean'] = sum(keep[s]['pt1_cos_delta_minus_e']['action_distribution']['mean'] for s in systems) / 3.0
    T['pt3'] = {}
    for m in list(C.PT3_M) + ['all']:
        T['pt3']['m=%s' % m] = {k: sum(keep[s]['pt3']['m=%s' % m][k]['value'] for s in systems) / 3.0 for k in ('true', 'donor')}
    S['three_seed'] = T
    # PT-4
    S['pt4'] = pt4(A, wids, repl, systems, per_seed, E_all, Dsw_all, checks, cfg)
    return S


def pt4(A, wids, repl, systems, per_seed, E_all, Dsw_all, checks, cfg):
    out = {'pairs': {}, 'per_window': {}}
    Hcol = {s: [r['H'] for r in per_seed[s]['rows']] for s in systems}
    for a in range(3):
        for b in range(a + 1, 3):
            sa, sb = systems[a], systems[b]
            cosv = [C.cos60(E_all[sa][k], E_all[sb][k]) for k in range(len(wids))]
            out['per_window']['%s_%s' % (sa, sb)] = cosv
            kind_sw = None
            tv = {}
            for src, dst in ((sa, sb), (sb, sa)):
                vals = []
                for k in range(len(wids)):
                    Ds, Dd = Dsw_all[src][k], Dsw_all[dst][k]
                    kind = np.full(len(Ds), C.A_REP)
                    vals.append(C.transfer_value(Ds, Dd, kind))
                tv[(src, dst)] = vals
            rec = {'all_windows': {}, 'replaceable': {}, 'tertiles': []}
            for (src, dst), vals in tv.items():
                lab = '%s->%s' % (src, dst)
                m = A.mean(wids, vals); h = A.mean(wids, Hcol[dst])
                rec['all_windows'][lab] = {'transfer_mean': m['value'], 'H_dst': h['value'], 'ratio': ratio(m['value'], h['value'])}
                rw = [wids[k] for k in repl]
                m = A.mean(rw, [vals[k] for k in repl]); h = A.mean(rw, [Hcol[dst][k] for k in repl])
                rec['replaceable'][lab] = {'transfer_mean': m['value'], 'H_dst': h['value'], 'ratio': ratio(m['value'], h['value'])}
            rk = [k for k in repl if cosv[k] is not None]
            parts = C.tertiles([cosv[k] for k in rk], [wids[k] for k in rk])
            for j, part in enumerate(parts):
                ks = [rk[q] for q in part]
                cs = [cosv[k] for k in ks]
                t = {'tertile': j + 1, 'n_windows': len(ks), 'n_days': len({A.meta[wids[k]][0] for k in ks}),
                     'cos_min': min(cs), 'cos_max': max(cs), 'cos_median': float(np.median(cs)), 'directions': {}}
                rw = [wids[k] for k in ks]
                for (src, dst), vals in tv.items():
                    m = A.mean(rw, [vals[k] for k in ks]); h = A.mean(rw, [Hcol[dst][k] for k in ks])
                    t['directions']['%s->%s' % (src, dst)] = {'transfer_mean': m['value'], 'H_dst': h['value'],
                                                             'ratio': ratio(m['value'], h['value'])}
                rec['tertiles'].append(t)
            rec['n_replaceable_cos_undefined'] = len(repl) - len(rk)
            out['pairs']['%s_%s' % (sa, sb)] = rec
    ref = {} if cfg.get('dryrun') else (cfg.get('cl168_ratios') or {})
    got = {}
    for lab, want in ref.items():
        pair = [p for p in out['pairs'].values() if lab in p['all_windows']]
        got[lab] = {'want': want, 'got': pair[0]['all_windows'][lab]['ratio'] if pair else None}
        if not pair or abs(got[lab]['got'] - want) > TOL_CL168:
            raise RuntimeError('PT-4 all-window ratio %s differs from CL168: %r vs %r' % (lab, got[lab]['got'], want))
    checks['pt4_vs_cl168'] = got
    return out


def write_outputs(out_dir, wids, per_seed, seeds, summary, checks, cfg, started):
    cols = None
    for s in seeds:
        rows = per_seed[s['system']]['rows']
        cols = cols or ['window_id', 'tier', 'L_w', 'pool_size', 'H', 'W', 'Hdel', 'Wdel'] + \
            ['%sp_%s' % (k, p) for p in PLACEBOS for k in ('H', 'W', 'Hdel', 'Wdel')] + \
            ['pt1_pearson', 'pt1_spearman', 'pt1_cos_mean', 'mean_abs_delta', 'n_zero_delta'] + \
            ['pt3_%s_m%s' % (t, m) for t in ('true', 'donor') for m in list(C.PT3_M) + ['all']]
        with open(os.path.join(out_dir, 'PER_WINDOW_s%d.csv' % s['system']), 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f, lineterminator='\n')
            w.writerow(cols)
            for r in rows:
                w.writerow(['' if r[c] is None else (repr(float(r[c])) if isinstance(r[c], float) else r[c]) for c in cols])
    pw = summary['pt4'].pop('per_window')
    with open(os.path.join(out_dir, 'PER_WINDOW_PT4_cos.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        keys = sorted(pw)
        w.writerow(['window_id'] + ['cos_e_%s' % k for k in keys])
        for i, wid in enumerate(wids):
            w.writerow([wid] + ['' if pw[k][i] is None else repr(pw[k][i]) for k in keys])
    meta = {'started': started, 'finished': time.strftime('%Y-%m-%d %H:%M:%S %z'), 'numpy': np.__version__,
            'python': sys.version, 'script_sha256': {n: sha256_file(os.path.join(HERE, n)) for n in ('cl240_run.py', 'cl240_core.py')},
            'spec_sha256': cfg['spec_sha256'], 'config': cfg}
    with open(os.path.join(out_dir, 'SUMMARY.json'), 'w', encoding='utf-8') as f:
        json.dump(strip({'meta': meta, 'summary': summary}), f, indent=1, sort_keys=True, allow_nan=False)
    with open(os.path.join(out_dir, 'RUN_CHECKS.json'), 'w', encoding='utf-8') as f:
        json.dump(strip(checks), f, indent=1, sort_keys=True)


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)
    r = sub.add_parser('run')
    r.add_argument('--config', required=True)
    r.add_argument('--out', required=True)
    a = ap.parse_args(argv)
    with open(a.config, encoding='utf-8') as f:
        cfg = json.load(f)
    return run(cfg, a.out, lambda s: print(s, file=sys.stderr, flush=True))


if __name__ == '__main__':
    sys.exit(main())
