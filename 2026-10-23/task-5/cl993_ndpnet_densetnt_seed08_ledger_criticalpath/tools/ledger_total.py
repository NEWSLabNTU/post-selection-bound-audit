"""GPU time of the NDPNet / DenseTNT WOMD prediction workload from MEASURED throughput.

Usage: python -B ledger_total.py <K31_COUNTS.txt> --ndpnet <forwards/s> --densetnt <forwards/s> [--seeds 3] [--cards 1 2 3]

Forward counts per seed are parsed from the cl991 count output (K31_COUNTS.txt), not typed here:
  main ledger (S0 + D + R + O), noise reading subset (N1/N1b at 0.1 m + N2 both eps), remaining noise amplitudes.
The rates are inputs (measured forwards per second of committed rows, model load excluded); the script estimates nothing.
Assumption printed with the result: a noise forward costs the same as a main-ledger forward of the same model.
Wall time for N cards assumes the work splits evenly over N identical cards with no contention (a lower bound).
"""
import argparse
import re

ap = argparse.ArgumentParser()
ap.add_argument('counts')
ap.add_argument('--ndpnet', type=float, required=True)
ap.add_argument('--densetnt', type=float, required=True)
ap.add_argument('--seeds', type=int, default=3)
ap.add_argument('--cards', type=int, nargs='+', default=[1, 2, 3])
a = ap.parse_args()

text = open(a.counts, encoding='utf-8').read()
main = int(re.search(r'^S0 \d+ D \d+ R \d+ O \d+ total (\d+)$', text, re.M).group(1))
subset = int(re.search(r'^reading-bearing subset .* (\d+) ratio', text, re.M).group(1))
rest = int(re.search(r'^remaining deltas .* (\d+) ratio', text, re.M).group(1))
print(f'forwards per seed: main {main}; noise reading subset {subset}; noise remaining {rest}')
print('assumption: noise forward cost = main-ledger forward cost; even split over identical cards')
grand = {}
for model, rate in (('NDPNet', a.ndpnet), ('DenseTNT', a.densetnt)):
    h = {k: v / rate / 3600 for k, v in (('main', main), ('subset', subset), ('rest', rest))}
    seed_total = sum(h.values())
    print(f'{model} rate {rate} fwd/s: per seed main {h["main"]:.1f} h, subset {h["subset"]:.1f} h, '
          f'rest {h["rest"]:.1f} h, all {seed_total:.1f} h; {a.seeds} seeds {a.seeds * seed_total:.1f} h')
    grand[model] = (a.seeds * h['main'], a.seeds * (h['main'] + h['subset']), a.seeds * seed_total)
labels = ('main ledgers only', 'main + noise reading subset', 'main + all noise')
for i, label in enumerate(labels):
    total = sum(v[i] for v in grand.values())
    walls = '; '.join(f'{n} card(s) {total / n:.1f} h = {total / n / 24:.2f} d' for n in a.cards)
    print(f'both models, {label}: {total:.1f} card-hours; {walls}')
