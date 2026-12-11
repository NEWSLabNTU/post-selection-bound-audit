"""Upper-bound size of a landed-displacement record (per perturbed object: int64 id + float32 21x2), option A, one seed.

Reads the window table (T5 copy, 7ebad77d). N1 and N1b at delta 0.1: one record per forward; N1 moves 1 object,
N1b moves the n roster slots; N2 (epsilon 0.1 and 0.01): one record per window, n + L objects. Zero-amplitude arms
store nothing (landed displacement is exactly zero there; check P shows the inputs equal).
"""
import hashlib, json, sys
from pathlib import Path
p = Path(sys.argv[1])
assert hashlib.sha256(p.read_bytes()).hexdigest() == '7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90'
rows = [json.loads(x) for x in p.read_text().splitlines()]
per_obj = 8 + 21 * 2 * 4
nl = sum((len(r['roster']) - 1) * len(r['outside']) for r in rows)
nln = sum((len(r['roster']) - 1) ** 2 * len(r['outside']) for r in rows)
n2 = sum(len(r['roster']) - 1 + len(r['outside']) for r in rows)
print('windows', len(rows), 'sum n*L', nl, 'sum n*n*L', nln, 'sum n+L', n2, 'bytes per object', per_obj)
b_n1, b_n1b, b_n2 = nl * per_obj, nln * per_obj, 2 * n2 * per_obj
print('N1 delta0.1 objects', nl, 'GB', round(b_n1 / 1e9, 2))
print('N1b delta0.1 objects', nln, 'GB', round(b_n1b / 1e9, 2))
print('N2 two epsilons objects', 2 * n2, 'GB', round(b_n2 / 1e9, 3))
print('option A landed total GB', round((b_n1 + b_n1b + b_n2) / 1e9, 2), 'mean N1b objects per forward', round(nln / nl, 2))
print('option B adds N1/N1b at 0.3/1.0/3.0: GB', round(3 * (b_n1 + b_n1b) / 1e9, 2))
