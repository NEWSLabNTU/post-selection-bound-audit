"""Conflict witness, original PC synthetic ledger schema only. No predictions."""
import sys, json, itertools
from pathlib import Path
from types import SimpleNamespace as Bag
import numpy as np
here=Path(__file__).resolve().parent
q=here.parents[4]/'wayformer_posttraining_ports/policy31/cl1206_7b'
d=q/'cl1330/split/pc22'
sys.path[:0]=[str(here),str(q/'apply'),str(d/'run01/modules'),str(q/'fit241/code/frozen/cl259')]
from wfledger.storage import digest,canonical
from census import key
import actions, cl259_core as core
def triple(k):
    return key(k['recording_id'],k['anchor_us'],k['center_id'])
def identity(k):
    return digest(canonical(k))
def check(keys,rec,local):
    n=len(keys)
    ids=tuple(map(identity,keys))
    triples=tuple(map(triple,keys))
    assert all(len(set(v))==n for v in (ids,triples))
    wins=[]
    for v in (triples,ids):
        b=Bag(keys=v,recording=rec,day=tuple(range(n)),city=('c',)*n,
              speed=np.full(n,.5),excess=np.ones(n,int))
        t=actions.matching(b,np.ones(n),np.ones(n,bool),np.arange(n)==0)
        hit=int(t['system']['selected'][0])
        assert hit==min(range(n),key=lambda i:v[i].encode())
        if local:assert hit==t['recordings'][rec[0]]['selected'][0]
        m,_,_=actions.donor_map(core.first_donor,b,np.ones(n,int),np.ones((n,30,2)))
        order=sorted(range(n),key=lambda i:v[i].encode())
        assert all(m[k]==order[j-1 if j else 1] for j,k in enumerate(order))
        wins.append((hit,m.tolist()))
    assert wins[0][0]!=wins[1][0] and wins[0][1]!=wins[1][1]
    print('index_base=0 same_recording=',local,'JSON winner/donors',wins[0],'ledger winner/donors',wins[1])
    print('window_ids',ids)
pin=json.loads((d/'run01/s20261006.json').read_bytes())
assert pin['remote']['model']['model']=='PC_SYNTHETIC_PROBE'
raw=(d/'check01/home/s20261006/INDEX.json').read_bytes()
assert digest(raw)==pin['pins']['INDEX']
rows=json.loads(raw)['windows']
for i,r in enumerate(rows):assert r['window_id']==identity(r['key'])
for group in itertools.combinations([i for i,r in enumerate(rows) if r['candidate_ids']],3):
    if len({rows[k]['vehicle_day'] for k in group})<3:continue
    keys=[rows[k]['key'] for k in group]
    if sorted(range(3),key=lambda i:triple(keys[i]))==sorted(range(3),key=lambda i:identity(keys[i])):continue
    if min(keys,key=triple)==min(keys,key=identity):continue
    print('PC synthetic ledger subset',group)
    check(keys,[k['recording_id'] for k in keys],False)
    break
else: raise ValueError('no witness')
# Within-recording contrast only. Do not use fictitious different days within a recording.
rows=[dict(recording_id='syn',anchor_us=1000000+i*100000,center_id='ego') for i in range(12)]
a=[]
for f in (triple,identity):
    v=tuple(map(f,rows))
    t=actions.matching(Bag(keys=v,recording=('syn',)*12),np.ones(12),np.ones(12,bool),np.arange(12)==0)
    a.append(int(t['recordings']['syn']['selected'][0]))
assert a[0]!=a[1]
print('within-recording synthetic JSON/ledger winners',a,'PASS')
