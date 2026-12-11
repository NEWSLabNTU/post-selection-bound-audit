"""CL254 dev driver (241): SPEC_CL254_v1_1.md (a3828752...) sections 2-4, dev side.

One process, three systems.  A label-free part first (cache: v0, CV extrapolation, a0; the 783 / 2,132 classes;
the tables fitted on the training split, brought from the training machine as aggregates).  Then, per system, the
truth is read once through cl131.scoring.H5Truth (check_split first; the only access to dev future fields in this
script) together with the stored S0 row of every ledger shard (no forward here).  e, the truth and the CV
predictions stay in memory; the outputs hold aggregates and the dev-fitted P10 table (per-layer medians and cut
points) only.

G_dev10 is recomputed on cl248_run.py's code path (build_prior P10 / P3 per held-out fold, stratum_median,
corr_gain) and compared bit for bit with CL244's stored 'gain|C-med|P10'.
"""
import argparse
import csv
import hashlib
import json
import math
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cl240_core as C  # noqa: E402
import cl243_core as P  # noqa: E402
import cl244_core as Q  # noqa: E402
import cl244_run as R244  # noqa: E402
import cl247_core as Z  # noqa: E402
import cl254_core as K  # noqa: E402

N_FOLDS = 5
V0_TOL = 1e-6
CELL_TOL_MM = 1e-9
T_HALF = 6.83
CLASSES = ('DEV-pass', 'DEV-exempt', 'DEV-all')


def dump(path, obj):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(R244.strip(obj), f, indent=1, sort_keys=True)


def val(q):
    return q['value']


def band_lh(q):
    b = q.get('band') or {}
    return (b.get('low'), b.get('high')) if b.get('usable') else (None, None)


def avg_tree(trees):
    t0 = trees[0]
    if isinstance(t0, dict):
        return {k_: avg_tree([t[k_] for t in trees]) for k_ in t0 if not str(k_).startswith('_')}
    if isinstance(t0, (int, float, np.integer, np.floating)) and not isinstance(t0, bool):
        return float(np.mean([float(t) for t in trees]))
    return t0


