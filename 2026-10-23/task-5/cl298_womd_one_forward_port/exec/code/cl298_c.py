"""CL298 part C (SPEC_CL298_v0_2.md section 6): WOMD STAND-IN dry runs of every specified arm on the same stand-in
scenarios, seeds 20261006 / 20261007.  STAND-IN, 仅验证流程，无科学含义.  No WOMD evaluation truth is read, listed or
referenced: the only truth is the CL279 stand-in (constant velocity from the last two valid ego history points plus the
fixed PCG64 noise, stand_in.stand_in_truth).  Outputs go to a new directory of this task only.

Modes: run (RUN_1, RUN_2, RELABEL with the fold renaming [2, 4, 1, 0, 3]; byte and relabel checks); timing (one seed, one
outer fold, no output other than TIMING_C.json).
"""
import argparse
import csv
import datetime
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
import cl244_run as R244  # noqa: E402
import cl253_core as K5  # noqa: E402
import cl259_core as K9  # noqa: E402
import cl298_core as X8  # noqa: E402

TAG = 'STAND-IN'
NOTE = 'STAND-IN，仅验证流程，无科学含义'
FLAG = X8.UNFROZEN
LEVEL = 0.9875
PERM = np.array([2, 4, 1, 0, 3])
ARM_LABEL = {'C|F0': 'C(F0)', 'CG|F0': 'CG(F0)', 'S|F0': 'S(F0)', 'N1|F0': 'N1(F0)', 'N2|F0': 'N2(F0)', 'N3|F0': 'N3(F0)',
             'N4|F0': 'N4(F0)', 'N5|F0': 'N5(F0)', 'N6|F0': 'N6(F0)', 'Sdonor|F0': 'S_donor(F0)', 'M1': 'M1', 'M2': 'M2',
             'N6-1se': 'N6-1se〔%s〕' % FLAG}
ENDPOINTS = (('W1', '次要', 'S(F0)-C-eval'), ('W2', '关键次要', 'S(F0)-N6(F0)'), ('W3', '次要', 'C-train-S0'),
             ('W4', '主正面', 'N6(F0)-C-eval'))
PAIRS = ('N6(F0)-M1', 'M2-C-eval', 'N6(F0)-M2', 'N6-1se〔%s〕-N6(F0)' % FLAG)
STATES = {'jia': '甲', 'yi': '乙', 'bing': '丙', 'ding': '丁', 'wu': '戊'}
READ_W = {'jia': '收益为正（带不含 0），点值达到 Δ_W。带下端可以低于 Δ_W。',
          'yi': '收益为正，点值低于 Δ_W；带不排除 ≥Δ_W。',
          'bing': '收益为正，带上端低于 Δ_W：有收益，但小于 Δ_W。',
          'ding': '带含 0 或整个带在 0 以下，带上端低于 Δ_W：没有显示出收益，≥Δ_W 的收益被排除。',
          'wu': '分辨不了。'}
READ_W2 = {'jia': 'S 高于 N6（带不含 0），点值达到 Δ_W。',
           'yi': 'S 高于 N6，点值低于 Δ_W；≥Δ_W 的优势没有排除。',
           'bing': 'S 高于 N6，但优势的上界低于 Δ_W。',
           'ding': 'S 相对 N6 的优势的上界低于 Δ_W。',
           'wu': '分辨不了。'}


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')


def log(msg):
    print('%s %s %s' % (now(), TAG, msg), file=sys.stderr, flush=True)


def save_json(path, value):
    with open(path, 'x', encoding='utf-8') as f:
        json.dump({TAG: R244.strip(value)}, f, allow_nan=False, sort_keys=True, indent=1, ensure_ascii=False)
        f.write('\n')


def sha(path):
    return R244.sha256_file(path)


