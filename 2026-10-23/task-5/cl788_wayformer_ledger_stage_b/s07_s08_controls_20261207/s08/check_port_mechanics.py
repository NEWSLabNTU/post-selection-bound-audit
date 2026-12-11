"""CPU-only adversarial cases for injection scope, ordering, and positive disposition."""
from pathlib import Path
import io,json,sys,tempfile
sys.path.insert(0,str(Path(__file__).parent/'package'))
import numpy as np
import controls_s08 as c

obj=np.arange(32*21*39,dtype=np.float32).reshape(32,21,39)
mask=np.zeros((32,21),bool);mask[:3]=True
before=obj.copy();mask_before=mask.copy();invalid=list(range(3,32))
for kind in c.KINDS:
    out,skip=c.edit_object_values(obj,mask,kind,4)
    assert not skip and out[:3].tobytes()==obj[:3].tobytes()
    assert obj.tobytes()==before.tobytes() and mask.tobytes()==mask_before.tobytes()
    if kind=='P1':assert np.all(out[invalid]==7)
    if kind=='P2':assert all(out[k].tobytes()==obj[1].tobytes() for k in invalid)
    if kind=='P3':
        assert np.all(out[invalid]>=-50) and np.all(out[invalid]<50)
        expected=np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261113,143,4]))).uniform(-50,50,(29,21,39)).astype(np.float32)
        assert out[invalid].tobytes()==expected.tobytes()
print('PASS all39_channels, mask_and_valid_rows_unchanged, registered_P3_stream')
one=mask.copy();one[1:]=False
_,skip=c.edit_object_values(obj,one,'P2',0);assert skip
print('PASS P2_no_nontarget_skip')
def make(i,m,ids):
    return dict(meta=dict(ordinal=i,window_id='window'+str(i),key={},slot_ids=ids,rng_index=i),fields=dict(obj_trajs=obj.copy(),obj_trajs_mask=m.copy(),
        map_polylines=np.zeros((384,30,29),np.float32),map_polylines_mask=np.ones((384,30),bool),track_index_to_predict=np.asarray(0,np.int64)))
ids=['ego']+['object'+str(i) for i in range(1,32)]
A=[make(0,one,ids),make(1,mask,ids)];sel=c.positive_selection(A)
assert (sel['arm_ordinal'],sel['slot'],sel['object_id'])==(1,1,'object1')
try:c.positive_selection([A[0]])
except ValueError:print('PASS no_eligible_case_stops_without_forward')
else:raise AssertionError('no-eligible condition did not fail')
class Fake:
    def __init__(self,unchanged=False):self.unchanged=unchanged;self.calls=0
    def forward(self,f):
        self.calls+=1;n=len(f['obj_trajs']);s=np.zeros(n,np.float32) if self.unchanged else (f['obj_trajs']*f['obj_trajs_mask'][...,None]).sum(axis=(1,2,3))
        t=np.broadcast_to(s[:,None,None,None],(n,6,60,5)).copy();p=np.full((n,6),1/6,np.float32)
        return t,p,np.zeros(n,np.int16)
with tempfile.TemporaryDirectory() as td:
    d=Path(td);ok=d/'ok';ok.mkdir();f=Fake();r=c.positive_control(f,A,[[0,1]],sel,ok,io.StringIO())
    assert r['passed'] and r['original_top1']==r['edited_top1'] and f.calls==2
    no=d/'unchanged';no.mkdir();f=Fake(True)
    try:c.positive_control(f,A,[[0,1]],sel,no,io.StringIO())
    except ValueError:assert f.calls==2 and not json.loads((no/'POSITIVE_CONTROL.json').read_bytes())['passed']
    else:raise AssertionError('unchanged positive did not stop')
print('PASS fixed_positive_changes_without_top1_flip; unchanged_case_stops_without_substitution')
l=c.layouts(list(range(100)));assert len(l)==100
for r in l:
    assert r['first'][0]==r['target'] and r['last'][-1]==r['target'] and len(r['first'])==8
    other=[i for i in range(100) if i!=r['target']][:7]
    assert r['middle_reversed']==other[::-1][:3]+[r['target']]+other[::-1][3:]
print('PASS original_CL131_batch_flip_support_and_layouts')
print('RESULT: PASS')
