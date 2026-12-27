"""PC synthetic input exclusively. No held-out files."""
import sys, pathlib
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
from fixture import x, packages, pin, blob, fps, vel, np, sha
from collections import Counter
assert len(vel)==3 and all(np.array_equal(v,vel[0]) for v in vel)
seen=Counter()
def keep(s,i,k,m,why):
    w=packages[s]['windows'][i]
    assert m.shape==(len(w['actions']),3) and not m.flags.writeable and why is None
    seen[s]+=len(m)
sink=fps.FullSink(blob,pin,packages,vel[0],keep)
bad=fps.FullSink(blob,pin,packages,vel[0])
s0,s1,s2=x.SEEDS
for i,r in enumerate(x.rows):
    pred={s:y.read_predictions(y.windows[i]) for s,y in x.ls.items()}
    y=np.full((30,2),i/1000.)
    sink.push(r['key'],pred,y,True)
    if i==0:pred[s0]=None
    bad.push(r['key'],pred,y,True)
normal=sink.finish()
assert sha(x.encode(normal))=='8b9ccd922891703c37816ca594ad265248e57ad123a0bd6ca6f1b4afb8b64728'
damaged=bad.finish()
view=sink.projection()
err=bad.projection()
for s in x.SEEDS:
    assert seen[s]==10952 and view[s]['n']==101
    assert view[s]['keys']==view[s0]['keys']
    assert all(v['finite']==101 for v in view[s]['counts'].values())
    assert err[s]['counts']['J']['missing']==int(s==s0)
    assert err[s]['n']==101
    assert damaged['tables']['N6-C-med'][str(s)]['point'] is None if s==s0 else damaged['tables']['N6-C-med'][str(s)]['point'] is not None
assert damaged['tables']['N6-C-med']['average']['point'] is None
assert err[s0]['reasons']['J'][0]=='missing'
x.reject(sink.finish)
print('synthetic_only systems=3 windows=101 actions=10952x3 metrics=3 cells=64 original_table_sha='+sha(x.encode(normal))+' one_missing=101/101_kept independent_seeds=2 dependent_mean=NA')