# ------------------------------------------------------------------------------------------------ inputs
def load_seed(SI, AD, cfg, cache, dev, pos, offsets, common, ctx, seed, truth):
    """Full-axis Top-1 actions of every final scenario of one seed (ledger shard SHA checked per file), cross-checked
    against the CL279 compact Trajectories; the S0 feature rows; y0 - y with the stand-in truth."""
    from features import S0_NAMES, assemble
    feat_dir = cfg['womd_feature_dir']
    summary = AD.read_csv(os.path.join(feat_dir, 'FEATURES_WOMD_S0_s%d.csv' % seed))
    if [r['scenario_id'] for r in summary] != cache.ids:
        raise ValueError('%s S0 features do not align for %d' % (TAG, seed))
    summary = np.array([[float(summary[p][name]) for name in S0_NAMES] for p in pos])
    _, rep = assemble(common, ctx, summary, dev.repl)
    X = np.full((dev.n, rep.shape[1]), np.nan)
    X[np.flatnonzero(dev.repl)] = rep
    ledger = AD.WomdLedger(seed, cache)
    n = dev.n
    Y0 = np.empty((n, 30, 2))
    acts = {}
    n_act = 0
    for i, (p, l_w) in enumerate(zip(pos, dev.L)):
        arrays = ledger.load(int(p))
        compact = AD.Trajectories.from_shard(arrays, int(l_w), int(offsets[p]))
        kind = np.asarray(arrays['a_type']).astype(np.int64)
        s0 = AD.s0_index(arrays)
        Y, kk = C.top1_xy(arrays['traj'], arrays['probs'])
        if not np.array_equal(kk, arrays['top1']):
            raise ValueError('%s Top-1 mode differs from the stored top1 at %d' % (TAG, p))
        sw = kind == C.A_REP
        if Y[s0].tobytes() != compact.s0.tobytes() or Y[sw].tobytes() != compact.replacements.tobytes():
            raise ValueError('%s full action axis differs from the CL279 compact arrays at %d' % (TAG, p))
        Y0[i] = Y[s0]
        if dev.repl[i]:
            Mk = np.asarray(arrays['traj'][s0])[:, :30, :2].astype(np.float64)
            k0 = int(kk[s0])
            if not np.array_equal(Y[s0], Mk[k0]):
                raise ValueError('%s S0 Top-1 differs from native mode k0 at %d' % (TAG, p))
            acts[i] = {'Y': Y, 'kind': kind, 'M6': Mk, 'k0': k0, 'row_offset': int(offsets[p])}
            n_act += len(Y)
    y = np.stack([truth[w] for w in dev.window_id])
    return X, Y0, Y0 - y, C.ade_mm(Y0, y), acts, n_act


# ------------------------------------------------------------------------------------------------ one seed
def run_seed(SI, AD, cfg, cache, dev, pos, offsets, common, ctx, seed, truth, donor, folds_run=None):
    st = {'seconds': {}}
    t0 = time.time()
    X, Y0, E, s0_ade, acts, n_act = load_seed(SI, AD, cfg, cache, dev, pos, offsets, common, ctx, seed, truth)
    st['seconds']['ledger'] = round(time.time() - t0, 1); st['actions_kept'] = n_act
    t0 = time.time()
    external = SI.synthetic_table(dev.v0, E)
    from cl162 import core as PC

    def keep_of(a):
        return ~np.isin(dev.fold, [a])
    res = X8.score_ext(dev, X, Y0, E, acts, donor, PC, SI.scenario_agg, keep_of, strict_tables=True,
                       external=external, n6_1se_units=X8.scenario_units, workers=int(cfg['workers']),
                       chunk=int(cfg['chunk']), folds_run=folds_run, log=lambda m: log('%d %s' % (seed, m)))
    st['seconds']['core'] = round(time.time() - t0, 1)
    st['core_checks'] = res.checks
    if folds_run is not None:
        return None, st
    del E, acts
    G = res.baseline
    arrays = {'S0_ADE': s0_ade, 'C-train-S0': res.external, 'C-eval-S0': G, 'C-eval-C-train': G - res.external}
    for arm, lab in ARM_LABEL.items():
        arrays['%s-C-eval' % lab] = res.increments[arm]
        arrays['%s-S0' % lab] = res.totals[arm]
        arrays['%s_act' % lab] = res.acted[arm].astype(np.int64)
    rep_row = np.full(dev.n, -1, dtype=np.int64)
    on = np.flatnonzero(res.acted['S|F0'])
    for i in on:
        rep_row[i] = _row_offsets[int(i)] + int(res.s_choice[i])
    arrays['S(F0)_replacement_row'] = rep_row
    T = res.totals
    arrays['W1:S(F0)-C-eval'] = res.increments['S|F0']
    arrays['W2:S(F0)-N6(F0)'] = T['S|F0'] - T['N6|F0']
    arrays['W3:C-train-S0'] = res.external
    arrays['W4:N6(F0)-C-eval'] = res.increments['N6|F0']
    arrays['N6(F0)-M1'] = T['N6|F0'] - T['M1']
    arrays['M2-C-eval'] = res.increments['M2']
    arrays['N6(F0)-M2'] = T['N6|F0'] - T['M2']
    arrays['N6-1se〔%s〕-N6(F0)' % FLAG] = T['N6-1se'] - T['N6|F0']
    checks = seed_checks(SI, dev, res, arrays)
    params = {ARM_LABEL[arm]: res.per_fold[arm] for arm in ARM_LABEL if arm in res.per_fold}
    return {'arrays': arrays, 'params': params, 'checks': checks}, st


