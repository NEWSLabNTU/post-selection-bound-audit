"""Writes outputs/NUMBERS_TIME_NDP_01.txt and .json for make_delivery.py: the three speeds measured on 243 and the hours of NDPNet 07 zero N1 on the two cards of 118, for one process a card and for one on card 0 with two on card 1.
Two bases for one process on 118: 34.69 forwards per s (CL1144), and the draw-weighted S0 time (make_shards.py of CL1180). The gain of a second process on a free card of 118 is unknown: 0.84 (243, shared card) to 1.5 (DenseTNT on 118, 132/86).
Usage: make_numbers.py <saved output of 243 holding the three RATE lines> <record of the rehearsal>"""
import json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parents[1]; CP = H.parent; t = Path(sys.argv[1]).read_text(encoding='utf-8', errors='replace'); q = Path(sys.argv[2]).read_text(encoding='utf-8', errors='replace')
L = re.findall(r'^(\S+) RATE ([123]) processes ([\d.]+) work per s card (.*) now wanted (\d)$', t, re.M); rate = {int(n): float(r) for _, n, r, _, _ in L}; assert set(rate) == {1, 2, 3} and len(set((n, r) for _, n, r, _, _ in L)) == 3, L
best = 1  # the rule of the runner on 243: one more process must bring 5 %
for n in (2, 3):
    if rate[n] >= 1.05 * rate[best]: best = n
last = [w for _, n, _, _, w in L if n == '3'][-1]; assert int(last) == best == 1, (last, best)
one = float(re.search(r'^NDPNET arm_lines 13 .* per_s ([\d.]+)', (CP / 'cl1144_118_next/outputs/NUMBERS_CL1144_01.txt').read_text(), re.M)[1]); N1, N2 = 2996460, 3150786
A, B = N1 / one / 3600, json.loads((CP / 'cl1180_n1zero243/shards/SHARDS.json').read_text())['work_hours_118']; lo, hi = rate[2] / rate[1], 1.5
equal, mixed = (A / 2, B / 2), (A / (1 + hi), B / (1 + lo)); rest = B * (N1 + 2 * N2 + 2 * (2 * N1 + 2 * N2)) / N1  # still to come on 118 after this arm: 08 zero N1, 07 and 08 zero N2, both 0.1 m subsets
lines = [f'SPEED243 one {rate[1]} two {rate[2]} three {rate[3]} two_over_one {lo:.3f} three_over_one {rate[3] / rate[1]:.3f} chosen {best}', f'ONE_PROCESS_118 hours {A:.2f} at {one} per s, {B:.2f} draw weighted',
         f'HOURS one_and_one {equal[0]:.1f} to {equal[1]:.1f}', f'HOURS one_and_two {mixed[0]:.1f} with the gain 1.5 to {mixed[1]:.1f} with the gain {lo:.2f}', f'LATER on 118 after this arm {rest:.0f} hours of one process, two cards {rest / 2:.0f} with one process each, {rest / 2 / hi:.0f} with the gain 1.5']
g, o = (r'^\S+ GIVES_WAY before 20261007_s\d\d$', r'^\S+ GOES_ON with 20261007_s\d\d$')
x = dict(equal=[f'{v:.1f}' for v in equal], mixed=[f'{v:.1f}' for v in mixed], later=f'{rest / 2:.0f}', later_gain=f'{rest / 2 / hi:.0f}', more=f'{mixed[1] - equal[1]:.1f}', rx_gives=g, n_gives=len(re.findall(g, q, re.M)), rx_goes=o, n_goes=len(re.findall(o, q, re.M))); assert x['n_gives'] >= 2 and x['n_goes'] >= 2, x
(H / 'outputs/NUMBERS_TIME_NDP_01.txt').open('x', encoding='utf-8', newline='\n').write('\n'.join(lines) + '\n'); (H / 'outputs/NUMBERS_TIME_NDP_01.json').open('x', encoding='utf-8', newline='\n').write(json.dumps(x, ensure_ascii=False, indent=1)); print('\n'.join(lines)); print(json.dumps(x, ensure_ascii=False, indent=1))
