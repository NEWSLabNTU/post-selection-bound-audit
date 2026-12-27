
from pathlib import Path
import sys
import types
import numpy as np
base=Path(__file__).resolve().parent
pkg=types.ModuleType('candidate')
pkg.__path__=[str(base),str(base.parent/'cl1314_wf_first')]
sys.modules[pkg.__name__]=pkg
from candidate.eligibility_and_descriptive import structural, descriptive_s0, descriptive_table
from candidate.native_provider import NativeProvider
from types import SimpleNamespace as NS

SEED=20261006
N=5867
EX={2,29,91,410,939,1123,2381,4107,5008}
ORDER=[f's{x:04}' for x in reversed(range(N))]
rows=[{'scenario_id':v,'sdc_id':'ego','cached':i not in EX,'superset_index':i} for i,v in enumerate(ORDER)]
identity=[dict(sid=x['scenario_id'],source_sdc='ego',sdc_id='ego',anchor=20,
               native_exception='fixture' if i in EX else None) for i,x in enumerate(rows)]
traces={(i,ORDER[i]):'fixture' for i in EX}
cache=tuple(sorted(x['scenario_id'] for x in rows if x['cached']))
matcher=lambda x,i,**k:k['expected_build']=='synthetic' and traces[i,x['sid']]==x['native_exception']
z=structural(identity,cache,traces,'synthetic',matcher)
assert z.eligibility is None and len(z.ids)==5858
assert all(ORDER[p]==cache[k]==s for p,k,s in zip(z.source,z.store,z.ids))
assert all(z.lexical[j]==int(s[1:]) for j,s in enumerate(z.ids))
try:
    bad_identity=[dict(x) for x in identity]; bad_identity[0]['valid']=[True]*51
    structural(bad_identity,cache,traces,'synthetic',matcher)
except ValueError as e:
    assert str(e)=='structural projection'
else:
    raise AssertionError('unlabelled future bits accepted')

class Worker:
    starting_frame=0
    def __init__(self): self.process_count=0
    def preprocess(self,scene):return scene
    def process(self,scene):
        self.process_count+=1
        return ({'scenario_id':scene['id'],'center_objects_id':'ego',
                 'center_gt_trajs':np.zeros((30,2)), 'center_gt_trajs_mask':np.ones(30,dtype=bool)},)

class FakeReserved:
    def __init__(self,bad=None):
        self.bad=bad
        self.calls=0
        self.receipts=[]
        self.ds=Worker()
    def claim_native_truth_once(self,seed,obj,prenative):
        self.calls+=1
        assert self.calls==1 and obj.state=='opening' and seed==SEED and prenative is rows
        def records():
            for i,x in enumerate(rows):
                bit=np.ones(51,dtype=bool)
                if i==self.bad:bit[29]=False
                r=dict(sid=x['scenario_id'],sdc_id=x['sdc_id'],superset_index=i)
                if x['cached']:
                    r['scene']=dict(id=x['scenario_id'],metadata=dict(sdc_id='ego'),tracks={'ego':{'state':{'valid':bit}}})
                else:
                    r['valid']=bit
                yield r
        return self.ds,records()
    def keep_private_eligibility_once(self,seed,obj,rec):
        assert self.calls==1 and not self.receipts and obj.state=='opening'
        self.receipts.append(rec)
        return True

for fault in (None,2,0):
    a=FakeReserved(fault)
    o=NativeProvider(a,SEED,NS(state='opening',seed=SEED))
    try:
        emitted=tuple(o.scan(SEED,rows))
    except ValueError as e:
        assert fault is not None and str(e)=='observed eligibility changes locked roster; hold without scoring'
    else:
        assert fault is None and len(emitted)==N and sum(y is not None for _,_,y in emitted)==5858
    one,=a.receipts
    assert one['passed'] is (fault is None)
    assert one['first_ineligible_index']==fault and one['eligible_before_native_exclusion']==N-int(fault is not None)
    assert one['eligible_native_excluded']==9-int(fault in EX)
    assert one['scoring_support']==5858-int(fault==0)
    assert a.ds.process_count==one['scoring_support']
    try:next(o.scan(SEED,rows))
    except ValueError:pass
    else:raise AssertionError('re-read accepted')

# Three distinct choices: average best mode 0, probability winner mode 1, end best mode 2.
q=np.full((1,6,30,2),0.0)
q[0,:, :,0]=4
q[0,0,:29,0]=0
q[0,0,29,0]=3
q[0,1,:,0]=2
q[0,2,29,0]=0
a=NS(q=q,win=np.array([1]))
out=descriptive_s0(a,np.zeros((30,2)),NS(minimum=np.array([100.]),last=np.array([2000.])),1e-12)
assert out==(100.,2000.,0.)
tab=descriptive_table([out,(300.,4000.,1000.)],1)
assert tab=={'n':2,'annotated_count':1,'unit':'mm','minADE6':200.,'Top-1 FDE':3000.,'minFDE6':500.}
print('PASS: structural mapping; future bits refused before access; authorized synthetic single native scan; cached and excluded validity faults hold; no exception replay; distinct ADE/winner/FDE modes; equal-scene table')