_row_offsets = {}


def seed_checks(SI, dev, res, arrays):
    repl = dev.repl
    out = {}
    out['all_finite'] = bool(all(np.isfinite(np.asarray(v, dtype=np.float64)).all() for v in arrays.values()))
    out['acts_only_replaceable'] = {ARM_LABEL[a]: bool(not np.any(res.acted[a] & ~repl)) for a in ARM_LABEL}
    out['C_acts_exactly_replaceable'] = bool(np.array_equal(res.acted['C|F0'], repl))
    out['gated_zero_when_not_acting'] = {ARM_LABEL[a]: bool(not np.any(res.increments[a][~res.acted[a]] != 0))
                                         for a in X8.GATED}
    out['C_zero_on_non_replaceable'] = bool(not np.any(res.increments['C|F0'][~repl] != 0))
    out['total_equals_Gc_on_non_replaceable'] = {ARM_LABEL[a]: bool(np.array_equal(res.totals[a][~repl], res.baseline[~repl]))
                                                 for a in ARM_LABEL}
    out['C_train_zero_below_0.5'] = bool(not np.any(res.external[dev.v0 < 0.5] != 0))
    worst = 0.0
    for k, v in arrays.items():
        if k.endswith('_act') or k == 'S(F0)_replacement_row':
            continue
        worst = max(worst, abs(float(sum(v) / dev.n) - SI.scenario_agg(dev, v)['mean']))
    out['scene_mean_direct_vs_adapter_max_abs_mm'] = worst
    out['scene_mean_within_1e-9'] = bool(worst <= 1e-9)
    out['N_forced_not_acting_outer_windows'] = res.checks.get('N_forced_not_acting_outer_windows')
    ok = (out['all_finite'] and all(out['acts_only_replaceable'].values()) and out['C_acts_exactly_replaceable'] and
          all(out['gated_zero_when_not_acting'].values()) and out['C_zero_on_non_replaceable'] and
          all(out['total_equals_Gc_on_non_replaceable'].values()) and out['C_train_zero_below_0.5'] and
          out['scene_mean_within_1e-9'])
    out['passed'] = bool(ok)
    return out


# ------------------------------------------------------------------------------------------------ summary
def reading_endpoint(name, st, high):
    if st is None:
        return {'state': 'NA', 'reading': '无法判定'}
    text = (READ_W2 if name == 'W2' else READ_W)[st]
    if st == 'ding' and high < 0:
        text += ' N6 高于 S。' if name == 'W2' else ' 该策略比它的参照差。'
    return {'state': STATES[st], 'reading': text}


def reading_pair(name, row):
    lo, hi = row['low'], row['high']
    if not all(isinstance(x, float) and math.isfinite(x) for x in (row['point'], lo, hi)):
        return 'NA'
    if name == 'N6(F0)-M1':
        return ('在相同的出手窗口与步长下，层主轴方向的收益高于 r̂ 的完整方向' if lo > 0 else
                ('完整方向的收益更高' if hi < 0 else '未分出'))
    if name == 'M2-C-eval':
        return ('用供体窗口的预测照 N6 的规则走，相对 C-eval 是亏的' if hi < 0 else
                ('这个供体预测的策略相对 C-eval 有收益' if lo > 0 else '未分出'))
    return None


