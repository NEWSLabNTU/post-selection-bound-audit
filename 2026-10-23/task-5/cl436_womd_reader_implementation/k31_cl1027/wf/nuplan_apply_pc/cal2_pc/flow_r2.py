"""Synthetic data only. Reuse the original r2 fixture up to Registered.finish()."""
import sys, hashlib
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
from cal2 import Cal2,SEEDS,BANDS
from importlib import import_module
def assert_cal2_hash(p,h):
    b=p.read_bytes()
    assert hashlib.sha256(b).hexdigest()==h
    return b
src=root.parent/'six_pc'
assert_cal2_hash(src/'six_r2.py','2d3380bbf43d14123f3fa9f80ad4aa18c61e85829c8c829f0bbea8605a63e52c')
__file__=str(src/'check_r2.py')
code=assert_cal2_hash(Path(__file__),'3116f49ce02abd560e066e123ef5624ad45875de6043f8f41d8d089fd5d75753')
exec(compile(code.split(b'six=Six(packages,check,bound)')[0],__file__,'exec'))
top=audit.parent
assert_cal2_hash(top/'secondary22/secondary_r2.py','674851b4ae8682205210cdbd7fb201e494c5f8b2be7a6815d8ef54322c656871')
assert_cal2_hash(top/'cosine22/bands.py','8c87627fe90f8eea1f263895095d5db071ededd6f4b44f603e64840f280a086b')
sys.path.insert(0,str(top.parent))
bands=import_module('wf_k31_day_mt.cosine22.bands')
obj=Cal2(packages,seal['blob'],seal['pin'])
expect={s:[] for s in SEEDS}
def take(s,i,key,m,rc,sse,arms,why):
    obj.take(s,i,key,m,rc,sse,arms,why)
    expect[s].append(max(0.,arms[0,0]-min(rc)) if len(rc) else 0.)
def ignore(*args): pass
six=Six(packages,take,ignore)
for inputs,kw in cached:
    for args in inputs:six.actions(*args)
    six.window(**kw)
assert all(t['windows']==101 for t in six.finish().values())
q=obj.stage(z,bands)
for s in SEEDS:
    assert np.array_equal(q.H_C[s],expect[s]) and not q.H_C[s].flags.writeable
result=q.finish(bands.bind({},q.series))
for s in (*SEEDS,'average'):
    assert result['decomposition'][s] is not None
    assert result['support'][s]['AM']['windows']==101
    assert abs(result['points'][s]['W1']-z['bands']['tables']['S-C-med'][str(s)]['point'])<=1e-9
    assert set(result['effects'][s])==set(BANDS)|{'AM'}
    assert set(result['issues'][s])<= {'W1_over_H_C'}
    assert not result['effects'][s]['AM']['day']['usable']
x.reject(lambda:q.finish({}))
print('PASS synthetic only: REF22 -> Registered -> six_r2 -> Cal2 -> cosine22.bands, 3 x 101 windows, 3 x 10952 physical rows, all H_C, S-C-med seeds+average, decomposition, four effects, AM point only, spent')
