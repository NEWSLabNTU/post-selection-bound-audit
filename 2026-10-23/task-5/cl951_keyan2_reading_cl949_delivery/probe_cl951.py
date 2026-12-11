"""CL951 reviewer probe (科研（2）). Synthetic fixture of run_r2_r2.py only; no dev or held-out input.
Usage: python3 -I probe_cl951.py <dir holding the CL949 exec modules>"""
import sys
sys.path.insert(0, sys.argv[1])
import numpy as np
from displacement import _geometry, apply_increments, use_group, group_geometry, Windows
from postlabel import check_closure
from prelabel import check_prelabel, placebo_groups
import run_r2_r2 as r

w, a, xp, x = r.fixture()
m = _geometry(w, **a)
run = apply_increments(w, m, xp, x)
print('A sigma_first=%.12f sigma_second=%.12f' % (m['first']['sigma'], m['second']['sigma']))
print('B correct V_double=%.12f closure_passed=%s' % (run['terms']['V_double']['V'], check_closure(run)['V_double']['passed']))
# The registered fault of check 7, placed inside the pipeline: z'' built with sigma' (members of G'').
mixed = {**m['second'], 'sigma': m['first']['sigma']}
bad = dict(run); bad['terms'] = dict(run['terms'])
bad['terms']['V_double'] = use_group(w, x, m['acted'], mixed)
c = check_closure(bad)['V_double']
print('C fault_in_pipeline V_double=%.12f closure_expected=%.12f closure_passed=%s' % (bad['terms']['V_double']['V'], c['expected'], c['passed']))
# A tie at the cut goes to the lower side.
g = group_geometry(np.ones(6, bool), np.arange(6.), np.full(6, 1 / 6))
print('D tie cut=%.1f members=%s' % (g['cut'], ''.join(str(int(v)) for v in g['members'])))
# Window-equal alpha handed in beside the three-level day series.
w2 = Windows(w.keys, np.full(len(w.keys), 1 / len(w.keys)), w.recording, w.day, w.city, w.vehicle, w.date)
m2 = _geometry(w2, **a)
run2 = apply_increments(w2, m2, xp, x)
s, gps = placebo_groups(w2, m2['acted'], int(m2['first']['members'].sum()), 20261006)
pre = check_prelabel(w2, m2, 20261006, s, gps)
print('E equal_alpha sigma_first=%.12f prelabel_all=%s closure_all=%s' % (m2['first']['sigma'], all(pre.values()), all(v['passed'] for v in check_closure(run2).values())))