def summarize(SI, dev, results):
    seeds = list(results)
    draws = np.random.Generator(np.random.PCG64(20261115)).integers(0, dev.n, size=(2000, dev.n))
    same = {k: np.mean([results[s]['arrays'][k] for s in seeds], axis=0)
            for k in results[seeds[0]]['arrays'] if not k.endswith('_act') and k != 'S(F0)_replacement_row'}
    delta = 0.01 * SI.scenario_agg(dev, same['S0_ADE'])['mean']          # fixed before any band or state
    desc_keys = (['C-train-S0', 'C-eval-S0', 'C-eval-C-train'] + ['%s-C-eval' % ARM_LABEL[a] for a in ARM_LABEL])
    out = {'note': NOTE, 'delta_W_mm': delta, 'level': LEVEL, 'level_note': '名义、描述性 98.75%',
           'resampling': 'Generator(PCG64(20261115)).integers(0, n, size=(2000, n)); same indices for both seeds and every pair',
           'scenarios': dev.n, 'endpoints': {}, 'descriptive_pairs': {}, 'descriptive_increments': {}}
    for name, role, key in ENDPOINTS:
        col = '%s:%s' % (name, key)
        avg = SI.estimate(dev, same[col], draws, LEVEL)
        st = K5.state(avg['point'], avg['low'], avg['high'], delta)
        row = {'role': role, 'quantity': key, 'two_seed_average': avg, **reading_endpoint(name, st, avg['high']),
               'per_seed_descriptive': {str(s): SI.estimate(dev, results[s]['arrays'][col], draws, LEVEL) for s in seeds}}
        out['endpoints'][name] = row
    for name in PAIRS:
        avg = SI.estimate(dev, same[name], draws, LEVEL)
        row = {'two_seed_average': avg, 'per_seed_descriptive': {str(s): SI.estimate(dev, results[s]['arrays'][name], draws, LEVEL) for s in seeds}}
        r = reading_pair(name, avg)
        if r is not None:
            row['reading'] = r
        else:
            row['reading'] = '只报点值与带，不设读法'
        if FLAG in name:
            row['flag'] = FLAG
        out['descriptive_pairs'][name] = row
    for k in desc_keys:
        row = {'two_seed_average': SI.estimate(dev, same[k], draws, LEVEL),
               'per_seed_descriptive': {str(s): SI.estimate(dev, results[s]['arrays'][k], draws, LEVEL) for s in seeds}}
        if FLAG in k:
            row['flag'] = FLAG
        out['descriptive_increments'][k] = row
    finite = all(math.isfinite(v) for grp in ('endpoints', 'descriptive_pairs', 'descriptive_increments')
                 for row in out[grp].values() for e in [row['two_seed_average']] + list(row['per_seed_descriptive'].values())
                 for v in (e['point'], e['low'], e['high']))
    out['all_points_and_bands_finite'] = bool(finite)
    return out


# ------------------------------------------------------------------------------------------------ attempts
def attempt(SI, AD, cfg, folder, relabel=None):
    t_a = time.time()
    cache = AD.WomdCache()
    truth = SI.stand_in_truth(cache, set(cache.ids))
    dev, common, ctx, pos, offsets = AD.select_womd_history(AD.Path(cfg['womd_feature_dir']), cache, set(truth))
    if relabel is not None:
        dev.fold = relabel[dev.fold]
    donor = K9.first_donor(P.stratum_p3(dev.v0), dev.day, dev.v0, list(dev.window_id), dev.repl)
    _row_offsets.clear()
    _row_offsets.update({i: int(offsets[p]) for i, p in enumerate(pos)})
    os.makedirs(folder)
    results, info = {}, {'seconds': {}, 'seed_stats': {}}
    for seed in cfg['womd_seeds']:
        log('%s seed %d starting, %d scenarios' % (os.path.basename(folder), seed, dev.n))
        r, st = run_seed(SI, AD, cfg, cache, dev, pos, offsets, common, ctx, seed, truth, donor)
        info['seed_stats'][str(seed)] = st
        if not r['checks']['passed']:
            raise RuntimeError('%s seed %d failed the per-seed checks: %s' % (TAG, seed, json.dumps(R244.strip(r['checks']))))
        cols = ('scenario_id', 'superset_index', 'fold') + tuple(r['arrays'])
        with open(os.path.join(folder, '%s_PER_WINDOW_s%d.csv' % (TAG, seed)), 'x', newline='', encoding='utf-8') as f:
            w = csv.writer(f, lineterminator='\n')
            w.writerow(['%s|%s' % (TAG, c) for c in cols])
            for i in range(dev.n):
                row = [dev.window_id[i], int(dev.superset_index[i]), int(dev.fold[i])]
                for v in r['arrays'].values():
                    x = v[i]
                    row.append(int(x) if isinstance(x, (np.integer, int)) else repr(float(x)))
                w.writerow(row)
        save_json(os.path.join(folder, '%s_PARAMS_s%d.json' % (TAG, seed)), {'note': NOTE, 'N6-1se_flag': FLAG, 'per_fold': r['params']})
        save_json(os.path.join(folder, '%s_SEED_CHECKS_s%d.json' % (TAG, seed)), r['checks'])
        results[seed] = r
        log('%s seed %d passed the per-seed checks' % (os.path.basename(folder), seed))
    summary = summarize(SI, dev, results)
    summary.update(cv_excluded=len(cache.ids) - dev.n, replaceable=int(dev.repl.sum()),
                   donor_empty_pool=int(np.sum(dev.repl & (donor < 0))))
    save_json(os.path.join(folder, '%s_SUMMARY.json' % TAG), summary)
    info['seconds']['attempt'] = round(time.time() - t_a, 1)
    return dev, results, summary, info


