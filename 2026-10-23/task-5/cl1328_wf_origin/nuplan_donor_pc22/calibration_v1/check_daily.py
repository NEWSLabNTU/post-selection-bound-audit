from pathlib import Path
import sys
import numpy as np
here=Path(__file__).resolve().parent
sys.path[:0]=[str(here),str(here.parents[2]/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330')]
from wf_k31_day_mt.cosine22 import bands
from daily3 import prepare
seeds=bands.day.SYSTEMS
meta=[dict(key=str(i),city='boston',day=str(d),recording=str(r),vehicle='v',date=str(d))
      for i,(d,r) in enumerate([(1,1),(1,1),(1,2),(2,3)])]
def make(j):
    r=np.repeat(np.array([0,5,0,0],np.uint8)[:,None],3,1)
    return dict(H_C=np.array([2.,6.,4.,8.])*j,prime=np.repeat(np.array([1.,np.nan,3.,4.])[:,None],3,1),
                valid=r==0,reason=r,empty_menu=0,fault=None)
z={s:make(j+1) for j,s in enumerate(seeds)}
a,b,c=seeds
def call():
    series, finish=prepare(meta,z,bands)
    assert len(series)==12
    return finish(bands.bind({},series))
r=call()
w=r['effects']['shared3']
assert w['ratio']['point']==.25 and w['difference_mm']['point']==9 and w['support_differs']
assert np.isclose(r['mean3_point'],(0.5+0.25+1/6)/3)
z[a]['H_C'][:]=0
r=call()
assert r['mean3_point'] is None and r['effects'][a]['difference_mm']['point']==-3
assert r['effects'][a]['ratio']['reason']=='zero denominator'
z[b]['reason'][3]=4
z[b]['prime'][3]=np.nan
z[b]['valid'][3]=False
r=call()
assert r['effects']['shared3']['ratio']['reason']=='missing required day'
assert r['counts'][b]['nonfinite_v0']==1
z[c]['fault']=('ArithmeticError','_calibrated')
z[c]['reason'][:,2]=6
z[c]['prime'][:,2]=np.nan
z[c]['valid'][:,2]=False
z[c]['H_C'][:]=np.nan
r=call()
assert r['effects']['shared3']['ratio']['reason']=='missing seed'
assert r['effects'][a]['difference_mm']['point']==-3
print('PASS synthetic daily aggregation, support, ratio, difference, zero denominator, missing day, isolation')
