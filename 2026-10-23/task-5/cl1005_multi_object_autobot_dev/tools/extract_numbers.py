"""Print the CL1005 real-run numbers needed for the report (from SUMMARY.json / RUN_CHECKS.json).  usage: extract_numbers.py DIR"""
import json
import os
import sys

d = sys.argv[1]
S = json.load(open(os.path.join(d, 'SUMMARY.json'), encoding='utf-8'))
K = json.load(open(os.path.join(d, 'RUN_CHECKS.json'), encoding='utf-8'))
r = S['results']
SY = ('20261006', '20261007', '20261008')


def f(x):
    return 'NA' if x is None else ('%+.3f' % x)


def band(q):
    b = q.get('band') or {}
    return f(q.get('value')), (f(b.get('low')) if b.get('usable') else 'NA'), (f(b.get('high')) if b.get('usable') else 'NA')


def ep(e):
    return '%s [%s, %s] %s' % (f(e['value']), f(e['low']), f(e['high']), e['state'])


rd = r['readings']
print('meta', S['meta']['started'], S['meta']['finished'], S['meta']['script_sha256'])
print('== main S_k - N6 (avg)')
for k in ('2', '3', '5'):
    print(k, ep(rd['main_S_k_minus_N6_three_system_average'][k]))
print('reading', rd['main_reading'])
for s in SY:
    print(s, '  '.join('k%s %s' % (k, ep(rd['main_per_system_descriptive'][s][k])) for k in ('2', '3', '5')))
print('S(F0)-N6 reproduced', ep(rd['S(F0)_minus_N6_reproduced']))
for key in ('S_k_minus_S(F0)', 'S_k_increment_over_Cmed', 'sensitivity_Stune_k_minus_N6', 'sensitivity_Stune_k_minus_S_k'):
    print('==', key)
    for k in ('2', '3', '5'):
        e = rd[key][k]
        print(k, ep(e), ('exceeds_Delta=%s' % e.get('exceeds_Delta')) if 'exceeds_Delta' in e else '')
print('== per-system S_k - S(F0), inc over C-med, Stune - S_k')
for s in SY:
    pa = r['systems'][s]['pairs']
    for k in ('2', '3', '5'):
        print(s, k, 'S_k-S', band(pa['S_%s - S(F0)' % k]['1_U']), 'inc', band(pa['inc: S_%s - C-med(P10)' % k]['1_U']),
              'Stune-S', band(pa['Stune_%s - S_%s' % (k, k)]['1_U']), 'Stune-N6', band(pa['Stune_%s - N6(F0)' % k]['1_U']))
    print(s, 'S(F0)-N6', band(pa['S(F0) - N6(F0)']['1_U']), 'inc S', band(pa['inc: S|F0 - C-med(P10)']['1_U']))
print('== arms (avg)')
for nm, a in r['average']['arms'].items():
    print(nm, 'inc', band(a['1_U_increment_over_Cmed']), 'add_inc', band(a['additive_increment_over_Cmed']),
          'rate', a['2_action_rate_count']['value'],
          'D<0', a['5_share_of_acted_D<0']['value'], 'pred', band(a.get('9_pred_mean_acted', {'value': None})),
          'real', band(a.get('9_real_mean_acted', {'value': None})), 'sizes', a['combination_size_counts'])
for s in SY:
    for nm, a in r['systems'][s]['arms'].items():
        print(s, nm, 'acted', a['2_action_rate_count']['acted'], 'sizes', a['combination_size_counts'],
              'inc', band(a['1_U_increment_over_Cmed']))
print('== posthoc (avg and per system)')
ph = r['average']['posthoc']
for nm in sorted(ph):
    if nm == 'H_on_pool_windows':
        continue
    print(nm, band(ph[nm]), ' | ', '  '.join('%s %s' % (s, band(r['systems'][s]['posthoc'][nm])) for s in SY))
print('H_on_pool', {k: band(v) for k, v in ph['H_on_pool_windows'].items()})
print('posthoc additive (avg)', {k: f(v['value']) for k, v in r['average']['posthoc_additive'].items()})
print('ratios', json.dumps(rd['posthoc_ratios']))
for s in SY:
    p_ = r['systems'][s]['posthoc']
    print(s, 'Hk/H1', [round(p_['H_%s' % k]['value'] / p_['H_1']['value'], 4) for k in ('2', '3', '5')],
          'Hp/H pool', [round(p_['Hp_%s' % k]['value'] / p_['H_on_pool_windows'][k]['value'], 4) for k in ('1', '2', '3', '5')])
print('== additive approximation (avg)')
for nm, a in r['average']['additive_approximation'].items():
    if not a or 'traj_abs_diff_mm' not in a:
        print(nm, a); continue
    t, g = a['traj_abs_diff_mm'], a['gain_additive_minus_real_mm']
    print(nm, 'n', a['n_combinations'], 'traj med %.2f mean %.2f q75 %.2f max %.1f' % (t['median'], t['mean'], t['q75'], t['max']),
          '| gain add-real med %+.2f mean %+.2f q25 %+.2f q75 %+.2f' % (g['median'], g['mean'], g['q25'], g['q75']),
          '| r', None if a['pearson_additive_vs_real_gain'] is None else round(a['pearson_additive_vs_real_gain'], 3),
          'rho', None if a['spearman_additive_vs_real_gain'] is None else round(a['spearman_additive_vs_real_gain'], 3))
print('== forwards (avg)')
for nm, v in r['average']['new_forwards_per_window'].items():
    print(nm, json.dumps(v))
print(json.dumps(r['average']['menu_forwards']))
print('== checks')
for s, c in K['systems'].items():
    print(s, json.dumps(c['checks']), 'max_abs_diff', c['max_abs_diff'], 'pass1', c['pass1_seconds'], 'pass2', c['pass2_seconds'],
          'fw', {k: v for k, v in c['forwards'].items() if k != 'model'}, 'threads', c['forwards']['model'].get('torch_threads'),
          'gate', json.dumps(c['truth_gate'])[:200], 'same_truth', c['truth_identical_to_first'], 'empty_pool', c['donor_pool_empty_replaceable_windows'])
for s in SY:
    print(s, 'S|F0', [(x['chosen']['alpha'], x['chosen']['lam'], x['chosen']['tau']) for x in r['per_fold'][s]['S|F0']])
    for k in ('2', '3', '5'):
        print(s, 'Stune', k, [(x['chosen']['alpha'], x['chosen']['lam'], x['chosen']['tau']) for x in r['per_fold'][s]['Stune_%s' % k]])
