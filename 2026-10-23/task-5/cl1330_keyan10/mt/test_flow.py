"""PC only: full numerical flow using synthetic frames. No credentials, task or server."""
import sys,os,hashlib,json,time
from pathlib import Path
from types import SimpleNamespace as NS
D=Path(__file__).resolve().parent
T=D.parents[1]
B=T/'cl1329_keyan11/da29/r2'
for v in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):os.environ[v]='1'
sys.path[:0]=[str(B/'collect_01'),str(B)]+[str(T/x) for x in ('cl1321_keyan10/candidate/t1','cl1320_keyan10/supplement','cl1323_keyan10','cl1324_keyan10','cl1324_keyan10/dense')]
import numpy as np
from fit29 import main,three_r3 as three,dual,native,independent
import paper29,mtr_parent29 as parent,mtr_sink29_r2 as sink
H=lambda x:hashlib.sha256(x).hexdigest()
for x in (main,three,dual,native,independent,parent,sink,paper29):
 print(x.__name__,H(Path(x.__file__).read_bytes()))
print(sys.version,np.__version__)
assert Path(three.__file__).read_bytes()==(B/'collect_01/three_r3.py').read_bytes()
assert Path(main.__file__).read_bytes()==(B/'cand/mtr/main.py').read_bytes()
# One physical slot count and one exchangeable outside candidate for every scene.
ids=[]
for fold in range(5):
 ids.extend([k for k in ('s%04d'%i for i in range(150)) if independent.fold(k)==fold][:5])
ids.sort()
N=len(ids)
assert N==25
draws=np.random.Generator(np.random.PCG64(20261115)).integers(0,N,(20000,N))
table=np.arange(1,10)*.5,np.zeros((10,30,2))
slots=['id%02d'%i for i in range(32)]
outs=['x']
ph=native.menu(slots,outs)
n=len(ph)
views={};cert={};count={}
def make(i,s):
 rng=np.random.default_rng([s,i])
 a=np.zeros((32,21,39));a[0,:,35]=1.
 m=NS(sid=ids[i],ego=slots[0],superset_index=i,lexical=i,slots=slots,outs=outs,physical=ph,
   stage=dict(context=[{'current_valid':False}]*31,outside=[{'current_valid':False}]),objects={},selected_ids=set(),
   history=dict(s0_obj_trajs=a,s0_obj_trajs_mask=np.ones((32,21),bool)))
 q=rng.normal(size=(n,64,30,2))
 p=rng.uniform(.001,.1,(n,64));p[:,0]=.2+rng.random(n);p/=p.sum(1)[:,None]
 k=np.broadcast_to(np.arange(6),(n,6)).copy()
 raw=dict(probs=p,traj=q,kept_ids=k,kept_traj=q[:,:6],top1=np.zeros(n,np.int16),
   a_type=[t[0] for t in ph],o_slot=[t[1] for t in ph],i_index=[t[2] for t in ph])
 return m,raw,rng.normal(size=(30,2)),np.full((30,2),20.),q[1:32,0]
class Once:
 def __init__(self,key,src):
    self.key,self.src=key,src
 def __len__(self):return N
 def __iter__(self):
    assert self.key not in count
    count[self.key]=0
    for x in self.src:
        if self.key==('C',20261007) and count[self.key]==3:raise OSError('synthetic certificate fault')
        count[self.key]+=1
        yield x
for s in three.SEEDS:
 entries=[make(i,s) for i in range(N)]
 # Known independent prefix: stationary zero-valued neighbours, all frames valid for 2 seconds.
 side=[(m,a,[0.]*14+[1.,2.,0.,0.],1.,y) for m,a,y,_,_ in entries]
 pre=main.prelabel('MTR',((m,a) for m,a,*_ in entries),ids)
 print('before',s,pre,'expected no missing top',flush=True)
 assert pre['actions']==n*N and not pre['S0_replaceable_outside'] and not pre['outside_unique_max']
 views[s]=NS(seed=s,model='MTR',cuts=None,table=table,stream=Once(('F',s),entries),independent=Once(('check',s),side),tolerance=(1e-8,1e-9))
 cert[s]=NS(seed=s,ordered=ids,stream=Once(('C',s),[(m,a) for m,a,*_ in entries]))
r=three.collect(main,'MTR',ids,range(N),views,draws,certificate=cert)
print('passed',r.internal['passers'],'expected',three.SEEDS, 'certificate',r.certificate_failed,'expected 07 OSError',count,flush=True)
assert r.internal['passers']==three.SEEDS and r.certificate_failed=={20261007:'OSError'}
for name in ('F','check','C'):
 assert [count[name,s] for s in three.SEEDS]==([N,3,N] if name=='C' else [N]*3)
class Receiver:
 def __init__(self,folder):
    self.folder=folder
    folder.mkdir()
    self.journal={}
 def verified_private_aggregate_root(self):return self.folder
 def bind_aggregate_member(self,n,h):
    assert n not in self.journal and H((self.folder/n).read_bytes())==h
    self.journal[n]=h
    return True
 def put(self,p,b):
    with p.open('xb') as f:f.write(b);f.flush();os.fsync(f.fileno())
    return H(b)
 def sync(self,p):
    fd=os.open(p,os.O_DIRECTORY);os.fsync(fd);os.close(fd)
 def checked(self,p,h):assert H(p.read_bytes())==h
o=Receiver(D/'synthetic_F')
st,note,pins=sink.finish(r,dual.COLUMNS,paper29,parent,o,o,time.time_ns,offered=three.SEEDS)
print(st,note,pins,'expected 0, four ordered receipts',list(o.journal),flush=True)
assert st==0 and list(pins)==['primary','supplement','certificate','exit']
assert len(dual.COLUMNS)==8
assert json.loads((o.folder/sink.NAMES['certificate']).read_bytes())['seeds']['20261007']['state']=='failed'
assert json.loads((o.folder/sink.NAMES['exit']).read_bytes())['primary']==pins['primary']
print('PASS real summarize_one / nested fit / independent.review / collect / finish; offline synthetic only')
