"""CL162 FREEZE CANDIDATE: run the whole policy stage (P4-P8) for the three systems on one label table.

The label table path is the only label input and must carry the synthetic marker (cl162.labels.open_label_table).
All files under --out are deterministic for a given platform and command (no timestamps); wall-clock timing and
memory go to --timing, outside --out.
"""
import argparse
import csv
import json
import math
import os
import platform
import sys
try:
    import resource
except ImportError:          # Windows (local unit tests only)
    resource = None
import time

import numpy as np

from ..variants_v12 import core as C
from ..variants_v12 import label_variants as LV
from . import labels_r4 as LB
from . import report_r4 as RP

POLICIES = ('H_cv', 'G_direct', 'P_del', 'G_rank')


def write_actions(path, dev, acts):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['window_id', 'fold', 'replaceable', 'act', 'o', 'i', 'score', 'tau', 'T', 'pred_mm'])
        for e in range(dev.n):
            i = int(dev.row_i[acts.row[e]]) if acts.row[e] >= 0 else ''
            w.writerow([dev.window_id[e], int(dev.fold[e]), int(dev.repl[e]), int(acts.g[e]),
                        int(acts.o[e]) if acts.g[e] else '', i if acts.g[e] else '',
                        repr(float(acts.score[e])), repr(float(acts.tau[e])), int(acts.T[e]), repr(float(acts.pred[e]))])


def jdump(path, obj):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(RP.strip_private(obj), f, indent=1, sort_keys=True, ensure_ascii=False, allow_nan=False)
        f.write('\n')


