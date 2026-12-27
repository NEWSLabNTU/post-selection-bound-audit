"""Synthetic tie check on the two frozen ranking functions. No input/label/ledger reads."""
from pathlib import Path
import sys,json,hashlib
from types import SimpleNamespace
import numpy as np
t=Path(__file__).resolve().parents[1]
w=t/'wayformer_posttraining_ports/policy31/cl1206_7b'
sys.path[:0]=[str(w/'fit241/code/frozen/cl259'),str(w/'apply'),str(t/'cl471_wayformer_training/cl787_stage_a')]
import actions,cl259_core
from wfledger import storage
def require(test):
    if not test:raise ValueError('alignment or tie check')
keys=[dict(recording_id=f'toy{i}',anchor_us=123,center_id='ego') for i in range(5)]
triples=[json.dumps([k['recording_id'],k['anchor_us'],k['center_id']],separators=(',',':')) for k in keys]
ids=[storage.digest(storage.canonical(k)) for k in keys]
def run(values):
    n=len(values)
    b=SimpleNamespace(keys=tuple(values),recording=[k['recording_id'] for k in keys],
        city=['city']*n,day=[f'day{i}' for i in range(n)],speed=np.full(n,1.0),excess=np.ones(n,int))
    a=[actions.matching(b,np.full(n,.5),np.ones(n,bool),np.arange(n)<q)['system']['selected'].tolist() for q in range(1,n+1)]
    m=actions.donor_map(cl259_core.first_donor,b,np.ones(n,int),np.ones((n,30,2)))[0]
    return a,m.tolist()
result=[run(triples),run(ids)]
print('five windows, equal scores and speeds. Ordered by triples then by ledger IDs, zero-based row numbers')
for order,v in zip(('triples','ids'),result):
    print(order,'picked',v[0],'M2 donors',v[1])
require(result[0][0]!=result[1][0] and result[0][1]!=result[1][1])
for values,(picked,donors) in zip((triples,ids),result):
    seq=sorted(range(len(values)),key=lambda j:values[j].encode('utf-8'))
    require(picked==[seq[:q] for q in range(1,len(seq)+1)] and donors==[seq[seq.index(j)-1] if seq.index(j)>0 else seq[1] for j in range(len(seq))])
print('rank checks passed. Does not estimate tie incidence in real outputs.')
