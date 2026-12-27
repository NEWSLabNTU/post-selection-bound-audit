import sys,hashlib
from pathlib import Path
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D))
import numpy as np
import aggregate30 as m
print('source',hashlib.sha256(Path(m.__file__).read_bytes()).hexdigest())
n=32+31*4
def win():
 p=np.zeros((n,64),'<f4');p[:,0]=1;p[1,:2]=0.5
 q=np.zeros((n,64,30,2),'<f4')
 i=np.tile(np.arange(6),(n,1));i[:2]+=1
 return dict(a_type=np.array([0]+[1]*31+[2]*(n-32)),o_slot=np.zeros(n),i_index=np.zeros(n),
  probs=p,traj=q,top1=p.argmax(1).astype('<i2'),kept_ids=i,kept_traj=q[np.arange(n)[:,None],i])
x,y=win(),win()
y['probs'][2,:2]=[0,1];y['top1'][2]=1
y['traj'][2,1,0,0]=.002
y['traj'][4,42,0,0]=.002
y['kept_ids'][2,:2]=[1,0]
y['kept_ids'][3,5]=6
y['kept_traj']=y['traj'][np.arange(n)[:,None],y['kept_ids']]
def send(c):
 c.push(0,dict(meta=dict(cand_ids=list(range(4)))),dict(formal_batches=[128,28],n_actions=n),x,dict(batches=[128,28]),y,dict(batches=[1]*n))
c=m.Census();send(c);d=c.finish(1,n)
print({k:v for k,v in d.items() if k!='counts'},d['counts']['all'])
assert d['counts']['all'][:7]==[156,1,1,2,1,2,1]
assert d['hold_N4'] and d['outside']==2 and d['S0_replaceable_outside']==d['outside_unique_max']==1
assert d['unique_max_actions']==155 and d['replaceable_windows']==1 and d['gap_F_C_maxdiff']==[[1.,1.,1.]]
assert d['counts']['tail'][0]==28 and d['counts']['full'][0]==128
assert d['counts']['segment.unknown']==d['counts']['all']
a=m.Audit();a.push(0,x,y,[128,28],s0=0,rep=2,union=[(2,(2,2,2)),(4,(0,0,2))])
assert a.finish(1,n)==d
for obj,key,change in [(y,'top1',lambda q:q.__setitem__(2,0)),(x,'kept_ids',lambda q:q.__setitem__((0,0),2))]:
 old=obj[key].copy();change(obj[key])
 try:send(m.Census())
 except ValueError:pass
 else:raise AssertionError('corrupt identity accepted')
 obj[key]=old
print('PASS single stream; bad first and duplicate retained mode refused')
