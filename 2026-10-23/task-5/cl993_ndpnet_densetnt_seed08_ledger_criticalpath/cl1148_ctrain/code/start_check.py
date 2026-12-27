"""CL1148: the trial's 66 records on the card against the trial's CPU predictions, before the full run of a lane. Usage: CL1148_SET=start_NN python -B start_check.py <model> <trial set> [--other-seed]
Passes when, for every seed, the records are the same, the first choice agrees in at least 64 of 66 and the Top-1 points agree within 1 cm in at least 63 of 66. Prints counts only."""
import sys

import numpy as np

import ctrain_lib as L

model, trial, bad = sys.argv[1], L.BASE / sys.argv[2], 0
for i, seed in enumerate(L.SEEDS):
    other = L.SEEDS[(i + 1) % 3] if '--other-seed' in sys.argv else seed                     # the failure case: another seed's predictions
    a, b = np.load(L.OUT / f'pred/{model}/{seed}/training-00008.npz'), np.load(trial / f'pred/{model}/{other}/training-00008.npz')
    if not (np.array_equal(a['scene'], b['scene']) and np.array_equal(a['sdc'], b['sdc'])): L.stop(8, 'other records')
    n = len(a['top']); k = np.arange(n); same = int((a['top'] == b['top']).sum()); near = int((np.abs(a['xy60'][k, a['top'], :30] - b['xy60'][k, b['top'], :30]).max((1, 2)) < 0.01).sum())
    ok = n == 66 and same >= 64 and near >= 63; bad += not ok; print('START_CHECK', model, seed, 'PASS' if ok else 'FAIL', 'records', n, 'same_choice', same, 'within_1cm', near)
sys.exit(1 if bad else 0)
