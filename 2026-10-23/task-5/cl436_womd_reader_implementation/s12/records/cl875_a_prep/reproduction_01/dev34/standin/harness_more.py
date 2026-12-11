"""Additional comparison classes for the CL436 stand-in harness (Noise, Census/Forecasts, Literals, step-1a integrity
fixtures, unit boundaries). Independent arithmetic from standin.ref_core / ref_step1a; production functions are called only
as the objects under test.
"""
import csv
import json
import math
import os
import shutil

import numpy as np

from standin import ref_core as RC
from standin import ref_step1a as RS

SEEDS = (20261006, 20261007, 20261008)
TOL = 1e-9


def rd_json(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def close(a, b, tol=TOL):
    if a is None or b is None:
        return a is None and b is None
    return abs(float(a) - float(b)) <= tol                    # absolute (supplement 02 finding 18)


def cls_noise(cfg, run):
    chk, cnt = {}, {'rows_compared': 0, 'rows_bitwise': 0}
    co = RC.Cohort(cfg)
    _, final = co.eligibility()
    for s in SEEDS:
        agg = rd_json(os.path.join(run, 'seed', str(s), 'SEED_AGGREGATES.json'))['noise']['search']
        rows = {}
        with open(os.path.join(run, 'seed', str(s), 'NOISE_SCORES.csv'), newline='', encoding='utf-8') as f:
            for r in csv.DictReader(f):
                rows[(r['window_id'], r['method'], float(r['delta_m']), int(r['q']))] = float(r['J_top1_mm'])
        for method in ('N1', 'N1b'):
            for ai, amp in enumerate((0.1, 0.3, 1.0, 3.0)):
                P, Sg, Wl, AL = [], [], [], []
                for w in final:
                    L = co.meta[w]['L_w']
                    z0 = co.ledger(s, w)
                    J0, _ = RC.score_actions(z0['traj'][:1], z0['probs'][:1], co.truth[w][1])
                    if L == 0:
                        P.append(0.0); Sg.append(0.0); Wl.append(0.0)
                        continue
                    z = co.noise(s, method, ai, w)
                    J, _ = RC.score_actions(z['traj'], z['probs'], co.truth[w][1])
                    q = np.arange(len(J))                         # row order: q = (o - 1) * L + r
                    pre = (q % L < 32) if method == 'N1' else (q < 448)
                    for qq, jj in zip(q, J):
                        cnt['rows_compared'] += 1
                        cnt['rows_bitwise'] += int(rows.get((w, method, amp, int(qq))) == jj)
                    g = J0[0] - J
                    P.append(max(0.0, g.max())); Sg.append(math.fsum(g.tolist()) / len(g)); Wl.append(max(0.0, -g.min()))
                    if L >= 32:
                        AL.append(max(0.0, g[pre].max()))
                a = agg['%s|%g' % (method, amp)]
                chk['P_bar_%d_%s_%g' % (s, method, amp)] = close(np.mean(P), a['P_bar']['point'])
                chk['signed_%d_%s_%g' % (s, method, amp)] = close(np.mean(Sg), a['signed_gain']['point'])
                chk['worst_%d_%s_%g' % (s, method, amp)] = close(np.mean(Wl), a['worst_loss']['point'])
                if AL and len(AL) > 4:
                    chk['aligned_%d_%s_%g' % (s, method, amp)] = close(np.mean(AL), a['aligned_max']['point'])
                elif AL:
                    chk['aligned_small_cell_count_only_%d_%s_%g' % (s, method, amp)] = \
                        a['aligned_max'].get('suppressed_small_cell') is True and \
                        a['aligned_max'].get('units') == len(AL) and 'point' not in a['aligned_max'] and \
                        'A98' not in a['aligned_max']
    chk['draw_rows_bitwise'] = cnt['rows_compared'] == cnt['rows_bitwise'] and cnt['rows_compared'] > 0
    rd = rd_json(os.path.join(run, 'joint', 'READINGS.json'))['n2']
    for s in SEEDS:
        for ei, eps in enumerate((0.01, 0.1)):
            dj = []
            for w in final:
                za = co.ledger(s, w)
                zb = co.ledger(s, w, 'n2', ei)
                Ja, _ = RC.score_actions(za['traj'][:1], za['probs'][:1], co.truth[w][1])
                Jb, _ = RC.score_actions(zb['traj'][:1], zb['probs'][:1], co.truth[w][1])
                dj.append(abs(Jb[0] - Ja[0]))
            chk['N2_native_error_change_%d_%g' % (s, eps)] = close(np.mean(dj), rd['%d|%g' % (s, eps)]['native_error_change']['point'])
    return chk, cnt


def cls_census_forecasts(root, base_run):
    chk = {}
    two = os.path.join(root, 'two_pass_no_ref', 'run', 'joint', 'READINGS.json')
    if os.path.exists(two):
        r = rd_json(two)
        agg = {s: rd_json(os.path.join(root, 'two_pass_no_ref', 'run', 'seed', str(s), 'SEED_AGGREGATES.json')) for s in SEEDS}
        pas = [s for s in SEEDS if agg[s]['gate']['pass']]
        chk['two_pass_passers'] = pas == [20261006, 20261008] and r['census']['passing'] == pas
        chk['two_pass_delta'] = close(r['thresholds']['delta_W_mm'], 0.01 * (agg[20261006]['E_mean_mm'] + agg[20261008]['E_mean_mm']) / 2)
        chk['two_pass_m_mm_lowest_passer'] = r['thresholds']['m_mm_reference_seed'] == 20261006 and \
            close(r['thresholds']['m_mm'], 0.01 * agg[20261006]['E_mean_mm'])
        chk['two_pass_label'] = r['census']['label'] == '三颗登记种子中两颗通过'
        chk['two_pass_search_na'] = r['search']['reading'] == 'not applicable'
        chk['two_pass_missing_pairs'] = sorted(r['census']['missing_pairs']) == ['20261006-20261007', '20261007-20261008']
        tg = r['step1a']['targets']
        # finding 13: only passing seeds are sources; each passing target keeps its one passing incoming direction and
        # its T, T', S, S' are NA (two passing incoming sources required); the failed seed contributes nothing
        c2 = rd_json(os.path.join(root, 'two_pass_no_ref', 'config.json'))
        fin2 = rd_json(os.path.join(root, 'two_pass_no_ref', 'run', 'seed', str(SEEDS[0]), 'FINAL_IDS.json'))['ids']
        from standin import ref_step1a as RS
        ref2 = RS.compute(c2, fin2, passers=pas, ndraws=10)
        for B in pas:
            A = [x for x in pas if x != B][0]
            chk['two_pass_T_%d_NA_one_passing_source' % B] = tg[str(B)]['ordinary']['T']['point'] is None and \
                ref2[str(B)]['ordinary']['T'] is None and '20261007' not in json.dumps(tg[str(B)]['ordinary'])
            chk['two_pass_Q_%d_from_%d_retained' % (B, A)] = close(ref2[str(B)]['ordinary']['Q_%d' % A],
                                                                  tg[str(B)]['ordinary']['Q_%d' % A]['point'])
            for eps in ('0.01', '0.1'):
                chk['two_pass_Tprime_Sprime_%d_%s_NA' % (B, eps)] = \
                    tg[str(B)]['eps'][eps]['Tprime'].get('point') is None and \
                    tg[str(B)]['eps'][eps]['Sprime'].get('point') is None
            chk['two_pass_S_%d_NA' % B] = tg[str(B)]['eps']['0.1']['S'].get('point') is None
        chk['two_pass_failed_seed_archived'] = tg['20261007']['archive_only'] is True
        chk['two_pass_three_seed_means_na'] = r['three_seed_means'].get('status') == 'not applicable'
    one = os.path.join(root, 'one_pass', 'run', 'joint', 'READINGS.json')
    if os.path.exists(one):
        r = rd_json(one)
        chk['one_pass_delta_na'] = r['thresholds']['delta_W_mm'] is None
        chk['one_pass_endpoints_na'] = all(v.get('state') is None and v.get('reading') == '无法判定'
                                           for v in r['endpoints'].values())
        fc = list(csv.DictReader(open(os.path.join(root, 'one_pass', 'run', 'joint', 'FORECASTS.csv'), encoding='utf-8')))
        chk['one_pass_forecasts_inapplicable'] = all(x['outcome'].startswith('not applicable') or x['id'] in ("P1'", 'count')
                                                     or x['list'] == 'F' for x in fc if x['list'] == 'P')
    zero = os.path.join(root, 'zero_pass', 'run', 'joint', 'READINGS.json')
    if os.path.exists(zero):
        r = rd_json(zero)
        chk['zero_pass_reference_archive'] = r['thresholds']['m_mm_reference_seed'] == 20261007 and \
            r['thresholds']['m_mm_reference_archive_only'] is True and r['thresholds']['delta_W_mm'] is None
    # base: independent tabulation of every binary forecast outcome from the readings values
    r = rd_json(os.path.join(base_run, 'joint', 'READINGS.json'))
    # row 158 is checked key by key in harness_s02.row158_independent (finding 15)
    # row 269 is checked from the bound receipts in harness_supp.population_check
    fc = {x['id']: x for x in csv.DictReader(open(os.path.join(base_run, 'joint', 'FORECASTS.csv'), encoding='utf-8'))}
    ep, dw = r['endpoints'], r['thresholds']['delta_W_mm']
    exp = {'P1': ep['W1']['AF_state'] == '甲', 'P2': ep['W3']['AF_state'] == '甲',
           'P6': ep['W1']['point'] >= dw, 'P7': ep['W3']['point'] >= dw,
           'P10.2': ep['W4']['AF_state'] == '甲', 'P10.3': ep['W1']['AF_state'] == '甲'}
    sd = r['12a']['swap|donor']['pooled_mean_of_ratios']
    exp['P4'] = 0.6 <= sd <= 0.9
    p15 = r['descriptive']['N6-1se-N6']['point']
    exp['P15'] = -dw <= p15 <= 0.5 * dw
    b95, b98 = r['descriptive']['N6-M1']['A95'], r['descriptive']['N6-M1']['companion']['A98']
    e95, e98 = b95[0] <= 0 <= b95[1], b98[0] <= 0 <= b98[1]
    exp13 = ('hit' if e95 else 'miss') if e95 == e98 else '取决于水平，不判分'
    for k, v in exp.items():
        chk['forecast_%s' % k] = fc[k]['outcome'] == ('hit' if v else 'miss')
    chk['forecast_P13'] = fc['P13']['outcome'] == exp13
    return chk


def own_quotes(path):
    lines = open(path, encoding='utf-8').read().split('\n')
    return {ln: lines[ln - 1].strip()[2:] for ln in (244, 248, 252, 284, 286, 290, 294, 298, 657, 661, 665, 669, 673, 677,
                                                     681, 685)}


def cls_literals(cfg, run):
    chk = {}
    from womdr import readings as RD
    q = own_quotes(cfg['addendum'][0])
    F = RD.Frozen(cfg['addendum'])
    r = rd_json(os.path.join(run, 'joint', 'READINGS.json'))
    chk['disclosures_exact_order'] = [d['text'] for d in r['disclosures']] == [q[x] for x in (657, 661, 665, 669, 673, 677,
                                                                                             681, 685)]
    full = [q[290], q[294], q[298]] + [q[ln].replace('{B}', str(s)) for s in SEEDS for ln in (284, 286)]
    chk['base_retest_sentences_full_bytes'] = all(s in full for s in r['retest'].get('sentences', []))

    def agg_with(bands):
        return {s: {'noise': {'search': {'%s|0.1' % m: {'rho': {'A98': bands[(s, m)]}} for m in ('N1', 'N1b')}}}
                for s in SEEDS}
    hi, lo = [0.6, 0.9], [0.0, 0.1]
    cases = {
        'both_high': ({(s, m): hi for s in SEEDS for m in ('N1', 'N1b')}, 'high', 2),
        'n1_only': ({(s, m): (hi if m == 'N1' else [0.3, 0.5]) for s in SEEDS for m in ('N1', 'N1b')}, 'high', 1),
        'n1b_only_sqrt14': ({(s, m): (hi if m == 'N1b' else [0.3, 0.5]) for s in SEEDS for m in ('N1', 'N1b')}, 'high', 2),
        'boundary_l_equals_0_50': ({(s, m): ([0.5, 0.9] if m == 'N1' else lo) for s in SEEDS for m in ('N1', 'N1b')},
                                   'numbers only', 0),
        'low_u_equals_0_20': ({(s, m): [0.0, 0.2] for s in SEEDS for m in ('N1', 'N1b')}, 'low', 1),
        'numbers_only_missing_band': ({(s, m): (None if (s, m) == (SEEDS[0], 'N1b') else hi)
                                       for s in SEEDS for m in ('N1', 'N1b')}, 'numbers only', 0)}
    for name, (bands, want, ns) in cases.items():
        out = RD.search_reading(F, agg_with(bands), list(SEEDS))
        chk['search_%s' % name] = out['reading'] == want and len(out.get('sentences', [])) == ns
    chk['search_sqrt14_text'] = RD.search_reading(F, agg_with(cases['n1b_only_sqrt14'][0]), list(SEEDS))['sentences'][1] == q[248]

    def retest(S, Sp, R01=0.5, R1=0.4, stop=False):
        tg = {}
        for s in SEEDS:
            e1 = {'R': {'point': R1}, 'S': {'A98': S[s]}, 'Sprime': {'A98': Sp[s]}}
            if stop:
                e1['Tprime'] = {'status': 'integrity stop'}
            tg[str(s)] = {'eps': {'0.01': {'R': {'point': R01}}, '0.1': e1}}
        return RD.retest_reading(F, {}, {'step1a': {'targets': tg}, 'noise_gate_V_pass': True,
                                         'integrity': {'integrity_stop': [{'target': SEEDS[0], 'epsilon': 0.01}]
                                                       if stop else []}}, list(SEEDS))
    good = {s: [0.85, 0.95] for s in SEEDS}
    chk['retest_branch3'] = retest(good, good)['reading'] == 'branch 3'
    mid = {s: [0.5, 0.9] for s in SEEDS}
    chk['retest_branch4_equality'] = retest(mid, mid)['reading'] == 'branch 4'
    b5 = {s: [-0.1, 0.2] for s in SEEDS}
    chk['retest_branch5_endpoints'] = retest(b5, b5)['reading'] == 'branch 5'
    neg = dict(good)
    neg[SEEDS[1]] = [-0.5, -0.1]
    o = retest(good, neg)
    chk['retest_branch2_Sprime_only'] = o['reading'] == 'branch 2' and o['sentences'] == [q[286].replace('{B}', str(SEEDS[1]))]
    o = retest(neg, neg)
    chk['retest_branch2_order_S_then_Sprime'] = o['sentences'] == [q[284].replace('{B}', str(SEEDS[1])),
                                                                   q[286].replace('{B}', str(SEEDS[1]))]
    chk['retest_step1_fail'] = retest(good, good, R01=0.3, R1=0.4)['reading'].startswith('step 1 failed')
    chk['retest_step1_equal_passes'] = retest(good, good, R01=0.4, R1=0.4)['reading'] == 'branch 3'
    o = retest(good, neg, stop=True)
    chk['retest_integrity_stop_suppresses_and_records_witness'] = o['reading'] == 'integrity stop' and \
        o['sentences'] == [] and [w['sentence'] for w in o['unissued_witnesses']] == \
        [q[286].replace('{B}', str(SEEDS[1]))]
    missing = dict(good)
    missing[SEEDS[2]] = None
    chk['retest_missing_band_numbers_only'] = retest(missing, good)['reading'] == 'numbers only'
    wit = dict(missing)
    wit[SEEDS[0]] = [-0.3, -0.05]
    o = retest(wit, good)
    chk['retest_witness_despite_missing_band'] = o['reading'] == 'branch 2'
    return chk


def tamper_runs(root, cfg_path, base_run, code_entry):
    """Integrity fixtures: copies of the base run with a modified source winner file; joint re-run in each copy."""
    chk, ev = {}, {}
    final = rd_json(os.path.join(base_run, 'seed', str(SEEDS[0]), 'FINAL_IDS.json'))['ids']
    cfg = rd_json(cfg_path)
    co = RC.Cohort(cfg)
    keys = {w: {(o, i): (co.meta[w]['slot_ids'][o], co.meta[w]['cand_ids'][i])
                for o in range(1, co.meta[w]['n_occ'] + 1) for i in range(co.meta[w]['L_w'])} for w in final}
    src = SEEDS[0]
    import hashlib
    srcwin = {}
    for w in final:
        z = co.ledger(src, w)
        J, _ = RC.score_actions(z['traj'], z['probs'], co.truth[w][1])
        D = J[0] - J
        sw = [j for j in range(len(J)) if int(z['a_type'][j]) == 2]
        if sw and max(D[j] for j in sw) > 0:
            m = max(D[j] for j in sw)
            j = min((j for j in sw if D[j] == m), key=lambda j: (int(z['o_slot'][j]),
                                                                 co.meta[w]['cand_ids'][int(z['i_index'][j])].encode('utf-8')))
            o, i = int(z['o_slot'][j]), int(z['i_index'][j])
            srcwin[w] = (o, i, co.meta[w]['slot_ids'][o], co.meta[w]['cand_ids'][i])
        else:
            srcwin[w] = None
    rows = [json.loads(x) for x in open(os.path.join(base_run, 'seed', str(src), 'WINNERS.jsonl'), encoding='utf-8')]
    swap_idx = [k for k, r in enumerate(rows) if r['kind'] == 'swap']
    fixtures = {
        'duplicate_record': rows + [rows[swap_idx[0]]],
        'missing_record': [r for k, r in enumerate(rows) if k != swap_idx[1]],
        'misbound_id': [dict(r, i_id='WRONG') if k == swap_idx[2] else r for k, r in enumerate(rows)],
        'unmatched_action': [dict(r, i_index=9999) if k == swap_idx[3] else r for k, r in enumerate(rows)],
        'false_abstention': [dict(scenario_id=r['scenario_id'], seed=r['seed'], ledger='original', kind='abstain')
                             if k == swap_idx[4] else r for k, r in enumerate(rows)],
        'wrong_seed': [dict(r, seed=SEEDS[1]) if k == swap_idx[5] else r for k, r in enumerate(rows)],
    }
    for name, fx in fixtures.items():
        d = os.path.join(root, 'tamper_' + name)
        shutil.copytree(base_run, d, ignore=shutil.ignore_patterns('joint', 'pair'))
        os.chmod(os.path.join(d, 'seed', str(src), 'WINNERS.jsonl'), 0o644)
        with open(os.path.join(d, 'seed', str(src), 'WINNERS.jsonl'), 'w', encoding='utf-8') as f:
            f.write(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in fx))
        rebind(d, src, 'seed/%d/WINNERS.jsonl' % src)        # a producer-side corruption carries a consistent digest
        res = code_entry(cfg_path, d, ['joint'])
        integ = rd_json(os.path.join(d, 'joint', 'INTEGRITY.json')) if os.path.exists(os.path.join(d, 'joint', 'INTEGRITY.json')) else None
        rd = rd_json(os.path.join(d, 'joint', 'READINGS.json')) if os.path.exists(os.path.join(d, 'joint', 'READINGS.json')) else None
        exp = RS.expected_integrity(fx, final, keys, srcwin, src)
        got = {k: v for k, v in (integ or {}).get('counts', {}).items() if k.startswith('step1a|%d->' % src)}
        ok_counts = all(all(g.get(c, 0) == exp[c] for c in exp) for g in got.values()) and len(got) >= 2
        should_stop = any(exp[c] for c in exp)
        stopped = bool(integ and integ['integrity_stop'])
        chk['tamper_%s_counts' % name] = ok_counts
        chk['tamper_%s_stop_status' % name] = stopped == should_stop
        if should_stop:                                      # a missing reading fails the check (finding 19)
            rt = (rd or {}).get('retest') or {}
            inner = rt.get('withheld', rt)
            chk['tamper_%s_retest_suppressed' % name] = rd is not None and not rt.get('sentences') and \
                inner.get('reading') == 'integrity stop' and not inner.get('sentences') and \
                'unissued_witnesses' in inner and 'R_investigation' in inner
            implicated = any(exp[c] for c in ('wrong_seed_or_ledger', 'false_abstention', 'not_original_winner',
                                              'source_id_mismatch', 'bad_record'))
            chk['tamper_%s_original_implicated_hold' % name] = rd is not None and \
                bool(rd.get('item10_integrity', {}).get('original_implicated')) == implicated and \
                (not implicated or (rd.get('interpretations_held') and rd['search']['sentences'] == []))
        ev[name] = {'rc': res['rc'], 'expected': exp, 'stop_targets': (integ or {}).get('integrity_stop')}
    d = os.path.join(root, 'tamper_unbound_edit')                # an edit without its digest: the handoff stops
    shutil.copytree(base_run, d, ignore=shutil.ignore_patterns('joint', 'pair'))
    os.chmod(os.path.join(d, 'seed', str(src), 'WINNERS.jsonl'), 0o644)
    with open(os.path.join(d, 'seed', str(src), 'WINNERS.jsonl'), 'a', encoding='utf-8') as f:
        f.write(json.dumps(rows[0], ensure_ascii=False) + '\n')
    res = code_entry(cfg_path, d, ['joint'])
    st = rd_json(os.path.join(d, 'run', 'STOP.json')) if os.path.exists(os.path.join(d, 'run', 'STOP.json')) else {}
    chk['tamper_unbound_edit_stops_rc7'] = res['rc'] == 7 and st.get('category') == 'seed_products' and \
        not os.path.exists(os.path.join(d, 'joint', 'DONE'))
    return chk, ev