def shuffle_fold(dev, lab, a, seed):
    """T4 hook: permute every label value of outer fold a among that fold's own entries (each system, metric)."""
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([seed, 4, a])))
    wins = np.sort(dev.widx[(dev.fold == a) & dev.repl])
    rows = C.rows_of(dev, 'G_direct', wins)
    orow = C.rows_of(dev, 'P_del', wins)
    ev = np.flatnonzero(dev.fold == a)
    out = {k: (v.copy() if isinstance(v, np.ndarray) else v) for k, v in lab.items()}
    for s in range(3):
        for m in range(3):
            out['D'][s, m, rows] = lab['D'][s, m, rows[rng.permutation(len(rows))]]
            out['Gdel'][s, m, orow] = lab['Gdel'][s, m, orow[rng.permutation(len(orow))]]
            out['JS0'][s, m, ev] = lab['JS0'][s, m, ev[rng.permutation(len(ev))]]
        out['switch'][s, ev] = lab['switch'][s, ev[rng.permutation(len(ev))]]
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description='CL162 policy-stage pipeline (synthetic labels only)')
    ap.add_argument('--features', required=True)
    ap.add_argument('--labels', required=True, help='label table directory; must carry the synthetic marker')
    ap.add_argument('--matched', required=True, help='development_v2_matched_recordings.csv (fcbe0c2d...)')
    ap.add_argument('--stat-inference', required=True, help='registered stat_inference.py (f102a34b...)')
    ap.add_argument('--out', required=True)
    ap.add_argument('--timing', required=True)
    ap.add_argument('--delta', default='synthetic', help="mm, or 'synthetic' = 0.01 x mean over systems of the day-equal S0 loss")
    ap.add_argument('--budgets', default='1000,3000,10000')
    ap.add_argument('--batch', type=int, default=C.BATCH)
    ap.add_argument('--rank-windows', type=int, default=C.RANK_WINDOWS)
    ap.add_argument('--rank-pairs', type=int, default=C.RANK_PAIRS)
    ap.add_argument('--clip', default='none', help="'none' or a max global L2 gradient norm (Q2: 5.0)")
    ap.add_argument('--device', default='cpu')
    ap.add_argument('--threads', type=int, default=8)
    ap.add_argument('--policies', default=','.join(POLICIES))
    ap.add_argument('--systems', default='0,1,2')
    ap.add_argument('--no-final', action='store_true', help='test runs only: skip the B-line final fits')
    ap.add_argument('--band-scope', default='listed', choices=('listed', 'all_day_means'))
    ap.add_argument('--band-strata', default='dev', choices=('dev', 'present'))
    ap.add_argument('--band-replicates', type=int, default=10000)
    ap.add_argument('--test-shuffle-fold', type=int, default=None, help='T4 only')
    ap.add_argument('--test-shuffle-seed', type=int, default=162004)
    ap.add_argument('--label-variant', default='own', choices=C.LABEL_VARIANTS,
                    help="v1.2 (addendum 04): 'own' = v1.1 behaviour (default); 'additive' (V_add) / 'loso_mean' (V_loso) "
                         "additionally run the G_direct label-variant dev diagnostic into --diag-out")
    ap.add_argument('--diag-out', default=None, help='v1.2: output directory of the label-variant diagnostic (new)')
    a = ap.parse_args(argv)
    if (a.label_variant == 'own') != (a.diag_out is None):
        ap.error("--diag-out is required with --label-variant additive / loso_mean and not allowed with 'own'")
    if a.diag_out is not None and os.path.abspath(a.diag_out).startswith(os.path.abspath(a.out) + os.sep):
        ap.error('--diag-out must not lie inside --out')
    t_start = time.time()
    timing = []

    def mark(what):
        timing.append({'step': what, 'elapsed_s': round(time.time() - t_start, 3),
                       'maxrss_kB': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss if resource else -1})
        tm = sys.modules.get('torch')
        if tm is not None and a.device.startswith('cuda'):
            timing[-1]['cuda_max_allocated_bytes'] = int(tm.cuda.max_memory_allocated())
        print('[cl162] %-48s %9.1f s  maxrss %d kB' % (what, timing[-1]['elapsed_s'], timing[-1]['maxrss_kB']),
              file=sys.stderr, flush=True)

    os.makedirs(a.out, exist_ok=False)
    if a.diag_out is not None:
        os.makedirs(a.diag_out, exist_ok=False)
    cfg = C.Config(budgets=[int(x) for x in a.budgets.split(',')], batch=a.batch, rank_windows=a.rank_windows,
                   rank_pairs=a.rank_pairs, clip=a.clip, device=a.device, threads=a.threads)
    torch = C.setup_torch(cfg)
    dev = C.Dev(a.features)
    mark('features loaded')
    lab = LB.open_label_table(a.labels, a.features)
    if a.test_shuffle_fold is not None:
        lab = shuffle_fold(dev, lab, a.test_shuffle_fold, a.test_shuffle_seed)
    mark('labels opened (synthetic)')
    if a.label_variant != 'own':
        C.variant_binding_check(dev, lab, a.label_variant)       # stop before any fit (addendum 04 s2)
    SI = RP.load_stat_inference(a.stat_inference)
    matched = RP.read_matched(a.matched)
    if a.delta == 'synthetic':
        delta = 0.01 * C.fsum_mean([C.agg3(dev, lab['JS0'][s, 0])['mean'] for s in range(3)])
    else:
        delta = float(a.delta)
    opts = RP.Options(band_scope=a.band_scope, band_strata=a.band_strata, replicates=a.band_replicates)
    rep = RP.Reporter(dev, lab, delta, SI, opts)
    policies = [p for p in a.policies.split(',') if p]
    systems = [int(x) for x in a.systems.split(',')]
    for d in ('actions', 'selection', 'final'):
        os.makedirs(os.path.join(a.out, d))
    config = {'config': cfg.as_dict(), 'options': opts.as_dict(), 'delta_mm': delta, 'delta_source': a.delta,
              'policies': policies, 'systems': [C.SYSTEMS[s] for s in systems], 'final': not a.no_final,
              'label_header': lab['header'], 'test_shuffle_fold': a.test_shuffle_fold,
              'features_manifest_sha256': C.sha256_file(os.path.join(a.features, 'MANIFEST.json')),
              'platform': {'python': sys.version, 'numpy': np.__version__, 'torch': torch.__version__,
                           'cuda': torch.version.cuda, 'device': a.device,
                           'device_name': torch.cuda.get_device_name(0) if a.device.startswith('cuda') else platform.processor(),
                           'machine': platform.machine(), 'system': platform.platform(),
                           'cublas_workspace_config': os.environ.get('CUBLAS_WORKSPACE_CONFIG')}}
    jdump(os.path.join(a.out, 'CONFIG.json'), config)
    fitlog = []
    results = {s: {} for s in systems}
    failures = []
    for s in systems:
        sysv = C.SYSTEMS[s]
        for p in policies:
            try:
                r = C.nested(dev, lab, s, p, cfg, fitlog)
                if p == 'H_cv':
                    wins = np.sort(dev.widx[dev.repl])
                    e, sc, best = C.hcv_scored(dev, wins)
                    r['tau0'] = C.apply_threshold(dev, 'swap', sc, best, 0.0, e)
                if not a.no_final:
                    r['final'] = C.final_policy(dev, lab, s, p, cfg, fitlog, os.path.join(a.out, 'final'))
                results[s][p] = r
                write_actions(os.path.join(a.out, 'actions', '%s_s%d.csv' % (p, sysv)), dev, r['oof'])
                if 'forced' in r:
                    write_actions(os.path.join(a.out, 'actions', 'forced_s%d.csv' % sysv), dev, r['forced'])
                if 'tau0' in r:
                    write_actions(os.path.join(a.out, 'actions', 'H_cv_tau0_s%d.csv' % sysv), dev, r['tau0'])
                if 'esel' in r:
                    np.save(os.path.join(a.out, 'actions', 'Esel_scores_s%d.npy' % sysv), r['esel'])
                jdump(os.path.join(a.out, 'selection', '%s_s%d.json' % (p, sysv)),
                      {'nested': r['selections'], 'final': r.get('final'), 'oof_actions_sha256': r['oof'].digest()})
            except C.FitStopped as exc:
                failures.append({'system': sysv, 'policy': p, 'reason': str(exc)})
            mark('system %d %s' % (sysv, p))
    with open(os.path.join(a.out, 'fits.jsonl'), 'w', encoding='utf-8') as f:
        for r in fitlog:
            f.write(json.dumps(RP.strip_private(r), sort_keys=True) + '\n')
    # ----------------------------------------------------------------------------------- P7
    report = {'delta_mm': delta, 'failures': failures, 'policies': {}, 'notes': {
        'G_rank': 'exploration table only; not in confirmatory comparison, positive control, B*, theta',
        'forced': 'diagnostic only, not a deployable gain',
        'H_cv_tau0': 'not threshold-tuned (Q2 rule tau = 0)',
        'selected_not_nested': 'U of the final (T*, tau*) on the five-fold held-out scores: selected, not nested, optimistic'}}
    U_for = {}
    blocks = []
    for p in policies:
        if p == 'H_cv':
            blocks += [('H_cv', 'H_cv', 'oof', 'swap'), ('H_cv_tau0', 'H_cv', 'tau0', 'swap')]
        elif p == 'G_direct':
            blocks += [('G_direct', 'G_direct', 'oof', 'swap'), ('forced', 'G_direct', 'forced', 'swap')]
        elif p == 'P_del':
            blocks += [('P_del', 'P_del', 'oof', 'del')]
        else:
            blocks += [('G_rank', 'G_rank', 'oof', 'swap')]
    for name, p, key, fam in blocks:
        per, i9 = [], []
        for s in systems:
            if p not in results[s]:
                per.append(None)
                continue
            acts = results[s][p][key]
            R, comp = rep.policy(s, acts, name, fam)
            if name in ('H_cv', 'G_direct'):
                R['11_B11'] = rep.b11(s, comp['U'])
            if name in ('G_direct', 'P_del'):
                i9.append(rep.item9(s, acts))
            if name in ('H_cv', 'G_direct', 'P_del'):
                U_for.setdefault(name, {})[s] = comp['U']
            if 'final' in results[s][p] and key == 'oof':
                fin = results[s][p]['final']
                R['selected_not_nested'] = {'T_star': fin['chosen']['T'], 'tau_star': fin['chosen']['tau'],
                                            'grid': fin['chosen']['grid'], 'U_optimistic': fin['selected_not_nested_U'],
                                            'rate': fin['chosen']['rate']}
            per.append(R)
        entry = {'per_system': {str(C.SYSTEMS[s]): R for s, R in zip(systems, per)}}
        if len(systems) == 3 and all(x is not None for x in per):
            entry['mean_of_systems'] = rep.average(per)
            if '11_B11' in per[0]:
                entry['mean_of_systems']['11_B11'] = {'spearman': RP.nan_mean([x['11_B11']['spearman'] for x in per])}
            if i9:
                for s, x in zip(systems, i9):
                    entry['per_system'][str(C.SYSTEMS[s])].update(x)
                entry['mean_of_systems'].update(rep.average(i9, paired_band=False))
        elif i9:
            for s, x in zip(systems, i9):
                entry['per_system'][str(C.SYSTEMS[s])].update(x)
        report['policies'][name] = entry
        mark('report %s' % name)
    # R_swap
    per, rsU = [], {}
    for s in systems:
        R, wv = rep.rswap(s)
        per.append(R)
        rsU[s] = wv['U']
    report['policies']['R_swap'] = {'per_system': {str(C.SYSTEMS[s]): R for s, R in zip(systems, per)}}
    if len(systems) == 3:
        report['policies']['R_swap']['mean_of_systems'] = rep.average(per)
    # theta
    if len(systems) == 3 and 'P_del' in report['policies'] and 'G_direct' in report['policies']:
        m_pd = report['policies']['P_del'].get('mean_of_systems', {})
        m_gd = report['policies']['G_direct'].get('mean_of_systems', {})
        report['theta'] = {'theta1': m_pd.get('4_theta1'), 'theta2': m_pd.get('4_theta2'),
                           'theta3': m_gd.get('4_F_excess'), 'theta4': m_gd.get('4_F')}
    # positive control and B*
    if len(systems) == 3:
        need = ('H_cv', 'G_direct', 'P_del')
        incomplete = [f for f in failures if f['policy'] in need] or [p for p in need if p not in policies]
        vals = {'S0': 0.0, 'R_swap': report['policies']['R_swap']['mean_of_systems']['1_U']['value']}
        for p in need:
            if p in report['policies'] and 'mean_of_systems' in report['policies'][p]:
                vals[p] = report['policies'][p]['mean_of_systems']['1_U']['value']
        mx = max(vals.values())
        report['positive_control'] = {'values': vals, 'max': mx, 'delta_mm': delta,
                                      'status': 'incomplete' if incomplete else ('pass' if mx > delta else 'fail'),
                                      'incomplete_reason': incomplete}
        if all(p in U_for and len(U_for[p]) == 3 for p in ('H_cv', 'G_direct')):
            Ub = {'S0': [np.zeros(dev.n)] * 3, 'R_swap': [rsU[s] for s in range(3)],
                  'H_cv': [U_for['H_cv'][s] for s in range(3)], 'G_direct': [U_for['G_direct'][s] for s in range(3)]}
            report['B_star'] = rep.bstar(Ub, matched)
    jdump(os.path.join(a.out, 'report_P7.json'), report)
    mark('P7 written')
    # ----------------------------------------------------------------------------------- P8
    p8 = {'E_prox': {}, 'E_sel': {}, 'migration': {}}
    for s in systems:
        p8['E_prox'][str(C.SYSTEMS[s])] = rep.p8(s, dev.prox, 'E_prox')
        if 'G_direct' in results[s]:
            p8['E_sel'][str(C.SYSTEMS[s])] = rep.p8(s, results[s]['G_direct']['esel'], 'E_sel')
    if len(systems) == 3:
        for p in ('H_cv', 'G_direct', 'P_del'):
            if all(p in results[s] for s in systems):
                M = [[C.agg3(dev, C.window_values(dev, lab, s2, results[s1][p]['oof']))['mean'] for s2 in systems]
                     for s1 in systems]
                p8['migration'][p] = {'rows_selector_system': [C.SYSTEMS[s] for s in systems],
                                      'cols_predictor_system': [C.SYSTEMS[s] for s in systems], 'U': M}
    jdump(os.path.join(a.out, 'report_P8.json'), p8)
    np.save(os.path.join(a.out, 'actions', 'Eprox_scores.npy'), dev.prox)
    mark('P8 written')
    # manifest of everything under --out
    man = {}
    for root, _, files in os.walk(a.out):
        for fn in sorted(files):
            pth = os.path.join(root, fn)
            rel = os.path.relpath(pth, a.out).replace(os.sep, '/')
            man[rel] = {'sha256': C.sha256_file(pth), 'bytes': os.path.getsize(pth)}
    with open(os.path.join(a.out, 'MANIFEST.json'), 'w', encoding='utf-8') as f:
        json.dump(dict(sorted(man.items())), f, indent=1, sort_keys=True)
    # ----------------------------------------------------------------------------------- v1.2 label-variant diagnostic
    if a.label_variant != 'own':
        main_oof = {}
        for s in systems:
            if 'G_direct' in results[s]:
                main_oof[s] = results[s]['G_direct']['oof']
            elif 'G_direct' not in policies:              # main G_direct not requested: nested only, nothing written
                try:
                    main_oof[s] = C.nested(dev, lab, s, 'G_direct', cfg, [])['oof']
                except C.FitStopped:
                    main_oof[s] = None
            else:                                          # main G_direct failed: kept as NA
                main_oof[s] = None
        dcfg = {k: config[k] for k in ('config', 'options', 'delta_mm', 'delta_source', 'label_header',
                                       'features_manifest_sha256', 'platform', 'test_shuffle_fold')}
        dcfg['systems'] = [C.SYSTEMS[s] for s in systems]
        dfail = LV.run_diagnostic(dev, lab, systems, cfg, rep, delta, a.label_variant, main_oof, a.diag_out, dcfg,
                                  write_actions, jdump, mark)
        failures = failures + dfail
    mark('done')
    with open(a.timing, 'w', encoding='utf-8') as f:
        json.dump({'timing': timing, 'fits': len(fitlog), 'failures': failures}, f, indent=1)
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())
