"""CL1185, second table: NDPNet split by seed, so that the zero and the positive rows of one seed come from one host. 243 takes seed 06, the two cards of 118 take seeds 07 and 08.
Same sources as plan_118.py. What is assumed is marked ASSUMED. No server is contacted.
Usage: python -B plan_118_r2.py <T5>"""
import datetime as D, re, sys
from pathlib import Path

B = Path(sys.argv[1]) / 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath'
hours = (B / 'noise118_readiness/HOURS118_20261213.txt').read_text(encoding='utf-8'); num = (B / 'cl1144_118_next/outputs/NUMBERS_CL1144_01.txt').read_text(encoding='utf-8'); abd = (B / 'cl1147_118_abd/outputs/NUMBERS_ABD_01.txt').read_text(encoding='utf-8')
n2, n1 = map(int, re.search(r'N2_without_O (\d+) N1 (\d+)', hours).groups()); subset = int(re.search(r'reading_subset (\d+)', hours).group(1))
two = float(re.search(r'^D 2 processes per_s ([\d.]+)', abd, re.M).group(1)); ndp = float(re.search(r'^NDPNET arm_lines .* per_s ([\d.]+)', num, re.M).group(1))
dense = 3 * (n2 + subset) / two / 3600; seed = (n1 + n2 + subset) / ndp / 3600
S243, S118 = D.datetime(2026, 12, 14, 15, 30), D.datetime(2026, 12, 15, 0, 0); h = lambda x: D.timedelta(hours=x); f = lambda t: t.strftime('%m-%d %H:%M')
gb = float(re.search(r'^STORAGE_GB without_O zero [\d.]+ reading_subset ([\d.]+)', hours, re.M).group(1))
print(f'WORK NDPNet per seed {seed:.1f} card-h on 118 with one process; DenseTNT remaining {dense:.1f} card-h'); print(f'STORAGE DenseTNT 0.1 m subset per seed {gb} GB, three seeds {3 * gb:.0f} GB')
print('ASSUMED start 243', S243, '; both cards of 118 free', S118, '; approvals and the owner in time; disk of 118 not in the way')
for plan in ('A DenseTNT first on 118', 'C NDPNet first on 118'):
    for gain, ratio in ((1.5, 1.0), (1.5, 0.62), (1.0, 1.0), (1.0, 0.62)):
        s06 = S243 + h(seed / gain / ratio); two_seeds = 2 * seed / gain / 2
        if plan[0] == 'A': d = S118 + h(dense / 2); n = d + h(two_seeds)
        else: n = S118 + h(two_seeds); d = n + h(dense / 2)
        print(f'PLAN {plan} | NDPNet gain {gain} 243 speed {ratio} | DenseTNT done {f(d)} | NDPNet 07 08 on 118 done {f(n)} | NDPNet 06 on 243 done {f(s06)} | NDPNet all done {f(max(n, s06))}')
