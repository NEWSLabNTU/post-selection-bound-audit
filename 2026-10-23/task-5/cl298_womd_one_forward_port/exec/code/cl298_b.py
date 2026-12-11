"""CL298 part B (SPEC_CL298_v0_2.md sections 2-5, 8): nuPlan dev exact back-test of the nine arms that have an independent
reference (N1-N6, S_donor from CL259; M1, M2 from CL290), seeds 20261006 / 20261007 / 20261008, one process.

Modes
  real    authorised single truth pass: per seed one H5Truth after check_split, one get per window_id, full audit.
  dry     synthetic stand-in truth (the CL259 dry formula), no truth, no label table, no reference read: the comparator is
          exercised on self-written references in the CL259 / CL290 formats and on perturbed copies.
  timing  as dry for one seed and one outer fold; writes TIMING.json.
Label-free loading only: cl290_run.load_dev_only (no label table, no R244.load_env).  N6-1se is skipped in every mode.
"""
import argparse
import csv
import datetime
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
import cl245_run as R245  # noqa: E402
import cl259_core as K9  # noqa: E402
import cl290_core as K0  # noqa: E402
import cl290_run as R290  # noqa: E402
import cl298_core as X8  # noqa: E402

N_FOLDS = 5
REF259 = {'N1': 'N1|F0', 'N2': 'N2|F0', 'N3': 'N3|F0', 'N4': 'N4|F0', 'N5': 'N5|F0', 'N6': 'N6|F0', 'S_donor': 'Sdonor|F0'}
REF290 = {'M1': 'M1', 'M2': 'M2'}
DIAG259 = ('baseline', 'C|F0', 'CG|F0', 'S|F0')            # supplementary (not part of the pass criterion)


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')


def save_json(path, value):
    with open(path, 'x', encoding='utf-8') as f:
        json.dump(R244.strip(value), f, indent=1, sort_keys=True, allow_nan=False)
        f.write('\n')


def check_files(cfg):
    out = {}
    for name, (path, want) in sorted(cfg['files'].items()):
        got = R244.sha256_file(path)
        out[name] = got
        if got != want:
            raise RuntimeError('%s SHA %s != %s' % (name, got, want))
    for f, want in cfg['bound_code_sha256'].items():
        if R244.sha256_file(os.path.join(HERE, f)) != want:
            raise RuntimeError('bound code %s differs' % f)
    return out


# ------------------------------------------------------------------------------------------------ ledger (label-free)
def ledger_pass(L, sd, dev, wids):
    n = dev.n
    repl = dev.repl
    lrows = L._ledger_rows(sd['ledger'])
    if sorted(lrows) != wids:
        raise RuntimeError('ledger windows')
    Y0 = np.empty((n, 30, 2)); S0S = np.empty((n, 15))
    acts = {}
    n_act = 0
    for k, w in enumerate(wids):
        arrays, side = L.load_shard(sd['ledger'], lrows[w])
        kind = np.asarray(arrays['a_type']).astype(np.int64)
        s0 = int(np.flatnonzero(kind == C.A_S0)[0])
        yy, kk = C.top1_xy(arrays['traj'][s0:s0 + 1], arrays['probs'][s0:s0 + 1])
        Y0[k] = yy[0]
        S0S[k] = Q.s0_summary(arrays['traj'][s0], arrays['probs'][s0])
        Mk = np.asarray(arrays['traj'][s0])[:, :30, :2].astype(np.float64)
        k0 = int(kk[0])
        if not np.array_equal(yy[0], Mk[k0]):
            raise RuntimeError('%s: S0 Top-1 trajectory differs from native mode k0' % w)
        if repl[k]:
            Y, _ = C.top1_xy(arrays['traj'], arrays['probs'])
            sw = kind == C.A_REP
            Lk = int(dev.L[k])
            o_l = np.asarray(arrays['o_slot'])[sw].astype(np.int64); i_l = np.asarray(arrays['i_index'])[sw].astype(np.int64)
            if not (np.array_equal(o_l, np.repeat(np.arange(1, C.K + 1), Lk)) and np.array_equal(i_l, np.tile(np.arange(Lk), C.K))):
                raise RuntimeError('%s: swap order' % w)
            if not np.array_equal(Y[s0], Y0[k]):
                raise RuntimeError('%s: S0 row' % w)
            acts[k] = {'Y': Y, 'kind': kind, 'M6': Mk, 'k0': k0}
            n_act += len(Y)
    return Y0, S0S, acts, n_act


