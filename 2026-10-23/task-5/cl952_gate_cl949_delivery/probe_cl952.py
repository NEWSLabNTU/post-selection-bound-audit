"""CL952 gate probe (session 模态翻转做强). Synthetic fixture of run_r2_r2.py only; no dev or held-out input.
Usage: python3 -I probe_cl952.py <dir with CL949 exec modules>"""
import sys
sys.path.insert(0, sys.argv[1])
import numpy as np
from displacement import _geometry, apply_increments, use_group, Windows
from postlabel import check_closure, close
import run_r2_r2 as r

w, a, xp, x = r.fixture()
m = _geometry(w, **a)
run = apply_increments(w, m, xp, x)
s1, s2 = m['first']['sigma'], m['second']['sigma']
print('P0 sigma_first=%.12f sigma_second=%.12f' % (s1, s2))

def faulty(name, xs, geo_key, sigma):
    geo = {**m[geo_key], 'sigma': sigma}
    bad = dict(run); bad['terms'] = dict(run['terms'])
    bad['terms'][name] = use_group(w, xs, m['acted'], geo)
    c = check_closure(bad)[name]
    return bad['terms'][name]['V'], c['expected'], c['passed']

# F1 registered fault of check 7: sigma' on V'' (members G'')
print('F1 V_double sigma_first: V=%.12f expected=%.12f passed=%s' % faulty('V_double', x, 'second', s1))
# F2 arbitrary share on V'': identity for any constant
print('F2 V_double sigma=0.9: V=%.12f expected=%.12f passed=%s' % faulty('V_double', x, 'second', 0.9))
# F3 mirror fault: sigma'' on V'
print('F3 V_prime sigma_second: V=%.12f expected=%.12f passed=%s' % faulty('V_prime', xp, 'first', s2))
# F4 mirror fault: sigma'' on V
print('F4 V sigma_second: V=%.12f expected=%.12f passed=%s' % faulty('V', x, 'first', s2))
# F5 wrong members on V'': G' members with sigma''
bad = dict(run); bad['terms'] = dict(run['terms'])
bad['terms']['V_double'] = use_group(w, x, m['acted'], {**m['first'], 'sigma': s2})
c = check_closure(bad)['V_double']
print('F5 V_double members_first: V=%.12f expected=%.12f passed=%s' % (bad['terms']['V_double']['V'], c['expected'], c['passed']))

# R: the property as the gate states it - reference built from the sealed package, not from the term
def sealed_reference(sealed, result, name):
    geo, xs = {'V_prime': ('first', xp), 'V_double': ('second', x), 'V': ('first', x)}[name]
    g = np.where(sealed[geo]['members'], xs, 0.0)
    group = sum(v[0] for v in w.series(g).values()) / len(w.series(g))
    acted = (sum(v[0] for v in result['anchors']['x_prime'].values()) / len(result['anchors']['x_prime'])
             if name == 'V_prime' else result['C_x'])
    return group - sealed[geo]['sigma'] * acted
for label, res in (('correct', run), ('F1', None)):
    if res is None:
        res = dict(run); res['terms'] = dict(run['terms'])
        res['terms']['V_double'] = use_group(w, x, m['acted'], {**m['second'], 'sigma': s1})
    ref = sealed_reference(m, res, 'V_double')
    print('R %s V_double=%.12f sealed_reference=%.12f passed=%s' % (label, res['terms']['V_double']['V'], ref, close(res['terms']['V_double']['V'], ref)))

# W: alpha handed in vs alpha implied by the recording/day mapping
def implied_alpha(win):
    from collections import Counter
    per_rec = Counter(zip(win.city, win.day, win.recording))
    rec_per_day = Counter((c, d) for c, d, _ in per_rec)
    n_days = len(rec_per_day)
    return np.array([1.0 / (n_days * rec_per_day[c, d] * per_rec[c, d, rr]) for c, d, rr in zip(win.city, win.day, win.recording)])
print('W fixture alpha equals implied three-level: max_abs_diff=%.3e' % np.abs(implied_alpha(w) - w.alpha).max())
w2 = Windows(w.keys, np.full(len(w.keys), 1 / len(w.keys)), w.recording, w.day, w.city, w.vehicle, w.date)
m2 = _geometry(w2, **a); run2 = apply_increments(w2, m2, xp, x)
t, t2 = run['terms']['V_prime'], run2['terms']['V_prime']
print('W equal alpha: sigma_first %.12f -> %.12f ; V_prime %.12f -> %.12f ; closure_all=%s ; implied_vs_given max_abs_diff=%.3e' % (
    t['sigma'], t2['sigma'], t['V'], t2['V'], all(v['passed'] for v in check_closure(run2).values()), np.abs(implied_alpha(w2) - w2.alpha).max()))
# per-mm identity under the wrong alpha: V'>0 iff group_per_mm > acted_per_mm
for lab, tt in (('three-level', t), ('equal', t2)):
    print('W %s: V_prime sign=%+d ; group_per_mm-acted_per_mm sign=%+d' % (lab, np.sign(tt['V']), np.sign(tt['group_per_mm'] - tt['acted_per_mm'])))
