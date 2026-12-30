from dataclasses import replace
from types import SimpleNamespace
import numpy as np
import sys
from pathlib import Path
root = Path(__file__).resolve().parent
base = root.parents[2] / 'cl1329_keyan11'
sys.path[:0] = [str(root), str(base/'aux_28i'), str(base/'aux_28i_key')]
import aux_i as old
from ratio29 import Column, ratio

checks = 0
def eq(k, got, want):
    global checks
    print(k, 'observed', got, 'expected', want, flush=True)
    if isinstance(want, (float, list)):
        ok = np.allclose(got, want, rtol=0, atol=1e-12)
    else:
        ok = got == want
    if not ok:
        raise AssertionError(k)
    checks += 1


def refuse(k, field, want):
    try:
        ratio(b, s, cg, field, own)
    except ValueError as exc:
        eq(k, str(exc), want)
    else:
        raise AssertionError(k)


K = ('A', 'B', 'C', 'D')
Z = ('20261006', '20261007', '20261008')
P = (True, False, True)
D = np.array([[0,1,2,3], [0,0,1,3], [1,2,2,3], [0,1,1,1], [2,3,3,3]], dtype=np.int64)
for model in ('AutoBot','NDPNet','Wayformer'):
    a = old.Axis(model,K,Z,P,tuple(range(5)),D.copy())
    b = SimpleNamespace(batch='synth', axis=a)
    def col(k,x):
        return Column(b.batch, model, K, Z, P, k, np.array(x))
    s = col('W1_mm', [[2,0,6,0],[40,50,60,0],[4,-2,6,0]])
    cg = col('CG_F0_increment_mm', [[1,1,1,-100]]*3)
    h = col('H_native_mm', [[0,1,2,0],[1,1,1,0],[0,3,6,0]])
    own = col('replaceable', [[True, True, True, False]]*3)
    result = ratio(b,s,cg,h,own)
    eq(model+'.ratio', result['point'], 5./6.)
    eq(model+'.paired', result['A95'], [-0.52,1.225])
    eq(model+'.draws_unchanged', np.array_equal(a.draws,D), True)

# Same fixture, one deliberate change per check.
eq('not_drop_zero_H', result['point'] != 3./6., True)
eq('not_mean_of_ratios', result['point'] != (-2./2.+5./4.)/2., True)
eq('not_ratio_of_separate_endpoints', result['A95'][0] != -3.4/2.2, True)
refuse('misordered_keys', replace(h, keys=K[::-1]), 'key-order')
refuse('misordered_seeds', replace(h, seeds=Z[::-1]), 'seed-order')
refuse('wrong_batch', replace(h, batch='another'), 'source')
refuse('wrong_arm', replace(h, field='H_C_mm'), 'field')
refuse('different_gate', replace(h, passed=(True,True,True)), 'gate')
refuse('truncated_H', replace(h, values=h.values[:,:3]), 'coverage')
v = h.values.copy()
v[0,1] = -1
refuse('negative_H', replace(h, values=v), 'negative-H')
prior = {'A25': 'unchanged25','A26':'unchanged26','A27':'unchanged27'}
appended = dict(prior, native_ratio=ratio(b,s,cg,None,own))
eq('missing_H', appended.pop('native_ratio'), {'missing':'H_native_mm'})
eq('unaffected',appended,prior)
zero = ratio(b,s,cg,replace(h,values=np.zeros_like(v)),own)
eq('all_zero',zero,dict(point=None,A95=None,invalid_draws=5))
a.draws[0,:] = 0
single = ratio(b,s,cg,h,own)
eq('zero_draw_point',single['point'],5./6.)
eq('zero_draw_strict',single['A95'],None)
eq('zero_draw_reason',single['invalid_draws'],1)
print('checks', checks, 'pass', flush=True)