def compare_relabel(dev, original, rdev, relabeled):
    if list(dev.window_id) != list(rdev.window_id) or not np.array_equal(PERM[dev.fold], rdev.fold):
        raise ValueError('%s fold permutation changed the scenario alignment' % TAG)
    for seed, ref in original.items():
        now_ = relabeled[seed]
        for name, values in ref['arrays'].items():
            if np.asarray(values).tobytes() != np.asarray(now_['arrays'][name]).tobytes():
                lb = np.asarray(values).view(np.uint8).reshape(len(values), -1)
                rb = np.asarray(now_['arrays'][name]).view(np.uint8).reshape(len(values), -1)
                i = int(np.flatnonzero(np.any(lb != rb, axis=1))[0])
                raise ValueError('%s fold permutation differs for %d: %s, scenario ordinal %d' % (TAG, seed, name, i))
        for arm, lst in ref['params'].items():
            by_outer = {x['outer_fold']: x['chosen'] for x in now_['params'][arm]}
            for x in lst:
                if x['chosen'] != by_outer[int(PERM[x['outer_fold']])]:
                    raise ValueError('%s fold permutation changed the choice of %s, seed %d, fold %d' % (TAG, arm, seed, x['outer_fold']))
    return True


def fingerprints(folder):
    return {f: sha(os.path.join(folder, f)) for f in sorted(os.listdir(folder))}


def tags_ok(folder):
    """Every file name, CSV header column and JSON outer key carries STAND-IN; N6-1se columns carry the flag."""
    ok = True
    for f in sorted(os.listdir(folder)):
        ok &= TAG in f
        p = os.path.join(folder, f)
        if f.endswith('.csv'):
            with open(p, newline='', encoding='utf-8') as fh:
                head = next(csv.reader(fh))
            ok &= all(c.startswith(TAG + '|') for c in head)
            ok &= all(FLAG in c for c in head if 'N6-1se' in c)
        else:
            with open(p, encoding='utf-8') as fh:
                ok &= list(json.load(fh)) == [TAG]
    return bool(ok)


