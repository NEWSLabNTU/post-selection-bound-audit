"""CL771 reviewer recompute of CL715 K3 (report sections 7, 8): stored points/bands per seed from local copies (P7 e6ab9d68,
T1_B1 x3), widening by the report's b, registered reading flags (x>0, x>Delta) before/after; three-system rows from P7.
Reads the report table text for b and the executor's printed values; compares numerically."""
import csv, json, re, sys
T5 = sys.argv[1]
p7 = json.load(open(T5 + '/cl231_policy_stage_real_run/results/runs/own/report_P7.json'))
delta = float(p7['delta_mm'])
t1 = {'20261007': 'cl152_seed2_oracle_descriptives/results/out/T1_B1.csv',
      '20261006': 'cl182_seed1_scoring_store_b6/results/desc_fetch/desc/out/T1_B1.csv',
      '20261008': 'cl167_seed3_scoring_and_descriptives/results/out/T1_B1.csv'}
def pv(pol, key, seed):
    d = p7['policies'][pol]['per_system'][seed][key]; b = d['band']; return d['value'], b['low'], b['high']
def ms(pol, key):
    d = p7['policies'][pol]['mean_of_systems'][key]; b = d['band']; return d['value'], b['low'], b['high']
MAP = {'H（收益空间）': None, 'U(R_swap)': ('R_swap', '1_U'), 'U(H_cv)': ('H_cv', '1_U'), 'U(G_direct)': ('G_direct', '1_U'),
       'U(P_del)': ('P_del', '1_U'), 'θ1': ('P_del', '4_theta1'), 'θ2': ('P_del', '4_theta2'), 'θ3': ('G_direct', '4_F_excess'),
       'θ4': ('G_direct', '4_F')}
flags = lambda x: (x > 0, x > delta)
rep = open(T5 + '/cl715_autobot_single_sample_ledger/REPORT_CL715_FINAL_20261129.md', encoding='utf-8').read().splitlines()
k3 = [l for l in rep[273:304] if l.startswith('| ') and '|---' not in l and '读数' not in l]
bad = 0; nrow = 0; minrel = []
for l in k3:
    c = [x.strip() for x in l.strip('|').split('|')]
    name, seed = c[0], c[1]
    pt = float(c[2]); lo, hi = [float(x) for x in c[3].strip('[]').split(',')]
    b = float(c[4]); wlo, whi = [float(x) for x in c[5].strip('[]').split(',')]
    if MAP[name] is None:
        r = [x for x in csv.DictReader(open(T5 + '/' + t1[seed], encoding='utf-8')) if x['item'] == 'H (oracle headroom)' and x['stratum'] == 'all']
        assert len(r) == 1; sv = (float(r[0]['value']), float(r[0]['band_low']), float(r[0]['band_high']))
    else:
        sv = pv(*MAP[name], seed)
    ok_store = abs(sv[0] - pt) < 6e-6 and abs(sv[1] - lo) < 6e-6 and abs(sv[2] - hi) < 6e-6
    ok_wid = abs((sv[1] - b) - wlo) < 1e-4 and abs((sv[2] + b) - whi) < 1e-4
    band_same = flags(sv[1]) == flags(sv[1] - b) and flags(sv[2]) == flags(sv[2] + b)
    pt_same = flags(sv[0]) == flags(sv[0] - b) == flags(sv[0] + b)
    rep_flag = (c[6] == '是', c[7] == '是')
    # distance of nearest band end to 0 or Delta, in units of b
    dist = min(abs(sv[1]), abs(sv[2]), abs(sv[1] - delta), abs(sv[2] - delta)) / b
    minrel.append((dist, name, seed))
    nrow += 1
    if not (ok_store and ok_wid and (band_same, pt_same) == rep_flag):
        bad += 1; print('MISMATCH', name, seed, sv, c)
print('delta_mm', delta, 'rows', nrow, 'mismatch', bad)
print('nearest band end to 0/Delta in units of b (3 smallest):', sorted(minrel)[:3])
# three-system rows (X3)
x3 = [l for l in rep if l.startswith('| U(') or l.startswith('| θ')]
x3 = [l for l in x3 if 'P7 ' in l]
b3bad = 0
for l in x3:
    c = [x.strip() for x in l.strip('|').split('|')]
    name = c[0]; sv = ms(*MAP[name]) if name.startswith('U') else (p7['theta'][{'θ1':'theta1','θ2':'theta2','θ3':'theta3','θ4':'theta4'}[name]]['value'],
          p7['theta'][{'θ1':'theta1','θ2':'theta2','θ3':'theta3','θ4':'theta4'}[name]]['band']['low'], p7['theta'][{'θ1':'theta1','θ2':'theta2','θ3':'theta3','θ4':'theta4'}[name]]['band']['high'])
    pt = float(c[2]); lo, hi = [float(x) for x in c[3].strip('[]').split(',')]
    bs = [float(x) for x in c[4].split('/')]; b3 = float(c[5])
    ok = abs(sv[0]-pt) < 6e-6 and abs(sv[1]-lo) < 6e-6 and abs(sv[2]-hi) < 6e-6 and abs(sum(bs)/3 - b3) <= 0.5e-4 + 0.01*b3
    same = flags(sv[1]) == flags(sv[1]-b3) and flags(sv[2]) == flags(sv[2]+b3)
    if not (ok and same and c[7] == '是'): b3bad += 1; print('X3 MISMATCH', name, sv, c)
print('X3 rows', len(x3), 'mismatch', b3bad)
hpts = [float([x for x in csv.DictReader(open(T5 + '/' + t1[s], encoding='utf-8')) if x['item'] == 'H (oracle headroom)' and x['stratum'] == 'all'][0]['value']) for s in t1]
print('H three-point mean', sum(hpts)/3, 'flags', flags(sum(hpts)/3), flags(sum(hpts)/3 - 0.0758), flags(sum(hpts)/3 + 0.0758))
