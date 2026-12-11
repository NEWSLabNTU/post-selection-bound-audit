"""CL436 stand-in end-to-end run (spec "Stand-in end-to-end run before final freeze", lines 458-475).

One invocation. Named synthetic cohorts go through the production entry (`python -m womdr.entry`, one process per seed,
then `joint`), each in its own run root. Comparisons use the independent references in ref_core.py / ref_step1a.py and the
reader's written outputs. Output: <root>/STANDIN_EVIDENCE.json (checks per comparison class, counts, boundary evidence).
"""
import argparse
import copy
import csv
import json
import math
import os
import shutil
import subprocess
import sys

import numpy as np

from standin import ref_core as RC
from standin import ref_step1a as RS
from standin.cohort import default_layout, make_cohort

SEEDS = (20261006, 20261007, 20261008)
TOL = 1e-9


def rd_json(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def entry(cpath, run, step, mode='standin', extra=(), env=None):
    args = [sys.executable, '-B', '-m', 'womdr.entry', '--config', cpath, '--mode', mode, '--root', run] + list(extra) + step
    p = subprocess.run(args, capture_output=True, text=True, env=env)
    return {'rc': p.returncode, 'tail': p.stdout[-300:], 'err_tail': p.stderr[-600:]}


def run_cohort(root, name, code, stages, seed_bias=None, options=None, extra=None, layout_n=160, joint=True,
               rng_seed=7, native_failures=2, layout=None, release=False, cohort_kw=None):
    from standin.dev_spine import bound_cfg
    from standin.cohort import make_release
    rng = np.random.Generator(np.random.PCG64(11))
    cdir = os.path.join(root, name)
    cfg = make_cohort(os.path.join(cdir, 'cohort'), layout or default_layout(rng, layout_n), seed_bias=seed_bias,
                      options=options, extra=extra, rng_seed=rng_seed, native_failures=native_failures,
                      **(cohort_kw or {}))
    cfg.update(bound_cfg(code))
    cfg['stages'] = stages
    cfg['task_root'] = os.path.dirname(os.path.realpath(root))          # the task-owned root (TMPDIR lives inside it)
    cpath = os.path.join(cdir, 'config.json')
    with open(cpath, 'x', encoding='utf-8') as f:
        json.dump(cfg, f, indent=1, ensure_ascii=False)
    with open(cpath, encoding='utf-8') as f:
        cfg = json.load(f)                                              # exactly what the entry will load
    run = os.path.join(cdir, 'run')
    rel_args, rel = [], None
    if release:
        rel = make_release(os.path.join(cdir, 'release'), cfg, os.path.realpath(run), code)
        rel_args = ['--release', rel[0], '--release-sha', rel[1]]
    res = {'seeds': {s: entry(cpath, run, ['seed', str(s)], extra=rel_args) for s in SEEDS}, 'release': rel}
    if joint:
        res['joint'] = entry(cpath, run, ['joint'])
    return cfg, cpath, run, res


def large_layout(n=600):
    """Item 11 defined branch and 12a empty donor pool: L in 1..6 (plus three L = 0), one lone static scene."""
    rng = np.random.Generator(np.random.PCG64(23))
    Ls = [0, 0, 0] + [int(x) for x in rng.integers(1, 7, size=n - 3)]
    v0 = [float(x) for x in rng.uniform(0.6, 12.0, size=n)]
    v0[0] = 0.2
    return [{'L': L, 'v0': v} for L, v in zip(Ls, v0)]


def status_of(run, s):
    p = os.path.join(run, 'seed', str(s), 'INPUT_STATUS.json')
    return rd_json(p) if os.path.exists(p) else None


def stop_of(run):
    p = os.path.join(run, 'run', 'STOP.json')
    return rd_json(p) if os.path.exists(p) else None


def close(a, b, tol=TOL):
    if a is None or b is None:
        return a is None and b is None
    return abs(float(a) - float(b)) <= tol                    # absolute (supplement 02 finding 18)


# ------------------------------------------------------------------------------------------------ classes
def cls_receipts_scalar(cfg, run, code):
    chk, cnt = {}, {}
    co = RC.Cohort(cfg)
    el, final_ref = co.eligibility()
    fin = rd_json(os.path.join(run, 'seed', str(SEEDS[0]), 'FINAL_IDS.json'))
    chk['eligibility_counts'] = all(fin['census'][k] == el[k] for k in ('C', 'F', 'cap', 'n'))
    chk['final_list_order'] = fin['ids'] == final_ref
    n_act = n_bit = 0
    for s in SEEDS:
        acts = RC.rd_csv(os.path.join(run, 'seed', str(s), 'original', 'actions.csv'))
        wins = {r['window_id']: r for r in RC.rd_csv(os.path.join(run, 'seed', str(s), 'original', 'windows.csv'))}
        winners = {r['scenario_id']: r for r in (json.loads(x) for x in open(os.path.join(run, 'seed', str(s),
                                                                                         'WINNERS.jsonl'), encoding='utf-8'))}
        by = {}
        for r in acts:
            by.setdefault(r['window_id'], []).append(r)
        mmc, gaps = [], []
        sc = {k: [] for k in ('E', 'H', 'W', 'Hdel', 'Hdelall', 'Hcomb', 'random_swap', 'order_mean',
                              'order_absolute_mean', 'order_max')}
        for w in final_ref:
            z = co.ledger(s, w)
            J, _ = RC.score_actions(z['traj'], z['probs'], co.truth[w][1])
            Lw, no = co.meta[w]['L_w'], co.meta[w]['n_occ']
            Dz = J[0] - J
            sw, de = z['a_type'] == 2, z['a_type'] == 1
            pmax = lambda v: max(0.0, float(v.max())) if len(v) else 0.0
            sc['E'].append(J[0])
            sc['H'].append(pmax(Dz[sw]))
            sc['W'].append(pmax(-Dz[sw]))
            sc['Hdel'].append(pmax(Dz[de]) if Lw >= 1 else 0.0)
            sc['Hdelall'].append(pmax(Dz[de]))
            sc['Hcomb'].append(pmax(Dz[sw | de]) if Lw >= 1 else 0.0)
            sc['random_swap'].append(math.fsum(Dz[sw].tolist()) / int(sw.sum()) if sw.any() else 0.0)
            if no:
                Jo, _ = RC.score_actions(z['order_traj'], z['order_probs'], co.truth[w][1])
                oj = J[0] - Jo
                sc['order_mean'].append(float(oj.mean()))
                sc['order_absolute_mean'].append(float(np.abs(oj).mean()))
                sc['order_max'].append(float(oj.max()))
            got = np.array([float(r['J_top1_mm']) for r in by[w]])
            n_act += len(J)
            n_bit += int(np.sum(J == got))
            D, H, Hd, best = RC.scene_oracles(J, z['a_type'], z['o_slot'], z['i_index'], co.meta[w]['cand_ids'],
                                              co.meta[w]['L_w'])
            chk.setdefault('H_Hdel_J0', True)
            chk['H_Hdel_J0'] &= close(H, float(wins[w]['H_w_mm'])) and close(J[0], float(wins[w]['J_S0_mm']))
            wr = winners[w]
            chk.setdefault('winners_tie_rule', True)
            chk['winners_tie_rule'] &= (best is None) == (wr['kind'] == 'abstain') and (
                best is None or (int(z['o_slot'][best]), int(z['i_index'][best])) == (wr['o_slot'], wr['i_index']))
            hist, hm = co.history(w)
            cv = RC.cv_ade(hist, hm, co.truth[w][1])
            if cv is not None:
                mmc.append(J[0] - cv)
            gaps.append(cv is None)
        agg = rd_json(os.path.join(run, 'seed', str(s), 'SEED_AGGREGATES.json'))
        st = agg['items_1_8']
        for k, v in sc.items():
            chk['item_%s_mean_n_%d' % (k, s)] = close(np.mean(v), st[k]['mean']) and st[k]['n'] == len(v)
        chk['E_mean_mm_%d' % s] = close(np.mean(sc['E']), agg['E_mean_mm'])
        g = agg['gate']
        chk['gate_point_%d' % s] = close(math.fsum(mmc) / len(mmc), g['point']) and g['n'] == len(mmc)
        chk['cv_unavailable_count_%d' % s] = agg['counts']['cv_unavailable'] == sum(gaps)
    cnt['actions_compared'] = n_act
    chk['action_ade_bitwise'] = n_act == n_bit
    return chk, cnt


def cls_fit_annotations(cfg, run):
    chk = {}
    co = RC.Cohort(cfg)
    _, final = co.eligibility()
    for s in SEEDS:
        st = rd_json(os.path.join(run, 'seed', str(s), 'SEED_AGGREGATES.json'))['items_1_8']
        r2, hr, u32, lab_in, lab_out_abs = [], [], [], [], []
        undefined_fit = 0
        for k, w in enumerate(final):
            m = co.meta[w]
            L = m['L_w']
            z = co.ledger(s, w)
            J, _ = RC.score_actions(z['traj'], z['probs'], co.truth[w][1])
            n_occ = m['n_occ']
            Dg = (J[0] - J[1 + n_occ:]).reshape(14, L) if L else None
            if L >= 2:
                f = RC.add_fit(Dg)
                if f['R2'] is not None:
                    r2.append(f['R2'])
                else:
                    undefined_fit += 1
                h = RC.holdout_r2(Dg, k)
                if h not in (None, 'unavailable'):
                    hr.append(h)
                if w in co.ann:
                    sel_in = np.array([o['track_id'] in co.ann[w] for o in co.stage0[w]['outside']])
                    sel_out = np.array([o['track_id'] in co.ann[w] for o in co.stage0[w]['context']])
                    v = RC.pair_prob(f['beta'], sel_in, 'in')
                    if v is not None:
                        lab_in.append(v)
                    v = RC.pair_prob(f['alpha'], sel_out, 'out', absolute=True)
                    if v is not None:
                        lab_out_abs.append(v)
            if L >= 32:
                u32.append(RC.u_alignment(Dg, k)['abstain_U32'])
        chk['R2_mean_%d' % s] = close(np.mean(r2), st['R2']['mean']) and st['R2']['n'] == len(r2)
        chk['holdout_R2_mean_%d' % s] = close(np.mean(hr), st['holdout_R2']['mean'])
        chk['R2_above_09_fraction_%d' % s] = close(np.mean([x > 0.9 for x in r2]), st['R2_above_09']['mean'])
        agg_c = rd_json(os.path.join(run, 'seed', str(s), 'SEED_AGGREGATES.json'))['counts']
        chk['full_fit_undefined_count_%d' % s] = agg_c['full_fit_undefined'] == undefined_fit
        chk['U32_abstain_mean_%d' % s] = close(np.mean(u32), st['alignment_abstain_U32']['mean'])
        chk['label_in_main_%d' % s] = close(np.mean(lab_in), st['label_in_main']['mean'])
        chk['label_out_absolute_formal_direction_%d' % s] = close(np.mean(lab_out_abs), st['label_out_absolute']['mean'])
    return chk


def cls_pair(cfg, run):
    chk = {}
    co = RC.Cohort(cfg)
    _, final = co.eligibility()
    for a, b in ((SEEDS[0], SEEDS[1]), (SEEDS[0], SEEDS[2]), (SEEDS[1], SEEDS[2])):
        v = rd_json(os.path.join(run, 'pair', '%d_%d_cl168' % (a, b), 'WRAPPER_VALUES.json'))['values']
        Ha, Hb, ga, gb, same, rep = [], [], [], [], 0, 0
        for w in final:
            za, Ja = RS.scene_scores(co, a, w)
            zb, Jb = RS.scene_scores(co, b, w)
            wa, wb = RS.winner(za, Ja, co.meta[w]['cand_ids']), RS.winner(zb, Jb, co.meta[w]['cand_ids'])
            Ha.append(RS.H_of(za, Ja))
            Hb.append(RS.H_of(zb, Jb))
            ga.append(RS.gain_at(zb, Jb, wa))
            gb.append(RS.gain_at(za, Ja, wb))
            if co.meta[w]['L_w'] >= 1:
                rep += 1
                same += int(wa is not None and wa == wb)
        repm = [co.meta[w]['L_w'] >= 1 for w in final]
        chk['T1_rep_%d_%d' % (a, b)] = close(RC.spearman(np.array(Ha)[repm], np.array(Hb)[repm]), v['T1|rep'])
        chk['T1_all_%d_%d' % (a, b)] = close(RC.spearman(np.array(Ha), np.array(Hb)), v['T1|all'])
        chk['T3_st_%d_%d' % (a, b)] = close(math.fsum(ga) / len(final), v['T3|st|mean'])
        chk['T3_ts_%d_%d' % (a, b)] = close(math.fsum(gb) / len(final), v['T3|ts|mean'])
        chk['T4_same_%d_%d' % (a, b)] = same == v['T4|same']
        v6 = rd_json(os.path.join(run, 'pair', '%d_%d_cl176' % (a, b), 'WRAPPER_VALUES.json'))['values']
        chk['CL176_sum5_equals_T3_%d_%d' % (a, b)] = close(v6['T2|23|sum5'], v['T3|st|mean']) and \
            close(v6['T2|32|sum5'], v['T3|ts|mean'])
    return chk


def cls_draws(cfg, run):
    chk = {}
    fin = rd_json(os.path.join(run, 'seed', str(SEEDS[0]), 'FINAL_IDS.json'))
    n = fin['n']
    pre = rd_json(os.path.join(run, 'shared', 'PREFIX_RECEIPT.json'))
    ref = RC.matrix_prefix(n).astype('<i8')
    chk['prefix_independent'] = pre['pass'] and RC.hashlib.sha256(ref.tobytes()).hexdigest() == pre['reference_sha256']
    rng = np.random.Generator(np.random.PCG64(20261115))
    M = np.concatenate([rng.integers(0, n, size=(2000, n)), rng.integers(0, n, size=(18000, n))]).astype('<i8')
    rec = rd_json(os.path.join(run, 'shared', 'INDEX_RECEIPT.json'))
    chk['matrix_digest_independent'] = RC.hashlib.sha256(M.tobytes()).hexdigest() == rec['matrix_sha256_int64_le_c']
    arms = {s: RC.rd_csv(os.path.join(run, 'seed', str(s), 'ARM_GAINS.csv')) for s in SEEDS}
    w1 = np.mean([[float(r['S_F0_total_mm']) - float(r['C_eval_minus_S0_mm']) for r in arms[s]] for s in SEEDS], axis=0)
    dm = RC.draw_means(M, w1)
    lo, hi = np.quantile(dm, [0.025, 0.975])
    rd = rd_json(os.path.join(run, 'joint', 'READINGS.json'))['endpoints']['W1']
    chk['W1_point_pooled_before_draw'] = close(math.fsum(w1.tolist()) / n, rd['point'])
    chk['W1_A95_band_independent'] = close(lo, rd['A95'][0], 1e-12) and close(hi, rd['A95'][1], 1e-12)
    chk['W1_eq_W2_plus_W4_every_draw'] = rd_json(os.path.join(run, 'joint', 'READINGS.json'))['W1_eq_W2_plus_W4']['pass']
    return chk


def cls_placebo_profile(cfg, run):
    chk = {}
    co = RC.Cohort(cfg)
    _, final = co.eligibility()
    for s in SEEDS:
        agg = rd_json(os.path.join(run, 'seed', str(s), 'SEED_AGGREGATES.json'))['item12']
        hs, hps, hrot = [], [], []
        for w in final:
            z = co.ledger(s, w)
            p = z['probs'].astype(np.float64)
            k = np.argmax(p, axis=1)
            Y = np.stack([z['traj'][a][k[a]][:30, :2] for a in range(len(k))]).astype(np.float64)
            y = co.truth[w][1]
            e = Y[0] - y

            def H_for(yt):
                J = 1000.0 * np.sqrt(((Y - yt[None]) ** 2).sum(-1)).sum(-1) / 30
                D = J[0] - J
                sw = z['a_type'] == 2
                return max(0.0, float(D[sw].max())) if sw.any() else 0.0
            hs.append(H_for(y))
            hps.append(H_for(Y[0] + e))
            hrot.append(np.mean([H_for(Y[0] - RC.rot(e, 1)), H_for(Y[0] - RC.rot(e, 3))]))
        chk['12a_swap_sign_%d' % s] = close(np.mean(hps) / np.mean(hs), agg['12a']['swap|sign']['point'])
        chk['12a_swap_rot_%d' % s] = close(np.mean(hrot) / np.mean(hs), agg['12a']['swap|rot']['point'])
        prof = RC.rd_csv(os.path.join(run, 'seed', str(s), 'PROFILE_AGGREGATES.csv'))
        rows = {(r['side'], r['predictor'], r['cell'], r['time'], r['stat']): r for r in prof}
        hist = {r['scenario_id']: r for r in RC.rd_csv(cfg['history'][0])}
        ex = []
        for w in final:
            if float(hist[w]['v0']) >= 5.0:
                z = co.ledger(s, w)
                k0 = int(np.argmax(z['probs'][0].astype(np.float64)))
                ex.append(float(z['traj'][0][k0][29, 0]) - co.truth[w][1][29, 0])
        r = rows.get(('eval', 'top1', 'P3=high', 't30', 'mean'))
        chk['12b_top1_3s_high_mean_%d' % s] = r is not None and close(np.mean(ex), float(r['value'])) and \
            int(float(rows[('eval', 'top1', 'P3=high', 't30', 'n')]['value'])) == len(ex)
        small = [k for k, v in rows.items() if v['suppressed_small_cell'] == '1']
        chk['12b_small_cell_count_only_%d' % s] = all(k[4] == 'n' for k in small) and len(small) >= 1
    return chk


def cls_arms(cfg, run):
    chk = {}
    co = RC.Cohort(cfg)
    _, final = co.eligibility()
    hist = {r['scenario_id']: r for r in RC.rd_csv(cfg['history'][0])}
    for s in SEEDS:
        z = np.load(os.path.join(cfg['cl429']['dir'], 'C_TRAIN_%d.npz' % s))
        cuts, values = z['cuts'], z['values']
        gains = {r['scenario_id']: r for r in RC.rd_csv(os.path.join(run, 'seed', str(s), 'ARM_GAINS.csv'))}
        ok, okw = True, True
        for w in final:
            led = co.ledger(s, w)
            k0 = int(np.argmax(led['probs'][0].astype(np.float64)))
            e = led['traj'][0][k0][:30, :2].astype(np.float64) - co.truth[w][1]
            ok &= close(RC.ctrain_gain(e, float(hist[w]['v0']), cuts, values), float(gains[w]['C_train_minus_S0_mm']))
            g = gains[w]
            if int(g['replaceable']) == 0:
                okw &= all(float(g['%s_increment_mm' % a]) == 0.0 for a in ('S_F0', 'N6_F0', 'CG_F0', 'M1', 'M2'))
        chk['C_train_gain_%d' % s] = ok
        chk['zero_increment_non_replaceable_%d' % s] = okw
    import cl298_core as X8
    rows = [{'U': 0.0, 'rate': 0.0, 'grid': 0}, {'U': 1.0, 'rate': 0.25, 'grid': 5}]
    z = np.array([0, 0, 0, 4.0])
    se = float(np.std(z, ddof=1) / math.sqrt(4))
    ch = X8.select_1se(rows, 1.0, se)
    chk['N6_1se_example_UStar1_SE1_all_off'] = se == 1.0 and ch['grid'] == 0
    return chk


def cls_step1a(cfg, run):
    chk = {}
    fin = rd_json(os.path.join(run, 'seed', str(SEEDS[0]), 'FINAL_IDS.json'))['ids']
    ref = RS.compute(cfg, fin)
    rd_s = rd_json(os.path.join(run, 'joint', 'READINGS.json'))
    comps = {}
    with open(os.path.join(run, 'joint', 'STEP1A_COMPONENTS.csv'), newline='', encoding='utf-8') as f:
        for r in csv.DictReader(f):
            if r['draw'] in ('0', '1', '2', '3'):
                comps[(r['statistic'], r['target'], r['source'], r['epsilon'], r['draw'])] = r
    tg = rd_s['step1a']['targets']
    for B in SEEDS:
        for eps in ('0.01', '0.1'):
            e, pe = ref[str(B)]['eps'][eps], tg[str(B)]['eps'][eps]
            chk['R_%d_%s' % (B, eps)] = close(e['R'], pe['R']['point'])
            chk['Tprime_%d_%s' % (B, eps)] = close(e['Tprime'], pe['Tprime'].get('point'))
            chk['Sprime_%d_%s' % (B, eps)] = close(e['Sprime'], pe['Sprime'].get('point'))
        chk['T_ordinary_%d' % B] = close(ref[str(B)]['ordinary']['T'], tg[str(B)]['ordinary']['T']['point'])
        chk['S_%d' % B] = close(ref[str(B)]['eps']['0.1'].get('S'), tg[str(B)]['eps']['0.1'].get('S', {}).get('point'))
    prod = rd_json(os.path.join(run, 'joint', 'INTEGRITY.json'))
    chk['integrity_clean'] = prod['integrity_stop'] == []
    for B in SEEDS:
        for eps in ('0.01', '0.1'):
            e = ref[str(B)]['eps'][eps]
            for A, comp in e['draw_components'].items():
                for b in range(4):
                    r = comps.get(("Q'", str(B), A, eps, str(b)))
                    chk.setdefault('draw_components', True)
                    chk['draw_components'] &= r is not None and close(float(r['num_sum']), comp[b][0]) and \
                        close(float(r['den_sum']), comp[b][1])
    return chk, ref


# ------------------------------------------------------------------------------------------------ main
def s02_branches(root, cpath, ev):
    """Findings 1, 10: a second attempt for a seed, an out-of-order seed and a breached environment stop before any
    access; the stop record carries bounded labels only; return codes keep their meaning."""
    chk = {}
    base_run = os.path.join(root, 'base', 'run')
    r = entry(cpath, base_run, ['seed', '20261006'])
    st = rd_json(os.path.join(base_run, 'run', 'STATUS.json'))['seeds']['20261006']
    chk['second_attempt_same_root_refused'] = r['rc'] == 4 and st['state'] == 'complete' and \
        len(open(os.path.join(base_run, 'run', 'ACCESS_20261006.jsonl'), encoding='utf-8').read().splitlines()) == 1
    before = open(os.path.join(base_run, 'run', 'STATUS.json'), 'rb').read()
    r_real = entry(cpath, base_run, ['seed', '20261006'], mode='real')
    r_env = entry(cpath, base_run, ['seed', '20261007'], env=dict(os.environ, OMP_NUM_THREADS='2'))
    chk['relaunch_completed_seed_first_check_changes_nothing'] = r_real['rc'] == 4 and r_env['rc'] == 4 and \
        open(os.path.join(base_run, 'run', 'STATUS.json'), 'rb').read() == before and \
        not os.path.exists(os.path.join(base_run, 'run', 'STOP.json')) and \
        '"attempt_consumed"' in r_real['tail'] and '"attempt_consumed"' in r_env['tail']
    d = os.path.join(root, 'order_branch')
    r = entry(cpath, d, ['seed', '20261007'])
    chk['out_of_order_seed_refused_before_access'] = r['rc'] == 4 and '"seed_order"' in r['tail'] and \
        no_seed_record(d, 20261007)
    env = dict(os.environ, OMP_NUM_THREADS='2')
    d = os.path.join(root, 'env_branch')
    r = entry(cpath, d, ['seed', '20261006'], env=env)
    chk['environment_breach_refused_before_access'] = r['rc'] == 4 and '"environment"' in r['tail'] and \
        no_seed_record(d, 20261006)
    d = os.path.join(root, 'joint_branch')
    r = entry(cpath, d, ['joint'])
    so = stop_of(d) or {}
    chk['joint_without_three_statuses_rc7'] = r['rc'] == 7 and so.get('category') == 'joint_census'
    from womdr.entry import return_code
    chk['return_codes_3_4_5_7_1'] = [return_code(x) for x in (
        {'state': 'stopped', 'step': 'joint', 'stop': {'category': 'cl168_reconciliation'}},
        {'state': 'stopped', 'step': 'joint', 'stop': {'category': 'threshold_triplet'}},
        {'state': 'stopped', 'step': 'joint', 'stop': {'category': 'stage_digest'}},
        {'state': 'stopped', 'stop': {'category': 'native_cap'}},
        {'state': 'stopped', 'unexpected': True, 'stop': {'category': 'unexpected_TypeError'}},
        {'state': 'complete'})] == [3, 5, 7, 4, 1, 0]
    for k in ('cap_fail', 'missing_source'):
        so = (ev['cohorts'].get(k) or {}).get('stop') or {}
        chk['stop_record_labels_only_%s' % k] = set(so) == {'stage', 'category'}
    return chk


def no_seed_record(root, seed):
    return all(not os.path.lexists(os.path.join(root, 'run', name))
               for name in ('STATUS.json', 'STOP.json', 'ACCESS_%d.jsonl' % seed))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', required=True)
    ap.add_argument('--code', required=True)
    ap.add_argument('--standin-only', action='store_true',
                    help='supplement 10 constraint 9: skip every step that opens real (non stand-in) files')
    a = ap.parse_args()
    root = a.root
    os.makedirs(root)
    ev = {'classes': {}, 'cohorts': {}, 'boundary': {}, 'errors': {}}
    try:
        run_all(a, root, ev)
    except Exception:
        import traceback
        ev['errors']['main'] = traceback.format_exc()[-4000:]
        ev['classes'].setdefault('Receipts/Scalar', {'checks': {}})['checks']['step_completed_main'] = False
    finally:
        write_evidence(root, ev)


def run_all(a, root, ev):
    stages = ['arms', 'item12', 'noise', 'projection_sign']
    cfg, cpath, run, res = run_cohort(root, 'base', a.code, stages, options={'cv_missing': (20, 21)})
    ev['cohorts']['base'] = res
    from womdr.provider import Boundary, RealProvider, select_provider
    from womdr.release import verify_release
    from womdr.common import ReleaseRefused
    p_fake = os.path.join(root, 'FAKE_RELEASE.json')
    with open(p_fake, 'w', encoding='utf-8') as f:
        json.dump({'items': {}}, f)
    for case, fn in (('absent', lambda: select_provider('real', cfg, os.path.join(root, 'refusal', 'run'), None)),
                     ('unverified_object', lambda: RealProvider({'items': {}}, cfg, os.path.join(root, 'refusal', 'run'))),
                     ('mismatched', lambda: verify_release(p_fake, '0' * 64, cfg, os.path.join(root, 'refusal'), 'real'))):
        try:
            fn()
            ev['boundary'][case] = 'NOT REFUSED'
        except ReleaseRefused:
            ev['boundary'][case] = {'refused': True, 'counters': Boundary.snapshot()}
    refusal_root = os.path.join(root, 'refusal_entry')
    history_path = os.path.realpath(os.path.join(root, 'refusal_entry.jsonl'))
    ev['boundary']['entry_real_without_release'] = entry(
        cpath, refusal_root, ['seed', '20261006'], mode='real', extra=('--launch-history', history_path))
    with open(history_path, encoding='utf-8') as f:
        ev['boundary']['entry_real_stop'] = json.loads(f.readlines()[-1])
    ev['classes']['Boundary'] = {'checks': {
        'real_refused_absent_unverified_mismatched': all(isinstance(ev['boundary'][c], dict)
                                                         for c in ('absent', 'unverified_object', 'mismatched')),
        'entry_real_without_release_rc4_release_stage': ev['boundary']['entry_real_without_release']['rc'] == 4 and
        (ev['boundary']['entry_real_stop'] or {}).get('category') == 'release_refused' and
        (ev['boundary']['entry_real_stop'] or {}).get('stage') == 'release' and
        no_seed_record(refusal_root, 20261006),
        'stop_record_bounded_labels_only': ev['boundary']['entry_real_stop'].get('clean_refusal') is True,
        'no_real_construction': Boundary.snapshot()['real_constructed'] == 0}}
    ev['boundary']['seed_status_counters'] = {s: (status_of(run, s) or {}).get('boundary') for s in SEEDS}
    import traceback
    for c_ in ('Receipts/Scalar', 'Fit/Annotations', 'Pair', 'Draws', 'Placebo/Profile', 'Arms', 'Step 1a', 'Noise',
               'Literals', 'Census/Forecasts'):
        ev['classes'].setdefault(c_, {'checks': {}, 'counts': {}})

    def g2(name, cls, fn):
        try:
            out = fn()
            ev['classes'][cls]['checks'].update(out)
        except Exception:
            ev['errors'][name] = traceback.format_exc()[-2500:]
            ev['classes'][cls]['checks']['step_completed_%s' % name] = False
    from standin import harness_more as HM
    from standin import harness_s02 as S2
    g2('receipts_scalar', 'Receipts/Scalar', lambda: cls_receipts_scalar(cfg, run, a.code)[0])
    g2('fit_annotations', 'Fit/Annotations', lambda: cls_fit_annotations(cfg, run))
    g2('pair', 'Pair', lambda: cls_pair(cfg, run))
    g2('draws', 'Draws', lambda: cls_draws(cfg, run))
    g2('placebo_profile', 'Placebo/Profile', lambda: cls_placebo_profile(cfg, run))
    g2('arms', 'Arms', lambda: cls_arms(cfg, run))
    g2('tamper', 'Step 1a', lambda: HM.tamper_runs(root, cpath, run, entry)[0])
    g2('noise', 'Noise', lambda: HM.cls_noise(cfg, run)[0])
    g2('literals', 'Literals', lambda: HM.cls_literals(cfg, run))
    g2('s02_items_full', 'Receipts/Scalar', lambda: S2.items_full(cfg, run))
    g2('s02_step1a_all', 'Step 1a', lambda: S2.step1a_all(cfg, run)[0])
    g2('s02_w_identity', 'Draws', lambda: S2.w_identity(run))
    g2('s02_arms_kernel', 'Arms', lambda: S2.arms_kernel(cfg, run, a.code))
    g2('s02_keyed_scorer', 'Noise', lambda: S2.keyed_scorer(cfg, run, a.code))
    g2('s02_run_records', 'Receipts/Scalar', lambda: S2.run_records(run))
    g2('s02_row158', 'Census/Forecasts', lambda: S2.row158_independent(run))
    ev['unit_boundaries'] = HM.unit_boundaries()
    # stop branches through the entry
    for name, kw in (('cap_fail', dict(options={'valid_native_failures': 2}, joint=False)),
                     ('empty_final', dict(options={'all_invalid': True, 'valid_native_failures': 0}, joint=False)),
                     ('unrecognized_failure', dict(options={'exception_type': 'KeyError'}, joint=False)),
                     ('missing_source', dict(options={'missing_source': True}, joint=False)),
                     ('receipt_mismatch', dict(options={'receipt_mismatch': (20261007, 'verification')}, joint=False)),
                     ('gate_fail', dict(options={'gate_fail': (20261006, 'V')}, joint=False)),
                     ('population_mismatch', dict(options={'population_mismatch': True}, joint=False)),
                     ('registered_mismatch', dict(options={'registered_mismatch': True}, joint=False)),
                     ('control_fail', dict(options={'control_fail': (20261008, 'repeat_forward')}, joint=False)),
                     ('registered_incomplete', dict(options={'registered_incomplete': True}, joint=False)),
                     ('epochs_changed', dict(options={'epochs_changed': 20261007}, joint=False)),
                     ('stage_a_bad_artifact', dict(options={'stage_a_bad_artifact': True}, joint=False)),
                     ('drop_partition', dict(extra={'drop_partition': (20261008, 'N1b', 2)}, joint=False)),
                     ('gate_fail_R', dict(options={'gate_fail': (20261007, 'R')}, joint=False)),
                     # supplement 04 tampers (two plan A, one GUARD): each must be refused before access
                     ('wave2_common_extra_line', dict(options={'wave2_common_extra_line': True}, joint=False)),
                     ('wave2_imap_changes_earlier', dict(options={'wave2_imap_changes_earlier': True}, joint=False)),
                     ('guard_is_blocked', dict(options={'guard_is_blocked': True}, joint=False)),
                     # supplement 05 tampers: the widened plan A still admits only 20261008 bindings
                     ('wave2_config_changes_earlier', dict(options={'wave2_config_changes_earlier': True}, joint=False)),
                     ('wave2_sandbox_unrelated_bind', dict(options={'wave2_sandbox_unrelated_bind': True}, joint=False)),
                     ('wave2_pin_fourth_file', dict(options={'wave2_pin_fourth_file': True}, joint=False)),
                     # supplement 06 tampers (ruling 2026-11-22 01:00 items 1-3)
                     ('wave2_pin_config_mismatch', dict(options={'wave2_pin_config_mismatch': True}, joint=False)),
                     ('wave2_stage_sh_third', dict(options={'wave2_stage_sh_third': True}, joint=False)),
                     ('wave2_roster_not_listed', dict(options={'wave2_roster_not_listed': True}, joint=False)),
                     ('repeat_bitwise_only', dict(options={'repeat_bitwise_only': 20261006}, layout_n=110)),
                     ('positive_tie', dict(options={'positive_tie': (20261006, 30)}, layout_n=110)),
                     ('n2_zero_Hprime', dict(extra={'n2_zero_H': (20261007, 1)}, layout_n=110)),
                     ('two_pass_no_ref', dict(seed_bias={20261007: 4.0}, layout_n=110)),
                     ('one_pass', dict(seed_bias={20261006: 4.0, 20261007: 4.0}, layout_n=110)),
                     ('zero_pass', dict(seed_bias={20261006: 4.0, 20261007: 4.0, 20261008: 4.0}, layout_n=110))):
        c2, _, r2, res2 = run_cohort(root, name, a.code, stages, **kw)
        ev['cohorts'][name] = {'result': res2, 'stop': stop_of(r2),
                               'statuses': {s: (status_of(r2, s) or {}).get('state') for s in SEEDS}}
        jp = os.path.join(r2, 'joint', 'READINGS.json')
        if os.path.exists(jp):
            rj = rd_json(jp)
            ev['cohorts'][name]['readings'] = {'census': rj['census'], 'thresholds': rj['thresholds'],
                                               'endpoints': {k: v.get('state') for k, v in rj['endpoints'].items()},
                                               'search': rj['search'].get('reading'), 'retest': rj['retest'].get('reading')}
    g2('census_forecasts', 'Census/Forecasts', lambda: HM.cls_census_forecasts(root, run))
    g2('s03_row_projections', 'Receipts/Scalar', lambda: S2.row_projections(run))

    def s03_small():
        c5, _, r5, res5 = run_cohort(root, 'small_gate_support', a.code, stages, layout_n=110,
                                     options={'cv_missing': tuple(range(3, 110))})
        ev['cohorts']['small_gate_support'] = {'result': res5, 'stop': stop_of(r5)}
        return S2.small_gate_support(c5, r5)
    g2('s03_small_gate_support', 'Receipts/Scalar', s03_small)

    def s03_tiny():
        # a completed run cannot reach the joint with n <= 4: the frozen arm kernel raises on so few scenes (observed:
        # bounded 'unexpected_ValueError' stop at stage 'arms'). The joint-path branches are therefore exercised by
        # re-running the production joint in this process on a copy of the completed base run with the small-cell
        # threshold of readings / step 1a raised, so that n <= threshold holds for the real products.
        import shutil
        from womdr import joint_main as JM
        from womdr import readings as RDm
        from womdr import step1a as S1m
        d = os.path.join(root, 'small_threshold_joint')
        shutil.copytree(run, d, ignore=shutil.ignore_patterns('joint', 'pair'))
        old = (RDm.SUPPRESS_AT, S1m.SUPPRESS_AT)
        RDm.SUPPRESS_AT = S1m.SUPPRESS_AT = 10 ** 9
        try:
            st = JM.run_joint(cfg, d)
        finally:
            RDm.SUPPRESS_AT, S1m.SUPPRESS_AT = old
        ev['cohorts']['small_threshold_joint'] = {'state': st.get('state'), 'stop': st.get('stop')}
        return S2.tiny_final_set(cfg, d, threshold=True)
    g2('s03_small_threshold_joint', 'Draws', s03_tiny)

    def s03_rehearsal():
        rr = os.path.join(root, 'rehearsal_real')
        p = subprocess.run([sys.executable, '-B', '-m', 'standin.rehearse_real', rr, a.code, '30'],
                           capture_output=True, text=True)
        ev['rehearsal'] = {'rc': p.returncode, 'err_tail': p.stderr[-1500:]}
        evr = rd_json(os.path.join(rr, 'REHEARSAL_EVIDENCE.json'))
        ev['rehearsal'].update({k: evr.get(k) for k in ('data', 'A', 'B')})
        return dict({'rehearsal_' + k: v for k, v in evr['checks'].items()}, rehearsal_rc0=p.returncode == 0)
    if a.standin_only:
        ev.setdefault('not_run', []).append('s03_rehearsal (training shards, real provider)')
    else:
        ev['classes'].setdefault('Rehearsal', {'checks': {}, 'counts': {}})
        g2('s03_rehearsal', 'Rehearsal', s03_rehearsal)
    ev['classes'].setdefault('CL308 waves', {'checks': {}, 'counts': {}})
    from standin import harness_s04 as S4                       # supplement 04: sections 1 and 2
    g2('s04_wave_checks', 'CL308 waves', lambda: S4.wave_checks(os.path.join(root, 's04_waves')))
    g2('s02_branches', 'Receipts/Scalar', lambda: s02_branches(root, cpath, ev))
    want = {'cap_fail': 'native_cap', 'empty_final': 'empty_final_set', 'unrecognized_failure': 'unrecognized_native_failure',
            'missing_source': 'missing_source', 'positive_tie': 'cl176_positive_tie',
            'receipt_mismatch': 'receipt_binding', 'control_fail': 'label_free_control_failed',
            'gate_fail': 'noise_gate_failed', 'population_mismatch': 'population_receipt',
            'registered_mismatch': 'population_registered', 'registered_incomplete': 'population_registered',
            'epochs_changed': 'population_registered', 'stage_a_bad_artifact': 'stage_a_marker',
            'drop_partition': 'noise_seal', 'gate_fail_R': 'noise_gate_failed',
            'wave2_common_extra_line': 'receipt_binding', 'wave2_imap_changes_earlier': 'receipt_binding',
            'guard_is_blocked': 'receipt_binding', 'wave2_config_changes_earlier': 'receipt_binding',
            'wave2_sandbox_unrelated_bind': 'receipt_binding', 'wave2_pin_fourth_file': 'receipt_binding',
            'wave2_pin_config_mismatch': 'receipt_binding', 'wave2_stage_sh_third': 'receipt_binding',
            'wave2_roster_not_listed': 'receipt_binding'}
    for k, cat in want.items():
        st = ev['cohorts'][k].get('stop') or {}
        ev['classes']['Receipts/Scalar' if k != 'positive_tie' else 'Pair']['checks']['branch_%s' % k] = st.get('category') == cat
    # receipt stops happen before the provider: the stopped seed wrote no access record and was never scanned
    wave_detail = {'wave2_common_extra_line': 'cl308_common.py changed outside the four seed tables',
                   'wave2_imap_changes_earlier': 'wave 2 identity map changes an earlier entry',
                   'guard_is_blocked': 'GUARD_CHANGE_RECORD does not establish the approved reuse',
                   'wave2_config_changes_earlier': 'cl308_config.json is not the earlier file with one seed block added',
                   'wave2_sandbox_unrelated_bind': 'sandbox.sh adds a line other than a binding of the new seed ledger, '
                                                   'checkpoint or training configuration',
                   'wave2_pin_fourth_file': 'wave 2 pin differs from wave 1 beyond the three seed-binding files',
                   'wave2_pin_config_mismatch': 'wave 2 pin config differs from its cl308_config.json',
                   'wave2_stage_sh_third': 'stage.sh is not one of the two known versions'}
    from womdr import receipts as RCP
    from womdr.common import Stop
    for k, d in wave_detail.items():
        # STOP.json carries bounded labels only (writers.stop_record); the refusal reason is checked in process on the
        # exact configuration the entry loaded. The waves are verified first by the noise hook's Seal, which runs in the
        # preflight stage (seed_main.py:134-136), i.e. before the receipts stage and before access.
        st = ev['cohorts'][k].get('stop') or {}
        try:
            RCP.load_waves(rd_json(os.path.join(root, k, 'config.json')))
            why = None
        except Stop as e:
            why = (e.category, e.detail)
        ev['cohorts'][k]['refusal'] = why
        tagk = 's05' if k in ('wave2_config_changes_earlier', 'wave2_sandbox_unrelated_bind', 'wave2_pin_fourth_file') \
            else 's06' if k in ('wave2_pin_config_mismatch', 'wave2_stage_sh_third') else 's04'
        ev['classes']['Receipts/Scalar']['checks']['%s_%s_refused' % (tagk, k)] = \
            st.get('category') == 'receipt_binding' and \
            st.get('stage') == 'preflight' and why == ('receipt_binding', d)
    # ROSTER of the wrong wave: the waves themselves are consistent, so 20261006 and 20261007 complete and 20261008 stops
    # in its own receipts stage; the reason is checked in process with the binder on the configuration the entry loaded
    try:
        from womdr import inputs as INr
        rcfg = rd_json(os.path.join(root, 'wave2_roster_not_listed', 'config.json'))
        rc = INr.Cache(rcfg['cache'])
        rmetas = {w: rc.load(i, arrays=False)[0] for i, w in enumerate(rc.ids)}
        RCP.bind_noise_gates(rcfg['noise_gates']['20261008'], 20261008, RCP.roster_totals(rc.ids, rmetas), rcfg)
        why = None
    except Stop as e:
        why = (e.category, e.detail)
    st = ev['cohorts']['wave2_roster_not_listed'].get('stop') or {}
    ev['cohorts']['wave2_roster_not_listed']['refusal'] = why
    ev['classes']['Receipts/Scalar']['checks']['s06_wave2_roster_not_listed_refused'] = \
        st.get('category') == 'receipt_binding' and st.get('stage') == 'receipts' and \
        why == ('receipt_binding', "the bound ROSTER receipt is not the one listed by its wave's pin") and \
        ev['cohorts']['wave2_roster_not_listed']['statuses'][20261006] is not None and \
        ev['cohorts']['wave2_roster_not_listed']['statuses'][20261007] is not None
    for k, s in (('receipt_mismatch', 20261007), ('control_fail', 20261008), ('gate_fail', 20261006),
                 ('population_mismatch', 20261006), ('registered_mismatch', 20261006),
                 ('wave2_common_extra_line', 20261006), ('wave2_imap_changes_earlier', 20261006),
                 ('guard_is_blocked', 20261006), ('wave2_config_changes_earlier', 20261006),
                 ('wave2_sandbox_unrelated_bind', 20261006), ('wave2_pin_fourth_file', 20261006),
                 ('wave2_pin_config_mismatch', 20261006), ('wave2_stage_sh_third', 20261006),
                 ('wave2_roster_not_listed', 20261008)):
        acc = os.path.join(root, k, 'run', 'run', 'ACCESS_%d.jsonl' % s)
        st = ev['cohorts'][k].get('stop') or {}
        want_stage = 'preflight' if k in wave_detail else 'receipts'
        ev['classes']['Receipts/Scalar']['checks']['%s_before_access' % k] = (not os.path.exists(acc)) and \
            st.get('stage') == want_stage and ev['cohorts'][k]['statuses'][s] is None
    def _rows_tail():
        res_rows = list(csv.DictReader(open(os.path.join(run, 'joint', 'RESULTS.csv'), encoding='utf-8')))
        r14 = {(r['row'], r['scope']): r['status'] for r in res_rows if r['row'] in ('001', '002', '003', '004')}
        ev['classes']['Receipts/Scalar']['checks']['rows_001_004_bound_pass'] =         len(r14) == 12 and all(v == 'pass' for v in r14.values())
        rb = os.path.join(root, 'repeat_bitwise_only', 'run', 'joint', 'RESULTS.csv')
        rbr = [r for r in csv.DictReader(open(rb, encoding='utf-8')) if r['row'] == '002' and r['scope'] == '20261006'] \
            if os.path.exists(rb) else []
        ev['classes']['Receipts/Scalar']['checks']['row002_registered_criterion_separate_from_bitwise'] = \
            len(rbr) == 1 and rbr[0]['status'] == 'pass' and 'producer extra bitwise check' in rbr[0]['note'] and \
            'not the criterion' in rbr[0]['note']
        zr = os.path.join(root, 'n2_zero_Hprime', 'run', 'joint', 'READINGS.json')
        if os.path.exists(zr):
            rz = rd_json(zr)
            n2z = rz['n2']['20261007|0.1']
            tz = rz['step1a']['targets']['20261007']['eps']['0.1']
            ev['classes']['Pair']['checks']['n2_zero_Hprime_R_NA'] = n2z['R']['point'] is None and n2z['R']['H_bar_prime'] == 0
            ev['classes']['Step 1a']['checks']['zero_Hprime_invalidates_Tprime'] = tz['Tprime'].get('point') is None
            ev['classes']['Pair']['checks']['n2_other_eps_unaffected'] = rz['n2']['20261007|0.01']['R']['point'] is not None

    try:
        _rows_tail()
    except Exception:
        ev['errors']['rows_tail'] = traceback.format_exc()[-2500:]
        ev['classes']['Receipts/Scalar']['checks']['step_completed_rows_tail'] = False
    ev['classes']['Receipts/Scalar']['checks'].update({'unit_' + k: v for k, v in ev['unit_boundaries'].items()})
    from standin import harness_extra as HX
    from standin import harness_extra2 as HX2
    from standin import harness_extra3 as HX3
    from standin import harness_extra4 as HX4
    from standin import harness_extra5 as HX5
    from standin import harness_supp as HS
    for fn in (HX.extra_checks, HX2.extra_checks2, HX3.extra_checks3, HX4.extra_checks4, HX5.extra_checks5):
        try:
            for cls, chks in fn(cfg, run).items():
                ev['classes'][cls]['checks'].update(chks)
        except Exception:
            ev['errors'][fn.__name__] = traceback.format_exc()[-2500:]
            ev['classes']['Receipts/Scalar']['checks']['step_completed_%s' % fn.__name__] = False
    # supplement 01: release (granted branch + refusals), row 269 from receipts, early array check, real receipts,
    # large cohort; each step guarded so that an error becomes a failed check with its traceback in the evidence

    def guard(name, cls, fn):
        try:
            fn()
        except Exception:
            ev['errors'][name] = traceback.format_exc()[-2500:]
            ev['classes'][cls]['checks']['step_completed_%s' % name] = False

    def s_release():
        rc, rev = HS.release_checks(root, cfg, a.code)
        ev['classes']['Receipts/Scalar']['checks'].update(rc)
        ev['release_variants'] = rev

    def s_granted():
        c3, _, r3, res3 = run_cohort(root, 'release_granted', a.code, stages, layout_n=110, release=True)
        ev['cohorts']['release_granted'] = {'result': res3, 'stop': stop_of(r3)}
        ev['classes']['Receipts/Scalar']['checks'].update(HS.release_granted_cohort(root, 'release_granted', r3,
                                                                                    res3['release']))
        ev['classes']['Receipts/Scalar']['checks'].update({k + '_release_cohort': v for k, v in
                                                           S2.run_records(r3, res3['release']).items()})

    def s_population():
        ev['classes']['Census/Forecasts']['checks'].update(HS.population_check(cfg, run))

    def s_early():
        ea, eac = HS.early_array_check(cfg)
        ev['classes']['Noise']['checks'].update(ea)
        ev['classes']['Noise']['counts'].update({'early_' + k: v for k, v in eac.items()})

    def s_real():
        rr, rrev = HS.real_receipts_check()
        ev['classes']['Receipts/Scalar']['checks'].update(rr)
        ev['real_receipts'] = rrev
        ev['classes']['Receipts/Scalar']['checks'].update(HS.real_wave2_proposed_check(root))   # supplement 06

    def s_large():
        c4, _, r4, res4 = run_cohort(root, 'item11_large', a.code, stages, layout=large_layout())
        ev['cohorts']['item11_large'] = {'result': res4, 'stop': stop_of(r4),
                                         'statuses': {s: (status_of(r4, s) or {}).get('state') for s in SEEDS}}
        for cls, chks in HX5.large_cohort_checks(c4, r4).items():
            ev['classes'][cls]['checks'].update(chks)
    for name, cls, fn in (('release_checks', 'Receipts/Scalar', s_release), ('release_granted', 'Receipts/Scalar', s_granted),
                          ('population', 'Census/Forecasts', s_population), ('early_array', 'Noise', s_early),
                          ('real_receipts', 'Receipts/Scalar', s_real), ('item11_large', 'Pair', s_large)):
        if a.standin_only and name == 'real_receipts':
            ev.setdefault('not_run', []).append('real_receipts (real CL250 / CL308 / population files, proposed wave 2)')
            continue
        guard(name, cls, fn)
    return ev


def write_evidence(root, ev):
    with open(os.path.join(root, 'STANDIN_EVIDENCE.json'), 'x', encoding='utf-8') as f:
        json.dump(ev, f, indent=1, ensure_ascii=False, default=str)
    allc = {k: all(v['checks'].values()) for k, v in ev['classes'].items()}
    nchk = sum(len(v['checks']) for v in ev['classes'].values())
    nfail = sum(1 for v in ev['classes'].values() for x in v['checks'].values() if not x)
    print(json.dumps({'classes_all_pass': allc, 'checks': nchk, 'failed': nfail}, ensure_ascii=False))


if __name__ == '__main__':
    main()
