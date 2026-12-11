"""Complete the declared pseudo-native, zero-S and tied-Top1 rejection witnesses."""
from dataclasses import replace
from hashlib import sha256
from pathlib import Path
import sys,tempfile
from unittest.mock import patch
import numpy as np

TASK=Path(__file__).resolve().parents[1]
T5=TASK.parent
sys.path[:0]=[str(TASK/'code'),str(T5/'cl471_wayformer_training/cl787_stage_a'),str(T5/'cl788_wayformer_ledger_stage_b/code')]
import cl807_gates as G
import cl807_forward as F
from cl807_fixtures import fixture_window,reject
from wfledger.adapter import WayformerAdapter

w=fixture_window()
class Ledger:
    def read_predictions(self,_):
        return np.zeros((1,6,60,5),np.float32),np.array([[1,0,0,0,0,0]],np.float32),np.zeros(1,np.int16)
meta=dict(window_id=w.identity,actions=[{}])
valid=lambda *_:([dict(losses=dict(top1_ade_mm=0.),gains=dict(top1_ade_mm=0.))],{})
with patch.object(G,'score_window',valid):G.pseudo_reference(Ledger(),meta)
bad=lambda *_:([dict(losses=dict(top1_ade_mm=1.),gains=dict(top1_ade_mm=0.))],{})
with patch.object(G,'score_window',bad):
    reject('PSEUDO native error positive',lambda:G.pseudo_reference(Ledger(),meta),'zero pseudo-native')
bad=lambda *_:([dict(losses=dict(top1_ade_mm=0.),gains=dict(top1_ade_mm=1.))],{})
with patch.object(G,'score_window',bad):
    reject('PSEUDO positive gain',lambda:G.pseudo_reference(Ledger(),meta),'nonpositive gains')
native=F.Prepared.batches
def spoiled(self,packing,version,mark=None):
    for batch in native(self,packing,version,mark):
        if version=='S':
            group=dict(batch.group)
            group['obj_trajs_last_pos']=group['obj_trajs_last_pos'].copy()
            group['obj_trajs_last_pos'].flat[0]=np.nextafter(group['obj_trajs_last_pos'].flat[0],np.float32(1))
            batch=replace(batch,group=group)
        yield batch
with patch.object(F.Prepared,'batches',spoiled):
    reject('ZERO_RS one S field bit',lambda:G.zero_input(w,'N2',0),'bytes differ')
forward=WayformerAdapter.forward
def wrong_top1(self,fields):
    t,p,m=forward(self,fields)
    return t,p,np.full_like(m,2)
with tempfile.TemporaryDirectory(dir=TASK/'records') as folder:
    with patch.object(WayformerAdapter,'forward',wrong_top1):
        reject('CONSTRUCTED tied maximum wrong index',lambda:G.constructed_score(w,Path(folder)/'scorer'),'lowest mode')
print('CL807_FINAL_NEGATIVE_CASES_PASS cases=4 actual_GPU_calls=0 source_gates_sha256='+sha256((TASK/'code/cl807_gates.py').read_bytes()).hexdigest())
