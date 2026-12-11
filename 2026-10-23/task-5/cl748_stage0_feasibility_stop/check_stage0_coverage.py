# Reviewer's label-free recomputation from stage-0 real output: kappa / integer rule, coverage shares,
# adjacent-window gaps, and an upper bound on retention for ANY permutation family with uniform within-window donors.
import csv, json, sys, statistics as st
from fractions import Fraction as F
base = sys.argv[1]
d = json.load(open(base + '/stage0.json', encoding='utf-8'))['retention']
for role in ('slot', 'cand'):
    r = d['rule'][role]; N, S1, S2 = r['N_r'], r['S_1'], r['S_2']
    R1, R2 = F(S1, 19 * N), F(S2, 19 * N)
    print(f'{role}: N={N} S1={S1} S2={S2} R1={float(R1):.4f} R2={float(R2):.4f} kappa={float((R2-R1)/(1-R1)):.4f} '
          f'lhs={2*(S2-S1)} rhs={19*N-S1} passes={2*(S2-S1) > 19*N-S1}')
rows = list(csv.DictReader(open(base + '/overlap_pairs.csv', encoding='utf-8')))
both = [r for r in rows if int(r['slot_W1']) > 0 and int(r['slot_W2']) > 0]
gaps = [(int(r['window_2'].split('|')[1]) - int(r['window_1'].split('|')[1])) / 1e6 for r in both]
q = st.quantiles(gaps, n=4)
print(f'pairs all={len(rows)} both derived={len(both)} gap_s min={min(gaps):.0f} q1={q[0]:.0f} median={st.median(gaps):.0f} q3={q[2]:.0f} max={max(gaps):.0f}')
# entry totals: each replaceable window once (window ids from both columns with W>0)
win = {}
for r in rows:
    for k, s in (('window_1', '1'), ('window_2', '2')):
        if int(r['slot_W' + s]) > 0:
            win[r[k]] = (int(r['slot_W' + s]), int(r['cand_W' + s]))
ns = sum(v[0] for v in win.values()); nc = sum(v[1] for v in win.values()); na = sum(v[0] * v[1] for v in win.values())
ms = sum(int(r['slot_inter']) for r in both); mc = sum(int(r['cand_inter']) for r in both)
ma = sum(int(r['slot_inter']) * int(r['cand_inter']) for r in both)
print(f'replaceable windows seen in pairs={len(win)} entries slot={ns} cand={nc} action={na}')
print(f'coverage upper bound (2 x pairs / entries): slot {2*ms/ns:.4f} cand {2*mc/nc:.4f} action {2*ma/na:.5f}')
# best possible retention for any family whose donor is uniform within each window: P(same) <= m / max(n1, n2)
for role in ('slot', 'cand'):
    num = sum(int(r[role + '_inter']) ** 2 / max(int(r[role + '_W1']), int(r[role + '_W2'])) for r in both if int(r[role + '_inter']))
    den = sum(int(r[role + '_inter']) for r in both)
    R1 = F(d['rule'][role]['S_1'], 19 * d['rule'][role]['N_r'])
    Rmax = num / den
    print(f'{role}: max retention over any uniform-donor coupling = {Rmax:.4f}; kappa_max = {(Rmax - float(R1)) / (1 - float(R1)):.4f}; '
          f'family-2 IoU expectation = {sum(int(r[role+"_inter"])**2/int(r[role+"_union"]) for r in both if int(r[role+"_inter"]))/den:.4f}')