def run(cfg, tables_path, tables_sha, out_dir, log):
    from cl131 import ledger as L
    from cl131 import scoring as SC
    from cl131 import cache_build as CB
    from cl131.common import tools_sha256
    started = time.strftime('%Y-%m-%d %H:%M:%S %z')
    if os.path.exists(out_dir):
        raise SystemExit('%s exists' % out_dir)
    PC, RP, dev, lab, rep, fchecks = R244.load_env(cfg)
    if tools_sha256() != cfg['tools_sha256']:
        raise RuntimeError('tools_sha256')
    dry = cfg.get('dryrun')
    checks = {'inputs': fchecks, 'systems': {}}
    n = dev.n
    wids = list(dev.window_id)
    fold, day, rec, repl = dev.fold, dev.day, dev.rec, dev.repl
    # ---------------- training-split tables (aggregates from the training machine)
    tsha = R244.sha256_file(tables_path)
    if tsha != tables_sha:
        raise RuntimeError('TR tables SHA %s' % tsha)
    TR = json.load(open(tables_path, encoding='utf-8'))
    if TR['spec_sha256'] != cfg['spec_sha256']:
        raise RuntimeError('TR tables were built for another spec')
    checks['tr_tables_sha256'] = tsha
    # ---------------- label-free: history quantities from the cache, the 783 / 2,132 classes
    with open(cfg['a3_783'], newline='', encoding='utf-8') as f:
        a3 = {r['scenario_id'] for r in csv.DictReader(f)}
    if R244.sha256_file(cfg['a3_783']) != cfg['a3_783_sha256']:
        raise RuntimeError('a3_783.csv SHA')
    _, crows = CB.cache_index(cfg['cache'])
    CV = np.empty((n, 30, 2)); v0c = np.empty(n); a0 = np.full(n, np.nan); tier = np.empty(n, dtype=np.int64)
    exempt = np.zeros(n, dtype=bool); hist_bad = 0; dtdev = 0.0; ti_nz = 0
    for k, w in enumerate(wids):
        meta, z = CB.load_window(cfg['cache'], crows[w])
        ti = int(np.asarray(z['w_track_index_to_predict']).reshape(()))
        ti_nz += int(ti != 0)
        hq = K.history_quantities(CB, z['s0_obj_trajs'][ti], z['s0_obj_trajs_mask'][ti])
        if hq['cv'] is None:
            raise RuntimeError('%s: fewer than two valid history frames' % w)
        CV[k], v0c[k], a0[k], tier[k] = hq['cv'], hq['v0'], hq['a0'], hq['tier']
        hist_bad += int(not hq['hist_ok']); dtdev = max(dtdev, hq['dt_dev'])
        exempt[k] = str(meta['scenario_id']) in a3
    dv0 = float(np.max(np.abs(v0c - dev.v0)))
    st3 = P.stratum_p3(v0c)
    st3_tab = P.stratum_p3(dev.v0)
    checks['label_free'] = {'v0_recomputed_vs_feature_table_max_abs_diff': dv0, 'history_19_20_invalid': hist_bad,
                            'max_abs_dt_minus_0.1': dtdev, 'track_index_nonzero': ti_nz,
                            'DEV-exempt': int(exempt.sum()), 'DEV-pass': int((~exempt).sum()),
                            'a0_not_estimable': int(np.sum(tier < 0)),
                            'P3_layer_differs_between_recomputed_and_table_v0': int(np.sum(st3 != st3_tab))}
    log('[cl254 dev] label-free %s' % json.dumps(checks['label_free']))
    if dv0 > V0_TOL:
        raise RuntimeError('recomputed v0 differs from dev.v0 by %r' % dv0)
    if int(exempt.sum()) != 783 or int((~exempt).sum()) != 2132:
        raise RuntimeError('DEV-exempt / DEV-pass counts %d / %d' % (exempt.sum(), (~exempt).sum()))
    if hist_bad or dtdev > 1e-5:
        raise RuntimeError('dev history check failed')
    cmask = {'DEV-pass': ~exempt, 'DEV-exempt': exempt, 'DEV-all': np.ones(n, dtype=bool)}
    cells = K.cells(st3, tier)
    counts = {cl: {'n': int(m.sum()), 'P3': {K.P3_NAMES[l]: int(np.sum(m & (st3 == l))) for l in range(3)},
                   'P3xA0': {nm: int(np.sum(m & cm)) for nm, cm in cells[3:]},
                   'P3_a0_not_estimable': {K.P3_NAMES[l]: int(np.sum(m & (st3 == l) & (tier < 0))) for l in range(3)}}
              for cl, m in cmask.items()}
    keys = [frozenset({a}) for a in range(N_FOLDS)]
    allowed = {Kk: ~np.isin(fold, sorted(Kk)) for Kk in keys}
    elig = {Kk: repl & allowed[Kk] for Kk in keys}

    def mq(v, keep=None, band=True):
        return rep.mean_q(np.asarray(v, dtype=np.float64), keep, band=band)

    def lvl3(v, keep):
        return mq(np.where(keep, v, 0.0), keep, band=False)['value'] if keep.any() else math.nan

    out = {'counts': counts, 'T2': {}, 'T3': {'systems': {}, 'average': {}}, 'tables': {}}
    devtab = {'spec_sha256': cfg['spec_sha256'], 'systems': {}}
    Usys, pairs_sys, cells_sys = [], [], []
    ydig, U = None, None
    for si, sysv in enumerate(PC.SYSTEMS):
        sd = [x for x in cfg['seeds'] if int(x['system']) == sysv][0]
        lrows = L._ledger_rows(sd['ledger'])
        if sorted(lrows) != wids:
            raise RuntimeError('ledger windows')
        log('[cl254 dev] %d reading' % sysv)
        truth = None
        if not dry:
            with open(sd['unlock'], encoding='utf-8') as f:
                truth = SC.H5Truth('dev', cfg['h5'], cfg['cache'], 'scoring', json.load(f))
        E = np.empty((n, 30, 2)); EM = np.empty((n, 30, 2)); ADE = np.empty(n); Y = np.empty((n, 30, 2))
        hy = hashlib.sha256(); t0 = time.time()
        for k, w in enumerate(wids):
            arrays, side = L.load_shard(sd['ledger'], lrows[w])
            kind = np.asarray(arrays['a_type']).astype(np.int64)
            s0 = int(np.flatnonzero(kind == C.A_S0)[0])
            traj, probs = arrays['traj'][s0:s0 + 1], arrays['probs'][s0:s0 + 1]
            if dry:
                yy, _ = C.top1_xy(traj, probs)
                tt = np.arange(1, 31)[:, None] / 30.0
                y = np.round(yy[0], 0) + tt * np.array([0.4 + 0.01 * (k % 7), -0.3])
            else:
                gt, mask = truth.get(w)
                if not np.asarray(mask)[:30].astype(bool).all():
                    raise RuntimeError('scoring frames')
                y = np.asarray(gt, dtype=np.float64)[:30, :2]
            hy.update(np.ascontiguousarray(y).tobytes())
            m_ = K.model_quantities(traj, probs, y[None])
            E[k], EM[k], ADE[k], Y[k] = m_['e'][0], m_['e_mix'][0], m_['ade'][0], y
        gate = {'dryrun': True} if dry else truth.gate
        del truth
        if ydig is None:
            ydig = hy.hexdigest()
            U = Y - CV
        elif hy.hexdigest() != ydig and not dry:
            raise RuntimeError('truth differs across systems')
        del Y
        chk = {'truth_gate': gate, 'read_seconds': round(time.time() - t0, 1), 'truth_identical_to_first': hy.hexdigest() == ydig}
        # ---------------- G_dev10: CL244 nested C-med P10 on cl248_run.py's code path
        v0 = dev.v0
        pri10 = {Kk: P.build_prior(E, v0, day, rec, elig[Kk], 'P10') for Kk in keys}
        pri3 = {Kk: P.build_prior(E, v0, day, rec, elig[Kk], 'P3') for Kk in keys}
        MED = {}
        fb = 0
        for Kk in keys:
            p = pri10[Kk]
            meds = {s: Q.stratum_median(E, np.flatnonzero(elig[Kk] & (p['strata'] == s))) for s in p['prior']}
            arr = np.empty((n, 30, 2))
            for k in range(n):
                s = int(p['strata'][k])
                if s in p['prior']:
                    arr[k] = meds[s]
                else:
                    fb += 1
                    q = pri3[Kk]; s3 = int(q['strata'][k])
                    arr[k] = Q.stratum_median(E, np.flatnonzero(elig[Kk] & (q['strata'] == s3)))
            MED[Kk] = arr
        Etil = np.stack([MED[frozenset({int(fold[k])})][k] for k in range(n)])
        Gd = Q.corr_gain(E, Etil)
        with open(cfg['cl244_per_window'][str(sysv)], newline='', encoding='utf-8') as f:
            g244 = np.array([float(r['gain|C-med|P10']) for r in csv.DictReader(f)])
        chk['etilde_empty_layer_fallbacks'] = fb
        chk['G_dev10_vs_CL244_bitwise'] = bool(np.array_equal(Gd, g244))
        chk['G_dev10_vs_CL244_max_abs_diff'] = float(np.max(np.abs(Gd - g244)))
        # ---------------- tables fitted on TR, used on all 2,915 dev windows
        t10 = K.table_from_json(TR['systems'][str(sysv)]['T10'])
        t3 = K.table_from_json(TR['systems'][str(sysv)]['T3'])
        s10 = K.strata_for(v0c, t10['cuts'])
        G10, miss10 = K.apply_table(E, s10, t10['table'])
        G3, miss3 = K.apply_table(E, st3, t3['table'])
        chk['missing_layer_windows'] = {'T10': miss10, 'T3': miss3}
        chk['dev_windows_per_T10_layer'] = np.bincount(s10, minlength=10).tolist()
        Gs = {'G_T10': G10, 'G_T3': G3, 'G_dev10': Gd}
        Rs = {'U|' + nm: mq(g) for nm, g in Gs.items()}
        pr = {'G_T10 - G_dev10': R244.paired(rep, G10, Gd)['1_U'], 'G_T3 - G_dev10': R244.paired(rep, G3, Gd)['1_U']}
        cl6, cchk = {}, {}
        for nm, g in Gs.items():
            c6 = K.six_cells(mq, g, st3, exempt)
            for cn, q in c6.items():
                cl6['%s|%s' % (nm, cn)] = q
            cchk[nm] = float(abs(math.fsum(val(q) for q in c6.values()) - val(Rs['U|' + nm])))
        chk['six_cells_sum_minus_total_abs_mm'] = cchk
        chk['six_cells_ok'] = bool(max(cchk.values()) <= CELL_TOL_MM)
        Usys.append(Rs); pairs_sys.append(pr); cells_sys.append(cl6)
        out['T3']['systems'][str(sysv)] = {'U': Rs, 'pairs': pr, 'cells': cl6}
        # ---------------- display: the P10 table fitted once on all replaceable dev windows
        pa = P.build_prior(E, v0, day, rec, repl, 'P10')
        dt = {'cuts': np.asarray(pa['cuts'], dtype=np.float64),
              'table': {int(s): Q.stratum_median(E, np.flatnonzero(repl & (pa['strata'] == s))) for s in pa['prior']},
              'count': {int(s): int(c) for s, c in pa['count'].items()}}
        devtab['systems'][str(sysv)] = {'DEV10_all_replaceable': K.table_to_json(dt)}
        out['tables'][str(sysv)] = {
            'T10_cuts': t10['cuts'], 'T10_count': t10['count'], 'T10_x_t30': {s: float(v[29, 0]) for s, v in t10['table'].items()},
            'T10_y_t30': {s: float(v[29, 1]) for s, v in t10['table'].items()},
            'T3_count': t3['count'], 'T3_x_t30': {s: float(v[29, 0]) for s, v in t3['table'].items()},
            'DEV10_cuts': dt['cuts'], 'DEV10_count': dt['count'], 'DEV10_x_t30': {s: float(v[29, 0]) for s, v in dt['table'].items()},
            'DEV10_y_t30': {s: float(v[29, 1]) for s, v in dt['table'].items()}}
        # ---------------- T2 (dev classes)
        t2 = {}
        for cl, cm in cmask.items():
            ent = {}
            for sname, src in (('top1', E), ('mix', EM), ('cv', -U)):
                blk = {}
                for cname, m in cells:
                    mm = m & cm
                    row = {}
                    for ci, cn in enumerate(('x', 'y')):
                        for ti_, tn in zip(K.T_IDX, K.T_NAMES):
                            e_ = K.mean_median(src[mm, ti_, ci])
                            e_['mean3'] = lvl3(src[:, ti_, ci], mm)
                            row['%s|%s' % (cn, tn)] = {'window': e_}
                    blk[cname] = row
                ent[sname] = blk
            ade = {}
            for l in range(3):
                mm = cm & (st3 == l)
                ade['P3=%s' % K.P3_NAMES[l]] = {'window': {'n': int(mm.sum()), 'mean': float(ADE[mm].mean()) if mm.any() else math.nan,
                                                           'mean3': lvl3(ADE, mm)}}
            ent['ade'] = ade
            t2[cl] = ent
        out['T2'][str(sysv)] = t2
        checks['systems'][str(sysv)] = chk
        log('[cl254 dev] %d %s' % (sysv, json.dumps(R244.strip(chk))))
        del E, EM
    # ---------------- T1 (dev classes; u does not depend on the system)
    t1 = {}
    for cl, cm in cmask.items():
        ent = {}
        for cname, m in cells:
            mm = m & cm
            row = {tn: {'window': K.dist_stats(U[mm, ti_, 0])} for ti_, tn in zip(K.T_IDX, K.T_NAMES)}
            if cl in ('DEV-pass', 'DEV-all') and mm.any():
                row['t30']['mean3'] = mq(np.where(mm, U[:, 29, 0], 0.0), mm)
            ent[cname] = row
        t1[cl] = ent
    out['T1'] = t1
    # ---------------- three-system averages
    S = [str(s) for s in PC.SYSTEMS]
    out['T2']['average'] = avg_tree([out['T2'][s] for s in S])
    out['T3']['average'] = {'U': rep.average(Usys), 'pairs': rep.average(pairs_sys), 'cells': rep.average(cells_sys)}
    ET = out['T3']['average']['U']['U|G_T10']
    lo, hi = band_lh(ET)
    if lo is None:
        case = 'band not usable'
    elif lo > 0 and val(ET) >= T_HALF:
        case = 'jia'
    elif hi < T_HALF:
        case = 'yi'
    else:
        case = 'bing'
    out['E_T'] = {'value': val(ET), 'band_low': lo, 'band_high': hi, 'T_half': T_HALF, 'case_6_1': case}
    checks['all_G_dev10_bitwise'] = all(checks['systems'][s]['G_dev10_vs_CL244_bitwise'] for s in S)
    checks['all_six_cells_ok'] = all(checks['systems'][s]['six_cells_ok'] for s in S)
    os.makedirs(out_dir)
    meta = {'started': started, 'finished': time.strftime('%Y-%m-%d %H:%M:%S %z'), 'numpy': np.__version__,
            'spec_sha256': cfg['spec_sha256'], 'delta_mm': rep.delta, 'dryrun': bool(dry),
            'script_sha256': {f: R244.sha256_file(os.path.join(HERE, f)) for f in
                              ('cl254_dev.py', 'cl254_core.py', 'cl247_core.py', 'cl244_run.py', 'cl244_core.py', 'cl243_core.py', 'cl240_core.py')}}
    dump(os.path.join(out_dir, 'SUMMARY_DEV.json'), {'meta': meta, 'results': out})
    dump(os.path.join(out_dir, 'RUN_CHECKS.json'), checks)
    dump(os.path.join(out_dir, 'DEV_TABLE.json'), devtab)
    if not dry and not (checks['all_G_dev10_bitwise'] and checks['all_six_cells_ok']):
        return 3
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)
    r = sub.add_parser('run')
    r.add_argument('--config', required=True)
    r.add_argument('--tables', required=True)
    r.add_argument('--tables-sha256', required=True)
    r.add_argument('--out', required=True)
    a = ap.parse_args(argv)
    with open(a.config, encoding='utf-8') as f:
        cfg = json.load(f)
    return run(cfg, a.tables, a.tables_sha256, a.out, lambda s: print(s, file=sys.stderr, flush=True))


if __name__ == '__main__':
    sys.exit(main())
