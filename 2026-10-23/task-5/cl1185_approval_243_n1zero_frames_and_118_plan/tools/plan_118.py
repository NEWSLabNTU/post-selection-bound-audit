"""CL1185: finish times of three ways to use the two cards of 118 and the card of 243 for the noise arms of DenseTNT and NDPNet (WOMD, K31).
Work is counted in forwards from saved tables; every speed is printed with its source; what is assumed is marked ASSUMED. No server is contacted.
Usage: python -B plan_118.py <T5>"""
import datetime as D, re, sys
from pathlib import Path

B = Path(sys.argv[1]) / 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath'
hours = (B / 'noise118_readiness/HOURS118_20261213.txt').read_text(encoding='utf-8'); num = (B / 'cl1144_118_next/outputs/NUMBERS_CL1144_01.txt').read_text(encoding='utf-8'); abd = (B / 'cl1147_118_abd/outputs/NUMBERS_ABD_01.txt').read_text(encoding='utf-8')
n2, n1 = map(int, re.search(r'N2_without_O (\d+) N1 (\d+)', hours).groups()); subset = int(re.search(r'reading_subset (\d+)', hours).group(1))
two = float(re.search(r'^D 2 processes per_s ([\d.]+)', abd, re.M).group(1)); ndp = float(re.search(r'^NDPNET arm_lines .* per_s ([\d.]+)', num, re.M).group(1))
dense = 3 * (n2 + subset) / two / 3600; ndpw = 3 * (n1 + n2 + subset) / ndp / 3600
print('COUNTS per seed: zero N1', n1, 'zero N2 without O', n2, '0.1 m reading subset', subset)
print(f'SPEED DenseTNT 118, two processes on one card, measured {two} per s; NDPNet 118, one process, measured {ndp} per s')
print(f'WORK DenseTNT zero N2 + subset, three seeds: {dense:.1f} card-h on 118 ({3 * n2 / two / 3600:.1f} + {3 * subset / two / 3600:.1f})')
print(f'WORK NDPNet zero N1 + zero N2 + subset, three seeds: {ndpw:.1f} card-h on 118 with one process')
S243, S118 = D.datetime(2026, 12, 14, 15, 30), D.datetime(2026, 12, 15, 0, 0)
print('ASSUMED start 243', S243, '; both cards of 118 free', S118, '; nothing else stops the cards; the owner and the approvals are in time; NDPNet runs on 118 at the same rows per second as measured')
f = lambda t: t.strftime('%m-%d %H:%M')


def run(plan, gain, ratio):  # hours from S118; 243 works at ratio x 118; gain of several NDPNet processes on one card
    left = ndpw / gain - (S118 - S243).total_seconds() / 3600 * ratio; d = dense; t = 0.0; dt = 0.05; td = tn = None
    while td is None or tn is None:
        c = {'A dense first, both cards': (2, 0), 'B one card each': (1, 1), 'C ndpnet first, both cards': (0, 2)}[plan]
        cd, cn = (c if td is None and tn is None else (0, 2) if td is not None else (2, 0))
        t += dt
        if td is None:
            d -= cd * dt
            if d <= 0: td = t
        if tn is None:
            left -= (cn + ratio) * dt
            if left <= 0: tn = t
    return S118 + D.timedelta(hours=td), S118 + D.timedelta(hours=tn)


for plan in ('A dense first, both cards', 'B one card each', 'C ndpnet first, both cards'):
    for gain, ratio in ((1.5, 1.0), (1.5, 0.62), (1.0, 1.0), (1.0, 0.62)):
        a, b = run(plan, gain, ratio); print(f'PLAN {plan} | NDPNet gain {gain} 243 speed {ratio} | DenseTNT done {f(a)} | NDPNet done {f(b)}')