def dry_truth(Y0):
    """CL259 / CL290 dry formula (cl259_run.py:190-193): y = round(y0, 0) + t/30 * (0.4 + 0.01 (k mod 7), -0.3)."""
    out = np.empty_like(Y0)
    tt = np.arange(1, 31)[:, None] / 30.0
    for k in range(len(Y0)):
        out[k] = np.round(Y0[k], 0) + tt * np.array([0.4 + 0.01 * (k % 7), -0.3])
    return out


# ------------------------------------------------------------------------------------------------ truth (real, audited)
def read_truth_audited(cfg, sd, wids, run_dir, Y0):
    """One H5Truth per seed after check_split; one get per window_id; audit written in every outcome."""
    from cl131 import scoring as SC
    from cl131.common import check_split
    sysv = int(sd['system'])
    audit = {'seed': sysv, 'start': now(), 'stage': 'entry_copy', 'gate': None, 'construct_attempts': 0,
             'construct_success': 0, 'construct_failures': 0, 'get_attempted': 0, 'get_completed': 0,
             'failure': None, 'end': None, 'windows_expected': len(wids)}
    reader = None
    E = np.empty_like(Y0)
    try:
        path = cfg['access_entry_copy']
        if not os.path.isfile(path):
            raise RuntimeError('pre-access log entry copy missing: %s' % path)
        audit['entry_copy'] = {'path': path, 'sha256': R244.sha256_file(path)}
        audit['stage'] = 'gate'
        with open(sd['unlock'], encoding='utf-8') as f:
            unlock = json.load(f)
        audit['gate'] = check_split('dev', 'scoring', unlock)
        with open(os.path.join(run_dir, 'DEV_TRUTH_STARTED_s%d.json' % sysv), 'x', encoding='utf-8') as f:
            json.dump({'gate': audit['gate'], 'time': now()}, f, sort_keys=True)
        audit['stage'] = 'construct'
        audit['construct_attempts'] += 1
        try:
            reader = SC.H5Truth('dev', cfg['h5'], cfg['cache'], 'scoring', unlock)
        except BaseException:
            audit['construct_failures'] += 1
            raise
        audit['construct_success'] += 1
        audit['stage'] = 'get'
        for k, w in enumerate(wids):
            audit['get_attempted'] += 1
            gt, mask = reader.get(w)
            audit['get_completed'] += 1
            m30 = np.asarray(mask)[:30]
            xy = np.asarray(gt, dtype=np.float64)[:30, :2]
            if m30.shape != (30,) or not m30.astype(bool).all() or xy.shape != (30, 2) or not np.isfinite(xy).all():
                audit['failure'] = {'stage': 'validate', 'window_id': w}
                raise RuntimeError('scoring slice check failed at %s' % w)
            E[k] = Y0[k] - xy
        audit['stage'] = 'done'
    except BaseException as e:
        if audit['failure'] is None:
            audit['failure'] = {'stage': audit['stage'], 'error': type(e).__name__,
                                'window_id': wids[audit['get_attempted'] - 1] if audit['stage'] == 'get' and audit['get_attempted'] else None}
        raise
    finally:
        if reader is not None:
            reader.f.close()
        audit['end'] = now()
        save_json(os.path.join(run_dir, 'DEV_TRUTH_AUDIT_s%d.json' % sysv), audit)
    return E, audit


