"""CL298 v3: stubbed rehearsal of the C driver cl298_c.py (user ruling of 2026-11-19 on v3, conditions 2-3).

The shared core cl298_core.score_ext is replaced by a deterministic stub (stub_score_ext); no core statement runs.
Everything else the real C run executes runs as is: the WOMD history cache, the CL279 stand-in truth (constant
velocity plus fixed noise; no WOMD evaluation truth exists on this path), the feature / fold selection, first_donor and
the ledger pass of cl298_c.load_seed.  So dev, folds, replaceable flags, donors and row offsets are the real ones; only
the core's numbers are synthetic.  No nuPlan or WOMD evaluation truth, held-out or sealed set is opened.  Outputs go
only under the paths given by --out / --trace.  Not part of the frozen package (rehearsal tooling only).

Every executed line of cl298_c.py is recorded (sys.settrace restricted to that file).

  full    --code V --config C --out D --trace T   cl298_c.main(['run', ...]) with the stub core: RUN_1, RUN_2, RELABEL
  timing  --code V --config C --out D --trace T   cl298_c.main(['timing', ..., '--seed', S1, '--outer-fold', '0'])
  guards  --code V --config C --out D --trace T   failure branches and reading functions (inputs computed once, reused)
  cover   --code V --out F --trace NAME=T ...     executable-line coverage of cl298_c.py by step
"""
import argparse
import copy
import csv
import dis
import hashlib
import json
import math
import os
import runpy
import sys
import types
from types import SimpleNamespace

import numpy as np

C_PATH = None
LINES = set()
_seen = {}
STATE = {'variant': 'pass', 'calls': [], 'n_calls': 0}
PREPARE = None            # optional callable(D, SI, AD) installed by a local smoke script; never set on 241
ARMS = ('C|F0', 'CG|F0', 'S|F0', 'N1|F0', 'N2|F0', 'N3|F0', 'N4|F0', 'N5|F0', 'N6|F0', 'Sdonor|F0', 'M1', 'M2', 'N6-1se')
OWN = ('C|F0', 'CG|F0', 'S|F0', 'Sdonor|F0', 'N1|F0', 'N2|F0', 'N3|F0', 'N4|F0', 'N5|F0', 'N6|F0')
PERM = np.array([2, 4, 1, 0, 3])


# ------------------------------------------------------------------------------------------------ trace
def _local(frame, event, arg):
    if event == 'line':
        LINES.add(frame.f_lineno)
    return _local


def _global(frame, event, arg):
    fn = frame.f_code.co_filename
    hit = _seen.get(fn)
    if hit is None:
        hit = _seen[fn] = os.path.realpath(fn) == C_PATH
    if hit:
        LINES.add(frame.f_lineno)
        return _local
    return None


def start_trace():
    sys.settrace(_global)


def save_trace(path, extra):
    sys.settrace(None)
    with open(path, 'x', encoding='utf-8') as f:
        json.dump({'lines': sorted(LINES), **extra}, f, indent=1, sort_keys=True, ensure_ascii=False, default=str)


def log(m):
    print(m, file=sys.stderr, flush=True)


