"""CL1179 item 2: the card's rows of the full run against cpu_reference.py's rows, the first 66 records of the last root by name; limits as in start_check.py (64 same first choices, 63 Top-1 paths within 1 cm). Counts only.
Usage: CL1148_SET=full_v1 python -B check_last_root.py <root> <reference set> [--other-seed | --other-root <root>]"""
import sys
import numpy as np, ctrain_lib as L, ego_arrays as E

root, ref, bad = sys.argv[1], L.BASE / sys.argv[2], 0; assert root == E.all_roots()[-1], 'not the last root by name'
card_root = sys.argv[4] if '--other-root' in sys.argv else root
for i, seed in enumerate(L.SEEDS):
    other = L.SEEDS[(i + 1) % 3] if '--other-seed' in sys.argv else seed; a, b = np.load(L.OUT / f'pred/ndpnet/{seed}/{card_root}.npz'), np.load(ref / f'pred/ndpnet/{other}/{root}.npz'); n = 66
    if not (len(b['top']) == n and np.array_equal(a['scene'][:n], b['scene']) and np.array_equal(a['sdc'][:n], b['sdc'])): print('LAST_ROOT', seed, 'FAIL other records'); bad += 1; continue
    k = np.arange(n); d = np.abs(a['xy60'][k, a['top'][:n], :30] - b['xy60'][k, b['top'], :30]).max((1, 2)); same, near = int((a['top'][:n] == b['top']).sum()), int((d < 0.01).sum()); ok = same >= 64 and near >= 63; bad += not ok
    e = np.abs(a['xy60'][:n, :, :30] - b['xy60'][:, :, :30]).max((1, 2, 3)); print('LAST_ROOT', root, seed, 'PASS' if ok else 'FAIL', 'records', n, 'same_choice', same, 'within_1cm', near, 'six modes: records over 1e-4 m', int((e > 1e-4).sum()), 'largest m', f'{e.max():.2e}')
sys.exit(1 if bad else 0)