# ------------------------------------------------------------------------------------------------ references
def read_csv_rows(path):
    with open(path, newline='', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    return rows


def align_refs(dev_ids, rows259, rows290):
    """Each table's window_id unique; the three sets and row counts equal; alignment by dev order."""
    out = {}
    for nm, ids in (('dev', dev_ids), ('CL259', [r['window_id'] for r in rows259]), ('CL290', [r['window_id'] for r in rows290])):
        out[nm] = {'rows': len(ids), 'unique': len(set(ids)) == len(ids)}
    sets_equal = set(dev_ids) == set(r['window_id'] for r in rows259) == set(r['window_id'] for r in rows290)
    counts_equal = len(dev_ids) == len(rows259) == len(rows290)
    out['sets_equal'], out['counts_equal'] = sets_equal, counts_equal
    ok = all(out[nm]['unique'] for nm in ('dev', 'CL259', 'CL290')) and sets_equal and counts_equal
    out['passed'] = ok
    if not ok:
        return out, None, None
    b259 = {r['window_id']: r for r in rows259}
    b290 = {r['window_id']: r for r in rows290}
    return out, [b259[w] for w in dev_ids], [b290[w] for w in dev_ids]


def gain_col(rows, col):
    return np.array([float(r[col]) if r[col] != '' else math.nan for r in rows], dtype=np.float64)


def int_col(rows, col):
    return np.array([int(r[col]) for r in rows], dtype=np.int64)


def cmp_gain(wids, got, want):
    got = np.asarray(got, dtype=np.float64); want = np.asarray(want, dtype=np.float64)
    res = {'shape_equal': got.shape == want.shape, 'finite': bool(np.isfinite(got).all() and np.isfinite(want).all())}
    res['array_equal'] = bool(res['shape_equal'] and res['finite'] and np.array_equal(got, want))
    if not res['array_equal'] and res['shape_equal']:
        ne = ~((got == want) | (np.isnan(got) & np.isnan(want)))
        bad = np.flatnonzero(ne | ~np.isfinite(got) | ~np.isfinite(want))
        res['n_diff'] = int(len(bad))
        if len(bad):
            i = int(bad[0])
            res['first_window'] = wids[i]
            res['first_abs_diff_mm'] = float(abs(got[i] - want[i])) if np.isfinite(got[i]) and np.isfinite(want[i]) else None
    res['equal_value_bit_pattern_differs'] = K0.bits_differ_equal_value(got, want) if res['shape_equal'] else None
    return res


def cmp_act(wids, got, want):
    got = np.asarray(got).astype(np.int64); want = np.asarray(want, dtype=np.int64)
    res = {'only_0_1': bool(np.isin(got, (0, 1)).all() and np.isin(want, (0, 1)).all()), 'shape_equal': got.shape == want.shape}
    res['array_equal'] = bool(res['only_0_1'] and res['shape_equal'] and np.array_equal(got, want))
    if not res['array_equal'] and res['shape_equal']:
        bad = np.flatnonzero(got != want)
        res['n_diff'] = int(len(bad))
        if len(bad):
            res['first_window'] = wids[int(bad[0])]
    return res


def cmp_chosen(new_list, ref_list):
    """Per outer fold: fold numbers exactly 0-4 and unique on both sides; full stored key set and every value equal
    (cl290_core.same_choice after cl244_run.strip; inf restored from repr; finite tau exact)."""
    nf = [x['outer_fold'] for x in new_list]; rf = [x['outer_fold'] for x in ref_list]
    res = {'folds_new_ok': sorted(nf) == list(range(N_FOLDS)) and len(set(nf)) == N_FOLDS,
           'folds_ref_ok': sorted(rf) == list(range(N_FOLDS)) and len(set(rf)) == N_FOLDS, 'per_fold': {}}
    if not (res['folds_new_ok'] and res['folds_ref_ok']):
        res['passed'] = False
        return res
    rb = {x['outer_fold']: x['chosen'] for x in ref_list}
    nb = {x['outer_fold']: R244.strip(x['chosen']) for x in new_list}
    ok = True
    for a in range(N_FOLDS):
        same = K0.same_choice(nb[a], rb[a])
        d = {'equal': bool(same)}
        if not same:
            d['keys_new_only'] = sorted(set(nb[a]) - set(rb[a])); d['keys_ref_only'] = sorted(set(rb[a]) - set(nb[a]))
            d['differing_keys'] = sorted(k for k in set(nb[a]) & set(rb[a]) if not K0.same_choice({k: nb[a][k]}, {k: rb[a][k]}))
        res['per_fold'][str(a)] = d
        ok &= bool(same)
    res['passed'] = bool(ok)
    return res


def compare_seed(wids, res, r259, r290, pf259, pf290_n6):
    """The nine pairs (gain and switch per window, chosen per fold) plus supplementary diagnostics."""
    out = {'pairs': {}, 'diagnostics_not_criterion': {}}
    for arm, col in REF259.items():
        out['pairs'][arm] = {'source': 'CL259', 'total': cmp_gain(wids, res.totals[col], gain_col(r259, 'total|' + col)),
                             'act': cmp_act(wids, res.acted[col], int_col(r259, 'act|' + col)),
                             'chosen': cmp_chosen(res.per_fold[col], pf259[col])}
    for arm, col in REF290.items():
        out['pairs'][arm] = {'source': 'CL290', 'total': cmp_gain(wids, res.totals[col], gain_col(r290, 'total|' + col)),
                             'act': cmp_act(wids, res.acted[col], int_col(r290, 'act|' + col))}
    out['M1_M2_inherited_N6_chosen_vs_CL290_SUMMARY'] = cmp_chosen(res.per_fold['N6|F0'], pf290_n6)
    for col in DIAG259:
        d = {'total': cmp_gain(wids, res.totals[col], gain_col(r259, 'total|' + col))}
        if col != 'baseline' and ('act|' + col) in r259[0]:
            d['act'] = cmp_act(wids, res.acted[col], int_col(r259, 'act|' + col))
        out['diagnostics_not_criterion'][col] = d
    ok = all(v['total']['array_equal'] and v['act']['array_equal'] and v.get('chosen', {'passed': True})['passed']
             for v in out['pairs'].values()) and out['M1_M2_inherited_N6_chosen_vs_CL290_SUMMARY']['passed']
    out['passed'] = bool(ok)
    return out


def write_reference_format(path, wids, fold, repl, res, names):
    """Per-window totals and switches in the CL259 / CL290 CSV format (repr(float), '' for non-finite, int switches)."""
    with open(path, 'x', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        cols = ['fold', 'replaceable'] + ['total|' + c for c in names] + ['act|' + c for c in names if c in res.acted]
        w.writerow(['window_id'] + cols)
        for k, wid in enumerate(wids):
            row = [wid, int(fold[k]), int(repl[k])]
            row += [repr(float(res.totals[c][k])) if np.isfinite(res.totals[c][k]) else '' for c in names]
            row += [int(res.acted[c][k]) for c in names if c in res.acted]
            w.writerow(row)


# ------------------------------------------------------------------------------------------------ main
def run(cfg, out_dir, mode, log, seed=None, outer_fold=None):
    from cl131 import ledger as L
    from cl131 import cache_build as CB
    from cl131.common import tools_sha256
    t_start = time.time()
    if os.path.exists(out_dir):
        raise SystemExit('%s exists' % out_dir)
    os.makedirs(out_dir)
    meta = {'mode': mode, 'started': now(), 'numpy': np.__version__,
            'env_threads': {k: os.environ.get(k) for k in ('OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'OPENBLAS_NUM_THREADS')},
            'workers': int(cfg['workers']), 'chunk': int(cfg['chunk'])}
    meta['files'] = check_files(cfg)
    if tools_sha256() != cfg['tools_sha256']:
        raise RuntimeError('tools_sha256')
    PC, dev = R290.load_dev_only(cfg)
    from cl162 import features_v1 as FV
    n = dev.n
    wids = list(dev.window_id)
    fold, day, v0, repl = dev.fold, dev.day, dev.v0, dev.repl
    with open(os.path.join(cfg['features'], 'eval_windows.csv'), newline='', encoding='utf-8') as f:
        ev = {r['window_id']: r for r in csv.DictReader(f)}
    Nw = np.array([int(ev[w]['N_w']) for w in wids], dtype=np.float64)
    Lw = dev.L.astype(np.float64)
    donor = K9.first_donor(P.stratum_p3(v0), day, v0, wids, repl)

    def keep_of(a):
        return dev.days_mask(set(range(len(dev.day_names))) - dev.fold_days(a))
    meta['keep_equals_fold_mask'] = all(bool(np.array_equal(keep_of(a), fold != a)) for a in range(N_FOLDS))
    if not meta['keep_equals_fold_mask']:
        raise RuntimeError('day-based keep differs from the fold mask')
    meta['counts'] = {'windows': n, 'replaceable': int(repl.sum()), 'donor_empty_pool': int(np.sum(repl & (donor < 0))),
                      'actions_own_14L': int(np.sum(C.K * dev.L[repl])),
                      'actions_donor_14L': int(sum(C.K * int(dev.L[d]) for d in donor[repl] if d >= 0))}
    systems = [int(x['system']) for x in cfg['seeds']]
    if mode == 'real' and systems != list(PC.SYSTEMS):
        raise RuntimeError('seed order')
    if mode in ('dry', 'timing'):
        systems = [int(seed)]
    folds_run = [int(outer_fold)] if mode == 'timing' else None
    refs = None
    if mode == 'real':
        refs = {}
        for name in ('cl259_summary', 'cl290_summary'):
            path, want = cfg['refs'][name]
            if R244.sha256_file(path) != want:
                raise RuntimeError('%s SHA' % name)
        for name in ('cl259_per_window', 'cl290_per_window'):
            for s, (path, want) in cfg['refs'][name].items():
                if R244.sha256_file(path) != want:
                    raise RuntimeError('%s %s SHA' % (name, s))
        with open(cfg['refs']['cl259_summary'][0], encoding='utf-8') as f:
            refs['pf259'] = json.load(f)['results']['per_fold']
        with open(cfg['refs']['cl290_summary'][0], encoding='utf-8') as f:
            refs['pf290'] = json.load(f)['results']['per_fold']
    save_json(os.path.join(out_dir, 'RUN_B_META.json'), meta)
    verdict = {'seeds': {}, 'passed': None}
    for sysv in systems:
        sd = [x for x in cfg['seeds'] if int(x['system']) == sysv][0]
        st = {'seconds': {}}
        t0 = time.time()
        aligned = None
        if mode == 'real':
            rows259 = read_csv_rows(cfg['refs']['cl259_per_window'][str(sysv)][0])
            rows290 = read_csv_rows(cfg['refs']['cl290_per_window'][str(sysv)][0])
            ident, a259, a290 = align_refs(wids, rows259, rows290)
            if ident['passed']:
                for nm, rr in (('CL259', a259), ('CL290', a290)):
                    ident['%s_fold_equal' % nm] = bool(np.array_equal(int_col(rr, 'fold'), fold))
                    ident['%s_replaceable_equal' % nm] = bool(np.array_equal(int_col(rr, 'replaceable'), repl.astype(np.int64)))
                ident['passed'] = all(ident[k] for k in ident if k.endswith('_equal') and k.startswith('CL'))
            save_json(os.path.join(out_dir, 'B_REF_IDENTITY_s%d.json' % sysv), ident)
            if not ident['passed']:
                verdict['seeds'][str(sysv)] = {'stopped_at': 'reference identity / fold / replaceable'}
                verdict['passed'] = False
                save_json(os.path.join(out_dir, 'B_VERDICT.json'), verdict)
                log('[cl298 B] STOP: reference identity for %d' % sysv)
                return 4
            aligned = (a259, a290)
        log('[cl298 B] %d ledger pass' % sysv)
        Y0, S0S, acts, n_act = ledger_pass(L, sd, dev, wids)
        st['seconds']['ledger'] = round(time.time() - t0, 1); t0 = time.time()
        st['actions_kept'] = n_act
        Xb, dfeat = R245.features(cfg, dev, FV, CB, Nw, Lw, S0S)
        st['ego_features_vs_feature_table_max_abs_diff'] = dfeat
        st['seconds']['features'] = round(time.time() - t0, 1); t0 = time.time()
        if mode == 'real':
            log('[cl298 B] %d opening authorised dev truth' % sysv)
            E, audit = read_truth_audited(cfg, sd, wids, out_dir, Y0)
            st['truth_audit'] = audit
        else:
            E = Y0 - dry_truth(Y0)
        st['seconds']['truth'] = round(time.time() - t0, 1); t0 = time.time()
        res = X8.score_ext(dev, Xb['rep'], Y0, E, acts, donor, PC, PC.agg3, keep_of, strict_tables=False,
                           external=None, n6_1se_units=None, workers=int(cfg['workers']), chunk=int(cfg['chunk']),
                           folds_run=folds_run, log=lambda m: log('[cl298 B] %d %s' % (sysv, m)))
        del E
        st['seconds']['core'] = round(time.time() - t0, 1)
        st['core_checks'] = res.checks
        if mode == 'timing':
            st['wall_seconds'] = round(time.time() - t_start, 1)
            save_json(os.path.join(out_dir, 'TIMING_B.json'), {'seed': sysv, 'outer_fold': outer_fold, 'stats': st, 'meta': meta})
            return 0
        names = ['baseline', 'C|F0', 'CG|F0', 'S|F0'] + list(X8.N_ARMS) + ['Sdonor|F0', 'M1', 'M2']
        write_reference_format(os.path.join(out_dir, 'PER_WINDOW_B_s%d.csv' % sysv), wids, fold, repl, res, names)
        save_json(os.path.join(out_dir, 'PARAMS_B_s%d.json' % sysv), {nm: res.per_fold[nm] for nm in names if nm in res.per_fold})
        if mode == 'real':
            a259, a290 = aligned
            cmpres = compare_seed(wids, res, a259, a290,
                                  {c: [x for x in refs['pf259'][str(sysv)][c]] for c in REF259.values()},
                                  refs['pf290'][str(sysv)]['N6|F0'])
        else:
            cmpres = dry_comparator(out_dir, wids, fold, repl, res, sysv)
        cmpres['stats'] = st
        save_json(os.path.join(out_dir, 'B_CHECK_s%d.json' % sysv), cmpres)
        verdict['seeds'][str(sysv)] = {'passed': cmpres['passed']}
        log('[cl298 B] %d compared: passed=%s' % (sysv, cmpres['passed']))
        if not cmpres['passed']:
            verdict['passed'] = False
            save_json(os.path.join(out_dir, 'B_VERDICT.json'), verdict)
            log('[cl298 B] STOP at seed %d' % sysv)
            return 4
        del acts, Y0, res
    verdict['passed'] = True
    verdict['finished'] = now()
    verdict['wall_seconds'] = round(time.time() - t_start, 1)
    save_json(os.path.join(out_dir, 'B_VERDICT.json'), verdict)
    return 0


def dry_comparator(out_dir, wids, fold, repl, res, sysv):
    """Synthetic rehearsal of the comparator: self-written references must pass; single perturbations must fail at
    the planted window / fold / key."""
    names = ['baseline', 'C|F0', 'CG|F0', 'S|F0'] + list(X8.N_ARMS) + ['Sdonor|F0', 'M1', 'M2']
    p = os.path.join(out_dir, 'DRY_SELF_REF_s%d.csv' % sysv)
    write_reference_format(p, wids, fold, repl, res, names)
    rows = read_csv_rows(p)
    pf = json.loads(json.dumps(R244.strip(res.per_fold)))
    ident, a259, a290 = align_refs(wids, rows, rows)
    out = {'self': compare_seed(wids, res, a259, a290, {c: pf[c] for c in REF259.values()}, pf['N6|F0'])}
    # perturbations
    k = int(np.flatnonzero(res.acted['N6|F0'])[0]) if res.acted['N6|F0'].any() else 0
    rows_t = [dict(r) for r in a259]
    rows_t[k]['total|N6|F0'] = repr(float(np.nextafter(float(rows_t[k]['total|N6|F0']), np.inf)))
    rows_a = [dict(r) for r in a290]
    rows_a[k]['act|M2'] = str(1 - int(rows_a[k]['act|M2']))
    pf_c = json.loads(json.dumps(pf))
    t = pf_c['N5|F0'][3]['chosen']['tau']
    pf_c['N5|F0'][3]['chosen']['tau'] = float(np.nextafter(float(t), np.inf)) if isinstance(t, (int, float)) and math.isfinite(t) else -1.0
    pf_n = json.loads(json.dumps(pf))
    pf_n['N6|F0'][2]['chosen']['U'] = float(np.nextafter(float(pf_n['N6|F0'][2]['chosen']['U']), -np.inf))
    pert = {'total_N6_one_ulp': compare_seed(wids, res, rows_t, a290, {c: pf[c] for c in REF259.values()}, pf['N6|F0']),
            'act_M2_flip': compare_seed(wids, res, a259, rows_a, {c: pf[c] for c in REF259.values()}, pf['N6|F0']),
            'tau_N5_fold3': compare_seed(wids, res, a259, a290, {c: pf_c[c] for c in REF259.values()}, pf['N6|F0']),
            'U_N6_fold2_CL290': compare_seed(wids, res, a259, a290, {c: pf[c] for c in REF259.values()}, pf_n['N6|F0'])}
    det = {'total_N6_one_ulp': (not pert['total_N6_one_ulp']['passed']) and
           pert['total_N6_one_ulp']['pairs']['N6']['total'].get('first_window') == wids[k],
           'act_M2_flip': (not pert['act_M2_flip']['passed']) and pert['act_M2_flip']['pairs']['M2']['act'].get('first_window') == wids[k],
           'tau_N5_fold3': (not pert['tau_N5_fold3']['passed']) and not pert['tau_N5_fold3']['pairs']['N5']['chosen']['per_fold']['3']['equal'],
           'U_N6_fold2_CL290': (not pert['U_N6_fold2_CL290']['passed']) and
           not pert['U_N6_fold2_CL290']['M1_M2_inherited_N6_chosen_vs_CL290_SUMMARY']['per_fold']['2']['equal']}
    out['perturbations_detected'] = det
    out['identity_self'] = ident
    out['passed'] = bool(out['self']['passed'] and all(det.values()) and ident['passed'])
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('mode', choices=('real', 'dry', 'timing'))
    ap.add_argument('--config', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--seed', type=int)
    ap.add_argument('--outer-fold', type=int)
    a = ap.parse_args(argv)
    with open(a.config, encoding='utf-8') as f:
        cfg = json.load(f)
    lg = lambda s: print('%s %s' % (now(), s), file=sys.stderr, flush=True)  # noqa: E731
    try:
        return run(cfg, a.out, a.mode, lg, a.seed, a.outer_fold)
    except X8.ResourceStop as e:
        lg('[cl298 B] STOP (resource): %s' % e)
        return 5


if __name__ == '__main__':
    sys.exit(main())
