"""The two replacement operators of diag_float64_r3.py against a plain loop on random data, and three wrong variants that must differ.  CPU."""
import sys
from pathlib import Path
import torch
src = (Path(__file__).resolve().parent / 'diag_float64_r3.py').read_text(encoding='utf-8')
ns = {}
exec(src[src.index('def gathered('):src.index('def to_double(')], ns)
torch.manual_seed(3)
counts = torch.tensor([5, 9, 4])
batch = torch.tensor([0] * 3 + [1] * 6 + [2] * 2)
pairs = torch.stack([torch.where(torch.rand(7) < 0.3, torch.tensor(-1), torch.randint(0, int(counts[b]), (7,))) for b in batch]).int()
q, k = torch.randn(len(batch), 2, 3, dtype=torch.float64), torch.randn(int(counts.sum()), 2, 3, dtype=torch.float64)
w = torch.randn(len(batch), 7, 2, dtype=torch.float64)
start = [0, 5, 14]


def loops(start, skip=True):
    a, v = torch.zeros(len(batch), 7, 2, dtype=torch.float64), torch.zeros_like(q)
    for i, b in enumerate(batch.tolist()):
        for j, p in enumerate(pairs[i].tolist()):
            if p < 0 and skip:
                continue
            for h in range(2):
                a[i, j, h] = float((q[i, h] * k[start[b] + p, h]).sum())
                v[i, h] += w[i, j, h] * k[start[b] + p, h]
    return a, v


ns_small = dict(ns)
got = ns['pair_weight'](None, counts, batch, pairs, q, k), ns['pair_value'](None, counts, batch, pairs, w, k)
close = lambda x, y: all(torch.allclose(a, b, rtol=0, atol=1e-12) for a, b in zip(x, y))
ns['blocks'] = lambda ip, f: [slice(s, s + 2) for s in range(0, len(ip), 2)]
blocked = ns['pair_weight'](None, counts, batch, pairs, q, k), ns['pair_value'](None, counts, batch, pairs, w, k)
good = close(got, loops(start)) and close(blocked, loops(start))
bad = [not close(got, loops([0, 0, 0])), not close(got, loops(start, skip=False)), not close((got[0], got[1] * 1.001), loops(start))]
print('OPS_EQUAL_LOOP', good, 'WRONG_VARIANTS_CAUGHT', sum(bad), 'of', len(bad))
print('TEST', 'PASS' if good and all(bad) else 'FAIL')
sys.exit(0 if good and all(bad) else 1)
