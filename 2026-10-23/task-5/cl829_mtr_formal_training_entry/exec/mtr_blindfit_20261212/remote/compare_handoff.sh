nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
cat > /home/thsxw/cl829_mtr_policy/blindfit_r3/compare_handoff.py <<'PYEND'
"""Two stand-in runs with the same synthetic inputs in two folders (obs/a, obs/b): every sealed array equal?  Which identity fields differ?
Stand-in labels only; permissions are put back."""
import json
import os
import sys
R = '/home/thsxw/cl829_mtr_policy/blindfit_r3'
sys.path[:0] = [R + '/code', R + '/code/tests']
import numpy as np
import obs_driver as D
from cl449 import seal
o = [seal.parse(D.open_seal('%s/obs/%s/runs/F01_finite' % (R, x))['data']) for x in 'ab']
(ha, aa), (hb, ab) = o
print('ARRAYS', len(aa), 'same_names', sorted(aa) == sorted(ab))
bad = [k for k in aa if np.asarray(aa[k]).dtype != np.asarray(ab[k]).dtype or np.asarray(aa[k]).tobytes() != np.asarray(ab[k]).tobytes()]
print('ARRAYS_DIFFERENT', bad)
def walk(a, b, p=''):
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            yield from walk(a.get(k), b.get(k), p + '/' + str(k))
    elif a != b:
        yield p, a, b
print('HEADER_DIFFERENT')
for p, x, y in walk(ha, hb):
    print('  ', p, str(x)[:70], '|', str(y)[:70])
print('COMPARE_HANDOFF', 'PASS' if not bad and sorted(aa) == sorted(ab) else 'FAIL')
PYEND
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B /home/thsxw/cl829_mtr_policy/blindfit_r3/compare_handoff.py