# ------------------------------------------------------------------------------------------------ stub core
def stub_score_ext(dev, X, Y0, E, acts, donor, pc, agg, keep_of, *, strict_tables, external=None, n6_1se_units=None,
                   workers=1, chunk=64, folds_run=None, log=print, _debug=None):
    """Same signature and return fields as cl298_core.score_ext; synthetic numbers.  Arrays depend on the scenario
    only (not on fold labels) and per-fold choices on the fold's scenario set only, so the driver's rerun and relabel
    checks must pass; variants plant one failure each."""
    import cl298_core as X8
    STATE['n_calls'] += 1
    v = STATE['variant']
    n = dev.n
    fold = np.asarray(dev.fold); repl = np.asarray(dev.repl, dtype=bool); v0 = np.asarray(dev.v0, dtype=np.float64)
    keys_ok = sorted(int(k) for k in acts) == [int(k) for k in np.flatnonzero(repl)]
    STATE['calls'].append({'n': int(n), 'folds_run': None if folds_run is None else [int(x) for x in folds_run],
                           'workers': workers, 'chunk': chunk, 'strict_tables': strict_tables,
                           'external_callable': callable(external), 'n6_1se_units_is_scenario_units': n6_1se_units is X8.scenario_units,
                           'acts_equal_replaceable': bool(keys_ok), 'X_shape': list(np.shape(X)), 'Y0_shape': list(np.shape(Y0)),
                           'E_sha256': hashlib.sha256(np.ascontiguousarray(E).tobytes()).hexdigest(),
                           'donor_len': int(len(donor)), 'pc_has_grid': hasattr(pc, 'grid_thresholds'),
                           'keep_of_0_ok': bool(np.array_equal(keep_of(0), ~np.isin(fold, [0]))), 'variant': v})
    if v == 'resource':
        raise X8.ResourceStop('stub: planted ResourceStop (rehearsal of the rc 5 branch)')
    if v == 'n6se':
        raise X8.N6SEStop('stub: planted N6SEStop (rehearsal of the N6-1se stop branch)')
    if not (E.shape == (n, 30, 2) and Y0.shape == (n, 30, 2) and np.isfinite(E).all() and keys_ok):
        raise ValueError('stub: error / S0 arrays or ledger actions do not match dev')
    folds = list(range(5)) if folds_run is None else [int(x) for x in folds_run]
    in_run = np.isin(fold, folds)
    g = np.sqrt((np.asarray(E, dtype=np.float64) ** 2).sum(-1)).mean(-1)
    Gc = 0.1 * g
    if v == 'rerun':
        Gc = Gc + 1e-3 * STATE['n_calls']
    ext = np.where(v0 >= 0.5, 0.05 * g, 0.0)
    idx = np.arange(n, dtype=np.int64)
    TOT, INC, ACT, PF = {'baseline': Gc}, {}, {}, {}
    for j, arm in enumerate(ARMS):
        if arm == 'N6-1se' and n6_1se_units is None:
            continue
        u = ((idx * 2654435761 + 7919 * (j + 1)) % 1000) / 1000.0
        if arm == 'C|F0':
            act = repl.copy()
            inc = np.where(repl & in_run, (u - 0.4) * 0.2 * g, 0.0)
        else:
            act = repl & in_run & (u < 0.25 + 0.04 * j)
            inc = np.where(act, (u - 0.3) * 0.3 * g, 0.0)
        if v == 'relabel_values' and arm == 'N6|F0':
            inc = np.where(act, inc + 1e-6 * fold, 0.0)
        if v == 'seedfail' and arm == 'N3|F0':
            act = act.copy(); act[int(np.flatnonzero(~repl)[0])] = True
        TOT[arm], INC[arm], ACT[arm] = Gc + inc, inc, act
    own = list(OWN) + (['N6-1se'] if n6_1se_units is not None else [])
    for arm in own:
        sels = []
        for a in folds:
            keep = keep_of(a)
            te = fold == a
            src = 'N6|F0' if arm == 'N6-1se' else arm
            U = agg(dev, INC[src], keep)['mean']
            cnt = int(np.sum(te & repl)); acted = int(np.sum(ACT[src] & te))
            tau = float('-inf') if (arm == 'CG|F0' and bool(te[0])) else np.float64(np.quantile(g[te], 0.5))
            if arm == 'C|F0':
                ch = {'alpha': 0.1, 'lam': 0.1, 'inner_U': U}
            else:
                ch = {'T': None, 'grid': 1 + cnt % 12, 'tau': tau, 'U': U, 'rate': acted / max(int(np.sum(te)), 1),
                      'acted': acted, 'S_size': cnt, 'alpha': 1.0}
                if arm in ('S|F0', 'CG|F0'):
                    ch['lam'] = 0.5
                elif arm == 'Sdonor|F0':
                    ch['lam'] = 'dir'
                elif arm == 'N5|F0':
                    ch.update(lam=0.5, b=150.0)
                else:
                    ch['p'] = 0.3
            if arm == 'N6-1se':
                z = np.where(keep, INC['N6|F0'], 0.0)
                zu = n6_1se_units(dev, z, keep)
                D = int(len(zu))
                se = float(np.std(zu, ddof=1) / math.sqrt(D))
                ch.update({'U_star': U, 'tau_star': tau, 'SE': se, 'D_units': D, 'agg_z_equals_U_star': True,
                           'flag': X8.UNFROZEN})
            if v == 'relabel_choice' and arm == 'S|F0':
                ch['stub_fold_label'] = int(a)
            sels.append({'outer_fold': a, 'chosen': ch})
        PF[arm] = sels
    jS = np.full(n, -1, dtype=np.int64); jS[ACT['S|F0']] = 1 + idx[ACT['S|F0']] % 9
    jD = np.full(n, -1, dtype=np.int64); jD[ACT['Sdonor|F0']] = 1 + idx[ACT['Sdonor|F0']] % 7
    chk = {'stub': True, 'rss_gb': {'end': X8.rss_gb()}, 'N6_layers_per_exclusion_set': {'min': 0, 'max': 0},
           'N_forced_not_acting_outer_windows': {a: 0 for a in X8.N_ARMS}, 'M1_acted_with_g_rhat_0_kept_c6': 0,
           'M2_windows_without_donor': int(np.sum(repl & (np.asarray(donor) < 0)))}
    return SimpleNamespace(baseline=Gc, external=ext, totals=TOT, increments=INC, acted=ACT, per_fold=PF,
                           s_choice=jS, donor_choice=jD, checks=chk)


