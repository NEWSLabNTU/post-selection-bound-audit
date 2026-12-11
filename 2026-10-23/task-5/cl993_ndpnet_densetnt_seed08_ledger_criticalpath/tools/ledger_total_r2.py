"""GPU time of the NDPNet / DenseTNT WOMD prediction workload from MEASURED throughput (r2: either rate may be omitted).

Supersedes ledger_total.py (r1 required both rates; r1 is kept unchanged with its self-test output).
Usage: python -B ledger_total_r2.py <K31_COUNTS.txt> [--ndpnet <fwd/s>] [--densetnt <fwd/s>] [--seeds 3] [--cards 1 2 3]
           [--label TEXT]

Forward counts per seed are parsed from the cl991 count output (K31_COUNTS.txt), not typed here:
  main ledger (S0 + D + R + O), noise reading subset (N1/N1b at 0.1 m + N2 both eps), remaining noise amplitudes.
Rates are inputs (committed forwards per second); the script estimates nothing. --label is printed first so the
output names the reading it used (host, card, time, windows).
Assumptions printed with the result: a noise forward costs the same as a main-ledger forward of the same model;
work splits evenly over N identical cards with no contention (a lower bound on wall time).
"""
import argparse
import re

ap = argparse.ArgumentParser()
ap.add_argument('counts')
ap.add_argument('--ndpnet', type=float)
ap.add_argument('--densetnt', type=float)
ap.add_argument('--seeds', type=int, default=3)
ap.add_argument('--cards', type=int, nargs='+', default=[1, 2, 3])
ap.add_argument('--label', default='')
a = ap.parse_args()
if a.ndpnet is None and a.densetnt is None:
    ap.error('give at least one measured rate')

text = open(a.counts, encoding='utf-8').read()
main = int(re.search(r'^S0 \d+ D \d+ R \d+ O \d+ total (\d+)$', text, re.M).group(1))
subset = int(re.search(r'^reading-bearing subset .* (\d+) ratio', text, re.M).group(1))
rest = int(re.search(r'^remaining deltas .* (\d+) ratio', text, re.M).group(1))
if a.label:
    print('reading:', a.label)
print(f'forwards per seed: main {main}; noise reading subset {subset}; noise remaining {rest}')
print('assumptions: noise forward cost = main-ledger forward cost; even split over identical cards')
labels = ('main ledgers only', 'main + noise reading subset', 'main + all noise')
for model, rate in (('NDPNet', a.ndpnet), ('DenseTNT', a.densetnt)):
    if rate is None:
        print(f'{model}: no measured rate given; not computed')
        continue
    h = {k: v / rate / 3600 for k, v in (('main', main), ('subset', subset), ('rest', rest))}
    seed_total = sum(h.values())
    print(f'{model} rate {rate} fwd/s: per seed main {h["main"]:.1f} h, subset {h["subset"]:.1f} h, '
          f'rest {h["rest"]:.1f} h, all {seed_total:.1f} h')
    totals = (a.seeds * h['main'], a.seeds * (h['main'] + h['subset']), a.seeds * seed_total)
    for label, total in zip(labels, totals):
        walls = '; '.join(f'{n} card(s) {total / n:.1f} h = {total / n / 24:.1f} d' for n in a.cards)
        print(f'{model} {a.seeds} seeds, {label}: {total:.1f} card-hours; {walls}')
