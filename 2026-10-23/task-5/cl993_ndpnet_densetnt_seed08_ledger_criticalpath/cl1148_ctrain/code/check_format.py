"""CL1148: the table file as its consumer loads it, CorrectionTable(**numpy.load(file)): exactly cuts (9,) and values (10,30,2), float64, finite, cuts not decreasing. Usage: python -B check_format.py <file>. Prints PASS/FAIL and the reason, no values."""
import sys

import numpy as np


def problems(path):
    z = np.load(path, allow_pickle=False); out = []
    if sorted(z.files) != ['cuts', 'values']: return ['keys are not cuts and values']
    for k, shape in (('cuts', (9,)), ('values', (10, 30, 2))):
        a = z[k]
        if a.shape != shape: out.append(f'{k} has another shape')
        if a.dtype != np.float64: out.append(f'{k} is not float64')
        if not np.isfinite(a).all(): out.append(f'{k} has a non-finite value')
    if not out and (np.diff(z['cuts']) < 0).any(): out.append('cuts decrease')
    return out


if __name__ == '__main__':
    p = problems(sys.argv[1]); print('FORMAT', 'PASS' if not p else 'FAIL ' + '; '.join(p)); sys.exit(1 if p else 0)