def rebind(run, seed, rel):
    """Update the seed product manifest and the status record for a rewritten product (fixture only)."""
    import hashlib
    mp = os.path.join(run, 'seed', str(seed), 'SHA256SUMS.txt')
    os.chmod(mp, 0o644)
    h = hashlib.sha256(open(os.path.join(run, rel), 'rb').read()).hexdigest()
    lines = [('%s  %s' % (h, rel)) if l.split(None, 1)[1].strip() == rel else l
             for l in open(mp, encoding='utf-8').read().splitlines() if l.strip()]
    with open(mp, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lines) + '\n')
    sp = os.path.join(run, 'run', 'STATUS.json')
    st = rd_json(sp)
    st['seeds'][str(seed)]['products_sha256'] = hashlib.sha256(open(mp, 'rb').read()).hexdigest()
    os.chmod(sp, 0o644)
    with open(sp, 'w', encoding='utf-8') as f:
        json.dump(st, f)


def unit_boundaries():
    from womdr import items18 as I8
    from womdr import draws as DR
    chk = {}
    chk['gate_upper_zero_fails'] = I8.usability_gate({'model_minus_CV': {'n': 10, 'mean': -1.0, 'ci95': [-2.0, 0.0]}})['pass'] is False
    chk['gate_upper_negative_passes'] = I8.usability_gate({'model_minus_CV': {'n': 10, 'mean': -1.0, 'ci95': [-2.0, -1e-12]}})['pass'] is True
    chk['gate_all_undefined_fails'] = I8.usability_gate({'model_minus_CV': {'n': 0, 'mean': None, 'ci95': None}})['pass'] is False
    g = lambda n, p, lo, hi: I8.signed_grade({'n': n, 'mean': p, 'ci95': [lo, hi]})[0]
    chk['grade_n149'] = g(149, 0.6, 0.55, 0.65) == 'cannot judge'
    chk['grade_n150_criterion'] = g(150, 0.55, 0.5000001, 0.6) == I8.SIGNED_GRADE[0]
    chk['grade_lower_equals_half'] = g(150, 0.6, 0.5, 0.7) == 'cannot judge'
    chk['grade_no_signal_endpoints'] = g(150, 0.5, 0.47, 0.53) == 'no signal'
    d = np.array([1.0, 2.0, np.nan, 4.0])
    chk['strict_band_one_undefined_draw_NA'] = DR.strict_band(d, 'A95')[0] is None
    chk['missing_ignoring_band_defined'] = DR.nan_band(d, 'F95') is not None
    chk['ordinary_quantile_any_nonfinite_NA'] = DR.ordinary_band(d, 'F95') is None
    lv = {'A95': (0.025, 0.975), 'A98': (0.00625, 0.99375), 'AF': (0.05 / 6, 1 - 0.05 / 6), 'P9875': (0.00625, 0.99375)}
    chk['levels_exact'] = all(DR.LEVEL[k] == v for k, v in lv.items())
    return chk