def main_run(cfg, out_root):
    import stand_in as SI
    import adapters as AD
    if os.path.exists(out_root):
        raise SystemExit('%s exists' % out_root)
    os.makedirs(out_root)
    t0 = time.time()
    SI.check_aggregation()
    info = {'started': now(), 'numpy': np.__version__, 'ten_scenario_test': True,
            'env_threads': {k: os.environ.get(k) for k in ('OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'OPENBLAS_NUM_THREADS')}}
    for name, (path, want) in sorted(cfg['womd_files'].items()):
        if sha(path) != want:
            raise RuntimeError('%s SHA differs' % name)
    folders = {nm: os.path.join(out_root, '%s_%s' % (TAG, nm)) for nm in ('RUN_1', 'RUN_2', 'RELABEL')}
    try:
        dev, original, summary, info['RUN_1'] = attempt(SI, AD, cfg, folders['RUN_1'])
        _, _, _, info['RUN_2'] = attempt(SI, AD, cfg, folders['RUN_2'])
        f1, f2 = fingerprints(folders['RUN_1']), fingerprints(folders['RUN_2'])
        if f1 != f2:
            raise RuntimeError('%s rerun bytes differ: %s' % (TAG, sorted(k for k in f1.keys() | f2.keys() if f1.get(k) != f2.get(k))))
        rdev, relabeled, _, info['RELABEL'] = attempt(SI, AD, cfg, folders['RELABEL'], PERM)
        compare_relabel(dev, original, rdev, relabeled)
        tag_check = {nm: tags_ok(p) for nm, p in folders.items()}
        checks = {'note': NOTE, 'byte_identical_RUN_1_RUN_2': True, 'relabel_identical_per_window_and_choices': True,
                  'fold_permutation': PERM.tolist(), 'ten_scenario_test': True, 'tags_complete': tag_check,
                  'per_seed_checks': {str(s): original[s]['checks'] for s in original},
                  'summary_all_finite': summary['all_points_and_bands_finite'],
                  'N6-1se_flag': FLAG,
                  'file_sha256': {nm: fingerprints(p) for nm, p in folders.items()}}
        checks['complete'] = bool(all(tag_check.values()) and summary['all_points_and_bands_finite'] and
                                  all(original[s]['checks']['passed'] for s in original))
        save_json(os.path.join(out_root, '%s_CHECKS.json' % TAG), checks)
        rc = 0 if checks['complete'] else 6
    except (X8.N6SEStop, X8.ResourceStop, ValueError, RuntimeError) as e:
        save_json(os.path.join(out_root, '%s_STOP.json' % TAG), {'error': type(e).__name__, 'message': str(e)[:4000]})
        log('STOP: %s: %s' % (type(e).__name__, str(e)[:500]))
        rc = 5 if isinstance(e, X8.ResourceStop) else 4
    info['finished'] = now(); info['wall_seconds'] = round(time.time() - t0, 1)
    save_json(os.path.join(out_root, '%s_RUNINFO.json' % TAG), info)
    return rc


def main_timing(cfg, out_root, seed, outer_fold):
    import stand_in as SI
    import adapters as AD
    os.makedirs(out_root)
    t0 = time.time()
    cache = AD.WomdCache()
    truth = SI.stand_in_truth(cache, set(cache.ids))
    t_truth = time.time() - t0
    dev, common, ctx, pos, offsets = AD.select_womd_history(AD.Path(cfg['womd_feature_dir']), cache, set(truth))
    t1 = time.time()
    donor = K9.first_donor(P.stratum_p3(dev.v0), dev.day, dev.v0, list(dev.window_id), dev.repl)
    t_donor = time.time() - t1
    _row_offsets.update({i: int(offsets[p]) for i, p in enumerate(pos)})
    _, st = run_seed(SI, AD, cfg, cache, dev, pos, offsets, common, ctx, seed, truth, donor, folds_run=[outer_fold])
    counts = {'scenarios': dev.n, 'replaceable': int(dev.repl.sum()), 'cv_excluded': len(cache.ids) - dev.n,
              'actions_own_14L': int(np.sum(C.K * dev.L[dev.repl])),
              'actions_donor_14L': int(sum(C.K * int(dev.L[d]) for d in donor[dev.repl] if d >= 0)),
              'donor_empty_pool': int(np.sum(dev.repl & (donor < 0)))}
    save_json(os.path.join(out_root, 'TIMING_C.json'), {'seed': seed, 'outer_fold': outer_fold, 'counts': counts,
                                                       'seconds_stand_in_truth': round(t_truth, 1),
                                                       'seconds_donor': round(t_donor, 1), 'stats': st,
                                                       'wall_seconds': round(time.time() - t0, 1)})
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('mode', choices=('run', 'timing'))
    ap.add_argument('--config', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--seed', type=int)
    ap.add_argument('--outer-fold', type=int)
    a = ap.parse_args(argv)
    with open(a.config, encoding='utf-8') as f:
        cfg = json.load(f)
    for f_, want in cfg['bound_code_sha256'].items():
        if sha(os.path.join(HERE, f_)) != want:
            raise RuntimeError('bound code %s differs' % f_)
    if a.mode == 'timing':
        return main_timing(cfg, a.out, a.seed, a.outer_fold)
    return main_run(cfg, a.out)


if __name__ == '__main__':
    sys.exit(main())
