"""The sum check of run_acted40.py on flags moved by one window, and on one flag that is missing."""
import sys
from math import fsum
from pathlib import Path
sys.path.insert(0, 'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
import made40 as d, numpy as np, check_records40 as K
for s in sys.argv[1:]:
    f = Path(s); v = K.record((f / 'F_acted').read_bytes())[1]; t = K.record((f / 'F_statistics').read_bytes())[1]
    w2 = fsum(K.record((f / 'F_product').read_bytes())[1]['W2']) / d.n
    def go(v):
        A, F = v['S|F0'] == 1, v['N6|F0'] == 1; X, Y = t['S|F0'] - t['baseline'], t['N6|F0'] - t['baseline']; m = lambda x: fsum(x) / d.n
        U, I, Z = A & ~F, A & F, ~A & F
        return abs(w2 - (m(U * X) + m(I * (X - Y)) - m(Z * Y))) < 1e-9, [int(q.sum()) for q in (U, I, Z, ~A & ~F)], int((U.astype(int) + I + Z + (~A & ~F)).sum())
    print(f.name, 'as sealed', go(v), '| moved by one window', go({k: np.roll(x, 1) for k, x in v.items()}))
    for k, a in (('N6|F0', 1), ('N6|F0', 0), ('S|F0', 0)):
        x = {q: y.copy() for q, y in v.items()}; x[k][np.flatnonzero((x[k] == a) & (x['replaceable'] == 1))[0]] = np.nan
        print('    one flag of %s missing where it was %d: sum holds, kinds, total of the kinds' % (k, a), go(x))
    x = {q: np.random.default_rng(0).integers(0, 2, d.n) * 1. for q in v}; print('    random flags: total of the kinds', go(x)[2])
