"""Only 12 artificial S0 triples. No external data or wrapper."""
import sys
from pathlib import Path
import numpy as np
sys.path[:0]=[str(Path(__file__).resolve().parent),str(Path('cl829_mtr_formal_training_entry/exec/mtr_scoring_20261212/bundle_s06_r2/candidate_01').resolve())]
from wfledger import radii
from wfledger.ledger import validate_prediction
from s0_bounds import examine
def check(k,expected,actual):
    print(k,'expected',expected,'observed',actual)
    assert expected==actual
rows=[]
for j in range(12):
    p=np.zeros((3,64),np.float32);p[:,:2]=.5
    t=np.zeros((3,64,30,2),np.float32)
    t[:,8,:,0]=1
    if j<11:t[1:,0 if j==0 else 7,:,0]=.005 if j==0 else .00025
    if j==0:p[1:,8]=2.**-23
    if j==1:
        p[1:,1]-=2.**-23
        p[1:,8]=2.**-23
    kept=np.tile(np.arange(1,7),(3,1))
    if j==1:kept[:,0]=0
    data=dict(traj=t,probs=p,top1=p.argmax(axis=1),kept_ids=kept,kept_traj=t[np.arange(3)[:,None],kept])
    validate_prediction(data,3)
    rows.append(examine(data,radii))
def indices(i,k):return {j for j,x in enumerate(rows) if x['mask'][i][k]}
for k,n in enumerate((11,1)):
    check('same two sets',True,indices(0,k)==indices(1,k))
    check('union',n,len(indices(0,k)|indices(1,k)|indices(2,k)))
    check('rotation',0,len(indices(2,k)))
check('nested',True,indices(0,1)<indices(0,0))
check('winner/kept',(1,0),tuple(sum(q[k] for x in rows for q in x['queries']) for k in ('winner','kept')))
c,d=(r['coefficients'] for r in rows[:2])
check('unequal B',2.**-23,c['B'])
check('equal B',0.,d['B'])
check('equal mass redistribution both mm',(1000.*2.**-23,)*2,(d['A_forward_mm'],d['A_reverse_mm']))
check('outside winner',True,c['top_mm']>1 and c['six_mm']==0 and c['all_mm']==c['top_mm'])
data['traj'][2,7,0,0]=1
try:examine(data,radii)
except ValueError as exc:check('one rotated element','rotation differs',str(exc))
else:raise AssertionError('rotation was not rejected')