# ------------------------------------------------------------------------------------------------ setup
def load(a):
    global C_PATH
    code = os.path.realpath(a.code)
    C_PATH = os.path.join(code, 'cl298_c.py')
    sys.path.insert(0, code)
    start_trace()
    import cl298_core as X8
    X8.score_ext = stub_score_ext
    import stand_in as SI
    import adapters as AD
    import cl298_c as D
    if os.path.realpath(D.__file__) != C_PATH or os.path.realpath(X8.__file__) != os.path.join(code, 'cl298_core.py'):
        raise RuntimeError('stub rehearsal: driver or core imported from an unexpected path')
    if PREPARE is not None:
        PREPARE(D, SI, AD)
    return D, SI, AD, X8


def rd_json(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def rd_csv(p):
    with open(p, newline='', encoding='utf-8') as f:
        return list(csv.reader(f))


def flag_scan(obj, flag, path=''):
    """Every dict key or string value naming N6-1se carries the flag (the key 'N6-1se_flag' must hold the flag)."""
    bad = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k == 'N6-1se_flag':
                if v != flag:
                    bad.append(path + '/' + k)
            elif 'N6-1se' in k and flag not in k:
                bad.append(path + '/' + k)
            bad += flag_scan(v, flag, path + '/' + k)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            bad += flag_scan(v, flag, '%s[%d]' % (path, i))
    elif isinstance(obj, str) and 'N6-1se' in obj and flag not in obj:
        bad.append(path)
    return bad


def finish(res, ok):
    res['checks'] = {k: bool(v) for k, v in ok.items()}
    res['passed'] = bool(ok) and all(ok.values())
    return res


# ------------------------------------------------------------------------------------------------ full
def verify_full(D, cfg, out, rc):
    TAG, FLAG = D.TAG, D.FLAG
    seeds = [int(s) for s in cfg['womd_seeds']]
    res = {'step': 'full', 'rc': rc, 'stub_calls': STATE['calls']}
    ok = {'rc_0': rc == 0}
    names = ('RUN_1', 'RUN_2', 'RELABEL')
    folders = {nm: os.path.join(out, '%s_%s' % (TAG, nm)) for nm in names}
    top = sorted(os.listdir(out)) if os.path.isdir(out) else []
    res['top_files'] = top
    ok['top_files'] = top == sorted(['%s_CHECKS.json' % TAG, '%s_RUNINFO.json' % TAG] + [os.path.basename(p) for p in folders.values()])
    expect = sorted(['%s_%s_s%d.%s' % (TAG, k, s, e) for s in seeds for k, e in (('PER_WINDOW', 'csv'), ('PARAMS', 'json'), ('SEED_CHECKS', 'json'))]
                    + ['%s_SUMMARY.json' % TAG])
    res['folder_files'] = {nm: (sorted(os.listdir(p)) if os.path.isdir(p) else None) for nm, p in folders.items()}
    ok['folder_files'] = all(v == expect for v in res['folder_files'].values())
    if not all(ok.values()):
        return finish(res, ok)
    chk = rd_json(os.path.join(out, '%s_CHECKS.json' % TAG))
    ok['checks_outer_key'] = list(chk) == [TAG]
    chk = chk[TAG]
    ok['checks_complete'] = chk['complete'] is True
    ok['checks_bytes'] = chk['byte_identical_RUN_1_RUN_2'] is True
    ok['checks_relabel'] = chk['relabel_identical_per_window_and_choices'] is True and chk['fold_permutation'] == PERM.tolist()
    ok['checks_tags'] = sorted(chk['tags_complete']) == sorted(names) and all(chk['tags_complete'].values())
    ok['checks_per_seed'] = sorted(chk['per_seed_checks']) == sorted(str(s) for s in seeds) and all(v['passed'] for v in chk['per_seed_checks'].values())
    ok['checks_summary_finite'] = chk['summary_all_finite'] is True
    ok['checks_flag'] = chk['N6-1se_flag'] == FLAG
    ok['checks_file_sha_listed'] = all(sorted(chk['file_sha256'][nm]) == expect for nm in names)
    calls = STATE['calls']
    ok['stub_6_calls'] = len(calls) == 6
    ok['stub_call_args'] = all(c['folds_run'] is None and c['workers'] == int(cfg['workers']) and c['chunk'] == int(cfg['chunk'])
                               and c['strict_tables'] is True and c['external_callable'] and c['n6_1se_units_is_scenario_units']
                               and c['acts_equal_replaceable'] and c['pc_has_grid'] and c['keep_of_0_ok'] for c in calls)
    if len(calls) == 6:
        e = [c['E_sha256'] for c in calls]
        ok['stub_inputs_reproducible'] = e[0] == e[2] == e[4] and e[1] == e[3] == e[5] and e[0] != e[1]
    for fname in expect:
        with open(os.path.join(folders['RUN_1'], fname), 'rb') as f1, open(os.path.join(folders['RUN_2'], fname), 'rb') as f2:
            ok['bytes_RUN_1_RUN_2_' + fname] = f1.read() == f2.read()
    labels = sorted(D.ARM_LABEL[x] for x in D.ARM_LABEL if x not in ('M1', 'M2'))
    res['params_labels'] = labels
    pf = {}
    for nm in names:
        for s in seeds:
            j = rd_json(os.path.join(folders[nm], '%s_PARAMS_s%d.json' % (TAG, s)))
            ok['params_outer_key_%s_%d' % (nm, s)] = list(j) == [TAG]
            p = j[TAG]
            pf[(nm, s)] = p['per_fold']
            ok['params_labels_%s_%d' % (nm, s)] = sorted(p['per_fold']) == labels
            ok['params_5_folds_%s_%d' % (nm, s)] = all(sorted(x['outer_fold'] for x in v) == list(range(5)) for v in p['per_fold'].values())
            ok['params_note_flag_%s_%d' % (nm, s)] = p['note'] == D.NOTE and p['N6-1se_flag'] == FLAG
            n6 = p['per_fold'].get('N6-1se〔%s〕' % FLAG, [])
            ok['params_n6se_chosen_flag_%s_%d' % (nm, s)] = len(n6) == 5 and all(x['chosen']['flag'] == FLAG for x in n6)
            ok['params_no_M1_M2_%s_%d' % (nm, s)] = 'M1' not in p['per_fold'] and 'M2' not in p['per_fold']
    for s in seeds:
        same = True
        for lab in labels:
            r1 = {x['outer_fold']: x['chosen'] for x in pf[('RUN_1', s)][lab]}
            rl = {x['outer_fold']: x['chosen'] for x in pf[('RELABEL', s)][lab]}
            same &= all(r1[f] == rl[int(PERM[f])] for f in range(5))
        ok['params_relabel_files_%d' % s] = same
    summ = rd_json(os.path.join(folders['RUN_1'], '%s_SUMMARY.json' % TAG))[TAG]
    n = int(summ['scenarios'])
    res['counts'] = {k: summ[k] for k in ('scenarios', 'replaceable', 'cv_excluded', 'donor_empty_pool')}
    for s in seeds:
        r1 = rd_csv(os.path.join(folders['RUN_1'], '%s_PER_WINDOW_s%d.csv' % (TAG, s)))
        rl = rd_csv(os.path.join(folders['RELABEL'], '%s_PER_WINDOW_s%d.csv' % (TAG, s)))
        h = r1[0]
        ok['csv_header_tags_%d' % s] = all(c.startswith(TAG + '|') for c in h) and all(FLAG in c for c in h if 'N6-1se' in c)
        ok['csv_rows_%d' % s] = len(r1) == n + 1 and len(rl) == n + 1 and rl[0] == h and all(len(r) == len(h) for r in r1)
        fi = h.index(TAG + '|fold')
        ok['csv_relabel_fold_%d' % s] = all(int(b[fi]) == int(PERM[int(a_[fi])]) for a_, b in zip(r1[1:], rl[1:]))
        ok['csv_relabel_rest_%d' % s] = all(a_[:fi] + a_[fi + 1:] == b[:fi] + b[fi + 1:] for a_, b in zip(r1[1:], rl[1:]))
        ia, ir = h.index(TAG + '|S(F0)_act'), h.index(TAG + '|S(F0)_replacement_row')
        ok['csv_replacement_row_%d' % s] = all((r[ia] == '1') == (int(r[ir]) >= 0) for r in r1[1:])
        res['csv_columns'] = len(h)
    ok['summary_note_level'] = summ['note'] == D.NOTE and summ['level'] == D.LEVEL
    ok['summary_delta'] = isinstance(summ['delta_W_mm'], float) and math.isfinite(summ['delta_W_mm']) and summ['delta_W_mm'] > 0
    ok['summary_endpoints'] = (sorted(summ['endpoints']) == ['W1', 'W2', 'W3', 'W4'] and
                               all(r['state'] in ('甲', '乙', '丙', '丁', '戊') and isinstance(r['reading'], str) and
                                   sorted(r['per_seed_descriptive']) == sorted(str(s) for s in seeds) for r in summ['endpoints'].values()))
    ok['summary_pairs'] = sorted(summ['descriptive_pairs']) == sorted(D.PAIRS) and summ['descriptive_pairs']['N6-1se〔%s〕-N6(F0)' % FLAG].get('flag') == FLAG
    ok['summary_increments'] = len(summ['descriptive_increments']) == 3 + len(D.ARM_LABEL) and summ['descriptive_increments']['N6-1se〔%s〕-C-eval' % FLAG].get('flag') == FLAG
    ok['summary_finite'] = summ['all_points_and_bands_finite'] is True
    res['summary_states'] = {k: v['state'] for k, v in summ['endpoints'].items()}
    ok['summary_relabel_equal'] = rd_json(os.path.join(folders['RELABEL'], '%s_SUMMARY.json' % TAG))[TAG] == summ
    ri = rd_json(os.path.join(out, '%s_RUNINFO.json' % TAG))
    ok['runinfo_outer_key'] = list(ri) == [TAG]
    ri = ri[TAG]
    ok['runinfo_fields'] = all(k in ri for k in ('started', 'finished', 'wall_seconds', 'RUN_1', 'RUN_2', 'RELABEL', 'numpy', 'env_threads'))
    ok['runinfo_seed_stats'] = all(sorted(ri[nm]['seed_stats']) == sorted(str(s) for s in seeds) and
                                   all(st['core_checks'].get('stub') is True for st in ri[nm]['seed_stats'].values()) for nm in names)
    bad = []
    for nm in names:
        for fname in expect:
            if fname.endswith('.json'):
                j = rd_json(os.path.join(folders[nm], fname))
                bad += ['%s/%s%s' % (nm, fname, b) for b in flag_scan(j, FLAG)]
                ok['outer_key_%s_%s' % (nm, fname)] = list(j) == [TAG]
    for fname in ('%s_CHECKS.json' % TAG, '%s_RUNINFO.json' % TAG):
        bad += ['%s%s' % (fname, b) for b in flag_scan(rd_json(os.path.join(out, fname)), FLAG)]
    res['flag_violations'] = bad
    ok['flag_scan'] = not bad
    ok['names_carry_tag'] = all(TAG in f for f in top) and all(TAG in f for v in res['folder_files'].values() for f in v)
    return finish(res, ok)


def full(a):
    D, SI, AD, X8 = load(a)
    STATE['variant'] = 'pass'
    with open(a.config, encoding='utf-8') as f:
        cfg = json.load(f)
    try:
        rc = D.main(['run', '--config', a.config, '--out', a.out])
    except BaseException as e:                       # recorded as a defect of the driver
        rc = 'exception %s: %s' % (type(e).__name__, str(e)[:2000])
    sys.settrace(None)
    res = verify_full(D, cfg, a.out, rc)
    save_trace(a.trace, res)
    log('stub full: passed=%s rc=%s' % (res['passed'], rc))
    return 0 if res['passed'] else 7


# ------------------------------------------------------------------------------------------------ timing
def timing(a):
    D, SI, AD, X8 = load(a)
    STATE['variant'] = 'pass'
    with open(a.config, encoding='utf-8') as f:
        cfg = json.load(f)
    s1 = int(cfg['womd_seeds'][0])
    try:
        rc = D.main(['timing', '--config', a.config, '--out', a.out, '--seed', str(s1), '--outer-fold', '0'])
    except BaseException as e:
        rc = 'exception %s: %s' % (type(e).__name__, str(e)[:2000])
    sys.settrace(None)
    res = {'step': 'timing', 'rc': rc, 'stub_calls': STATE['calls']}
    ok = {'rc_0': rc == 0}
    p = os.path.join(a.out, 'TIMING_C.json')
    ok['file'] = os.path.isdir(a.out) and sorted(os.listdir(a.out)) == ['TIMING_C.json']
    if ok['file']:
        j = rd_json(p)
        t = j.get(D.TAG, {})
        ok['outer_key'] = list(j) == [D.TAG]
        ok['seed_fold'] = t.get('seed') == s1 and t.get('outer_fold') == 0
        ok['counts'] = sorted(t.get('counts', {})) == sorted(['scenarios', 'replaceable', 'cv_excluded', 'actions_own_14L',
                                                              'actions_donor_14L', 'donor_empty_pool'])
        ok['stub_core'] = t.get('stats', {}).get('core_checks', {}).get('stub') is True
        res['counts'] = t.get('counts')
    ok['one_call_fold0'] = len(STATE['calls']) == 1 and STATE['calls'][0]['folds_run'] == [0]
    res = finish(res, ok)
    save_trace(a.trace, res)
    log('stub timing: passed=%s rc=%s' % (res['passed'], rc))
    return 0 if res['passed'] else 7


# ------------------------------------------------------------------------------------------------ guards
def memo_inputs(D, SI, AD):
    """Compute the real inputs once and reuse them per case (dev is copied, since the RELABEL attempt rebinds dev.fold)."""
    o_cache, o_truth, o_sel, o_load = AD.WomdCache, SI.stand_in_truth, AD.select_womd_history, D.load_seed
    M = {}

    def cache_():
        if 'cache' not in M:
            M['cache'] = o_cache()
        return M['cache']

    def truth_(cache, requested):
        if 'truth' not in M:
            M['truth'] = o_truth(cache, requested)
        return M['truth']

    def sel_(path, cache, ids):
        if 'sel' not in M:
            M['sel'] = o_sel(path, cache, ids)
        dev, common, ctx, pos, offsets = M['sel']
        return copy.deepcopy(dev), common, ctx, pos, offsets

    def load_(SI_, AD_, cfg, cache, dev, pos, offsets, common, ctx, seed, truth):
        if ('seed', seed) not in M:
            M[('seed', seed)] = o_load(SI_, AD_, cfg, cache, dev, pos, offsets, common, ctx, seed, truth)
        return M[('seed', seed)]
    AD.WomdCache, SI.stand_in_truth, AD.select_womd_history, D.load_seed = cache_, truth_, sel_, load_
    return M


def guards(a):
    D, SI, AD, X8 = load(a)
    TAG = D.TAG
    with open(a.config, encoding='utf-8') as f:
        cfg = json.load(f)
    os.makedirs(a.out)
    M = memo_inputs(D, SI, AD)
    out = {}

    def write_cfg(name, mutate):
        c = copy.deepcopy(cfg)
        mutate(c)
        p = os.path.join(a.out, 'config_%s.json' % name)
        with open(p, 'x', encoding='utf-8') as f:
            json.dump(c, f, indent=1, sort_keys=True)
        return p

    def run_case(name, variant, argv_cfg=None, pre_exist=False, as_script=False):
        STATE['variant'] = variant; STATE['calls'] = []; STATE['n_calls'] = 0
        d = os.path.join(a.out, name)
        if pre_exist:
            os.makedirs(d)
        argv = ['run', '--config', argv_cfg or a.config, '--out', d]
        err = None; rc = None
        try:
            if as_script:
                old = sys.argv
                sys.argv = [C_PATH] + argv
                try:
                    runpy.run_path(C_PATH, run_name='__main__')
                finally:
                    sys.argv = old
            else:
                rc = D.main(argv)
        except SystemExit as e:
            err = 'SystemExit: %s' % e
        except BaseException as e:
            err = '%s: %s' % (type(e).__name__, str(e)[:1000])
        r = {'variant': variant, 'rc': rc, 'error': err, 'n_stub_calls': STATE['n_calls'],
             'files': sorted(os.path.relpath(os.path.join(dp, f), d) for dp, _, fs in os.walk(d) for f in fs) if os.path.isdir(d) else None,
             'dirs': sorted(os.path.relpath(os.path.join(dp, x), d) for dp, ds, _ in os.walk(d) for x in ds) if os.path.isdir(d) else None}
        sp = os.path.join(d, '%s_STOP.json' % TAG)
        if os.path.exists(sp):
            r['stop'] = rd_json(sp)[TAG]
        r['runinfo'] = os.path.exists(os.path.join(d, '%s_RUNINFO.json' % TAG))
        return r

    def expect_stop(r, rc, err_type, text, files_extra=()):
        st = r.get('stop') or {}
        return {'rc': r['rc'] == rc, 'stop_type': st.get('error') == err_type, 'stop_text': text in st.get('message', ''),
                'runinfo': r['runinfo'] is True, 'no_exception': r['error'] is None,
                'no_checks_file': '%s_CHECKS.json' % TAG not in (r['files'] or [])}

    bad_sha = '0' * 64
    cases = []
    # 1  output root exists (line 338)
    r = run_case('out_exists', 'pass', pre_exist=True)
    cases.append(('out_exists', r, {'systemexit': (r['error'] or '').startswith('SystemExit') and 'exists' in r['error'],
                                    'nothing_written': r['files'] == [] and r['dirs'] == [], 'no_stub_call': r['n_stub_calls'] == 0}))
    # 2  WOMD input SHA differs (line 346, outside the try)
    p = write_cfg('womd_sha', lambda c: c['womd_files']['FOLDS_WOMD.csv'].__setitem__(1, bad_sha))
    r = run_case('womd_sha', 'pass', argv_cfg=p)
    cases.append(('womd_sha', r, {'raised': (r['error'] or '').startswith('RuntimeError') and 'FOLDS_WOMD.csv SHA differs' in r['error'],
                                  'root_empty': r['files'] == [] and r['dirs'] == [], 'no_stub_call': r['n_stub_calls'] == 0}))
    # 3  bound code differs, run as a script (lines 413, 420)
    p = write_cfg('bound_code', lambda c: c['bound_code_sha256'].__setitem__('cl298_c.py', bad_sha))
    r = run_case('bound_code_as_script', 'pass', argv_cfg=p, as_script=True)
    cases.append(('bound_code_as_script', r, {'raised': (r['error'] or '').startswith('RuntimeError') and 'bound code cl298_c.py differs' in r['error'],
                                              'root_not_created': r['files'] is None, 'no_stub_call': r['n_stub_calls'] == 0}))
    # 4  per-seed check fails (line 271 -> except, rc 4)
    r = run_case('seed_check_fails', 'seedfail')
    c4 = expect_stop(r, 4, 'RuntimeError', 'failed the per-seed checks')
    c4['stopped_at_first_seed'] = r['n_stub_calls'] == 1 and r['files'] == sorted(['%s_STOP.json' % TAG, '%s_RUNINFO.json' % TAG])
    cases.append(('seed_check_fails', r, c4))
    # 5  RUN_1 / RUN_2 bytes differ (line 353)
    r = run_case('rerun_differs', 'rerun')
    c5 = expect_stop(r, 4, 'RuntimeError', 'rerun bytes differ')
    c5['two_attempts_only'] = r['n_stub_calls'] == 4 and not any(x.startswith('%s_RELABEL' % TAG) for x in r['dirs'] or [])
    cases.append(('rerun_differs', r, c5))
    # 6  relabelled per-window values differ (lines 300-304)
    r = run_case('relabel_values_differ', 'relabel_values')
    c6 = expect_stop(r, 4, 'ValueError', 'fold permutation differs for')
    c6['names_array'] = 'N6(F0)-C-eval' in (r.get('stop') or {}).get('message', '')
    c6['three_attempts'] = r['n_stub_calls'] == 6
    cases.append(('relabel_values_differ', r, c6))
    # 7  relabelled choice differs (line 309)
    r = run_case('relabel_choice_differs', 'relabel_choice')
    c7 = expect_stop(r, 4, 'ValueError', 'fold permutation changed the choice of S(F0)')
    c7['three_attempts'] = r['n_stub_calls'] == 6
    cases.append(('relabel_choice_differs', r, c7))
    # 8  ResourceStop from the core (rc 5)
    r = run_case('resource_stop', 'resource')
    cases.append(('resource_stop', r, expect_stop(r, 5, 'ResourceStop', 'planted ResourceStop')))
    # 9  N6SEStop from the core (rc 4)
    r = run_case('n6se_stop', 'n6se')
    cases.append(('n6se_stop', r, expect_stop(r, 4, 'N6SEStop', 'planted N6SEStop')))
    for name, r, ok in cases:
        out[name] = finish(dict(r), ok)
    # 10 compare_relabel alignment guard (line 296), on the real dev
    dev0 = AD.select_womd_history(AD.Path(cfg['womd_feature_dir']), AD.WomdCache(), set(SI.stand_in_truth(AD.WomdCache(), set(AD.WomdCache().ids))))[0]
    u = {}
    for name in ('window_id', 'fold'):
        rdev = copy.deepcopy(dev0)
        rdev.fold = PERM[dev0.fold]
        if name == 'window_id':
            w = list(rdev.window_id); w[0], w[1] = w[1], w[0]; rdev.window_id = w
        else:
            rdev.fold = np.asarray(dev0.fold).copy()
        try:
            D.compare_relabel(dev0, {}, rdev, {})
            u['alignment_' + name] = 'no error'
        except ValueError as e:
            u['alignment_' + name] = 'ValueError: %s' % e
    rdev = copy.deepcopy(dev0); rdev.fold = PERM[dev0.fold]
    u['alignment_ok_empty'] = D.compare_relabel(dev0, {}, rdev, {})
    # 11 reading functions, every branch
    re_ = {}
    for name in ('W1', 'W2'):
        re_[name + '_None'] = D.reading_endpoint(name, None, 0.0)
        for st in ('jia', 'yi', 'bing', 'ding', 'wu'):
            re_['%s_%s_hi+' % (name, st)] = D.reading_endpoint(name, st, 1.0)
        re_[name + '_ding_hi-'] = D.reading_endpoint(name, 'ding', -1.0)
    rp = {}
    row = lambda p_, l_, h_: {'point': p_, 'low': l_, 'high': h_}
    for name in ('N6(F0)-M1', 'M2-C-eval'):
        rp[name + '_lo+'] = D.reading_pair(name, row(1.0, 0.5, 1.5))
        rp[name + '_hi-'] = D.reading_pair(name, row(-1.0, -1.5, -0.5))
        rp[name + '_mixed'] = D.reading_pair(name, row(0.0, -0.5, 0.5))
    rp['nonfinite'] = D.reading_pair('N6(F0)-M1', row(float('nan'), -0.5, 0.5))
    rp['other_pair'] = D.reading_pair('N6(F0)-M2', row(0.0, -0.5, 0.5))
    uo = {'alignment_window_id': u['alignment_window_id'].startswith('ValueError') and 'alignment' in u['alignment_window_id'],
          'alignment_fold': u['alignment_fold'].startswith('ValueError') and 'alignment' in u['alignment_fold'],
          'alignment_ok_empty': u['alignment_ok_empty'] is True,
          'endpoint_none': all(re_[n + '_None'] == {'state': 'NA', 'reading': '无法判定'} for n in ('W1', 'W2')),
          'endpoint_states': all(re_['%s_%s_hi+' % (n, s)]['state'] == D.STATES[s] for n in ('W1', 'W2') for s in D.STATES),
          'endpoint_ding_neg': re_['W2_ding_hi-']['reading'].endswith(' N6 高于 S。') and re_['W1_ding_hi-']['reading'].endswith(' 该策略比它的参照差。'),
          'pair_branches': (rp['N6(F0)-M1_lo+'].startswith('在相同') and rp['N6(F0)-M1_hi-'] == '完整方向的收益更高' and
                            rp['N6(F0)-M1_mixed'] == '未分出' and rp['M2-C-eval_hi-'].startswith('用供体') and
                            rp['M2-C-eval_lo+'].startswith('这个供体') and rp['M2-C-eval_mixed'] == '未分出'),
          'pair_nonfinite': rp['nonfinite'] == 'NA', 'pair_other_none': rp['other_pair'] is None}
    out['units'] = finish({'compare_relabel': u, 'reading_endpoint': re_, 'reading_pair': rp}, uo)
    sys.settrace(None)
    res = {'step': 'guards', 'cases': out, 'inputs_memoised': sorted(str(k) for k in M),
           'passed': all(v['passed'] for v in out.values())}
    save_trace(a.trace, res)
    log('stub guards: passed=%s' % res['passed'])
    return 0 if res['passed'] else 7


# ------------------------------------------------------------------------------------------------ cover
def cover(a):
    path = os.path.join(os.path.realpath(a.code), 'cl298_c.py')
    with open(path, encoding='utf-8') as f:
        src = f.read()
    lines = src.splitlines()
    code = compile(src, path, 'exec')
    exe = set()
    stack = [code]
    while stack:
        co = stack.pop()
        if hasattr(co, 'co_lines'):
            exe.update(l for _, _, l in co.co_lines() if l is not None)
        else:                                        # Python < 3.10 (local smoke only)
            exe.update(l for _, l in dis.findlinestarts(co))
        stack.extend(c for c in co.co_consts if isinstance(c, types.CodeType))
    by = {}
    for spec in a.trace:
        name, p = spec.split('=', 1)
        by.setdefault(name, set()).update(rd_json(p)['lines'])
    rows = [{'line': l, 'steps': sorted(k for k, v in by.items() if l in v), 'text': lines[l - 1].strip()[:160]} for l in sorted(exe)]
    after = [r for r in rows if r['line'] > 131]
    res = {'file': path, 'sha256': hashlib.sha256(src.encode('utf-8')).hexdigest(), 'executable_lines': len(exe),
           'after_131': len(after), 'after_131_not_executed': [r for r in after if not r['steps']],
           'up_to_131_not_executed': [r for r in rows if r['line'] <= 131 and not r['steps']], 'rows': rows}
    res['after_131_all_executed'] = not res['after_131_not_executed']
    with open(a.out, 'x', encoding='utf-8') as f:
        json.dump(res, f, indent=1, ensure_ascii=False)
    log('cover: %d executable lines after 131, %d not executed' % (len(after), len(res['after_131_not_executed'])))
    return 0 if res['after_131_all_executed'] else 7


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)
    for nm in ('full', 'timing', 'guards'):
        p = sub.add_parser(nm); p.add_argument('--code', required=True); p.add_argument('--config', required=True)
        p.add_argument('--out', required=True); p.add_argument('--trace', required=True)
    p = sub.add_parser('cover'); p.add_argument('--code', required=True); p.add_argument('--out', required=True)
    p.add_argument('--trace', nargs='+', required=True)
    a = ap.parse_args(argv)
    return {'full': full, 'timing': timing, 'guards': guards, 'cover': cover}[a.cmd](a)


if __name__ == '__main__':
    sys.exit(main())
