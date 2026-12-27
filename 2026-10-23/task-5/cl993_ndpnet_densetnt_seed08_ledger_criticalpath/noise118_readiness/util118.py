"""GPU1 utilisation and memory of the 12-11 DenseTNT run on 118, from dense_x118/results/samples.txt. Prints only.
Usage: python -B util118.py"""
import statistics
from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'dense_x118/results/samples.txt'
acc = {}
for line in p.read_text().splitlines():
    if line.startswith('GPU '):
        i, util, used, total = [x.strip() for x in line[4:].split(',')]
        acc.setdefault(i, []).append((float(util.split()[0]), float(used.split()[0])))
for i, v in sorted(acc.items()):
    print(f'GPU{i} samples {len(v)} util_mean {statistics.fmean(a for a, _ in v):.1f} util_median {statistics.median(a for a, _ in v):.0f} mem_max_MiB {max(b for _, b in v):.0f}')
