"""Synthetic only. CL474 test double for known straight-line arrays. No empirical inputs."""
from pathlib import Path
import types,sys,hashlib,numpy as np
D=Path(__file__).resolve().parent
T=D.parents[1]
def need(v):
    if not v:raise AssertionError()
def load(n,b,h):
    need(hashlib.sha256(b).hexdigest()==h)
    m=types.ModuleType(n)
    exec(compile(b,n,'exec'),vars(m))
    return m
code=(T/'wayformer_posttraining_ports/policy31/cl1206_7b/fit241/code/frozen/cl259/cl240_core.py').read_bytes()
C=load('cl240',code.replace(b'K = 31',b'K = 14'),'00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40')
h=load('hook',(D/'same_pass.py').read_bytes(),'15b3be6965d37044cacea57678629b0e29e21780dede164a5c1739034f91261e')
def fields(tr,pr,y,s0):
    need(np.all(y==0) and not tr.flags.writeable)
    f={}
    top=pr.argmax(1); ade=C.ade_mm(tr,y)
    best=ade.argmin(1)
    for m,ix in [('top1',top),('min6',best),('fixed6',np.full(len(tr),best[0]))]:
        v=tr[np.arange(len(tr)),ix]
        e=v[0]-y
        f[m]=(C.ade_mm(v[0],y)-C.ade_mm(v,y),v-v[0],ix!=ix[0],e/np.linalg.norm(e,axis=1)[:,None])
    return np.zeros(len(tr)),f
class Group:
    def __init__(self):self.sign={}
    def add(self,*args):pass
    def finish(self):return {}
sys.modules['cl474_core']=types.SimpleNamespace(np=np,C=C,window_fields=fields,Group=Group,
    best_mode=lambda a,p:a.argmin(1), project=lambda d,e:-1000*(d*e).sum(-1).mean(-1))
core=load('cl485',(T/'cl488_projection_sign_core/cl485_core.py').read_bytes(),'67a947f1ea1b63dbfa9531065381027d3f587f0ff3749eae3334b277743cc685')
S=h.SEEDS
ids=['z','b','a','y']
rows=[dict(key='k'+w,window_id=w,L=0,vehicle_day='d'+w) for w in ids]
led=[dict(window_id=w,candidate_ids=[],actions=[dict(kind=k) for k in ['S0','D','D']]) for w in ids]
nos=dict(zip(S,[17,18,19])) # synthetic sentinels, never a production mapping
calls=[]
stream=C.stream
def spy(seed,k):
    calls.append((seed,k))
    return stream(seed,k)
C.stream=spy
def run(bad=False):
    hook=h.Hook(core,dict.fromkeys(S,rows),dict.fromkeys(S,led),[1.,1.,1.,9.],nos)
    for i,w in enumerate(ids):
        y=np.zeros((30,2))
        tr=np.zeros((3,6,30,2)); tr[:,:,:,0]=2
        tr[0,0,:,0]=1+i*.02
        tr[1,1,:,0]=1.5
        tr[2,0,:,0]=.5
        p=np.zeros((3,6));p[:,0]=1
        hook(key='k'+w,predictions_by_seed={s:(tr,p,np.zeros(3,int)) for s in S},target_xy=y,
             mask30=[1]*30,mask_accepted=True,reason=None,system_reasons={s:None for s in S})
        y[:]=91;tr[:]=99
    need([ids[i] for i in hook.order]==['a','b','y','z'])
    if bad:hook(key='x',predictions_by_seed={},target_xy=None,mask30=[],mask_accepted=False,reason='bad',system_reasons={})
    z=hook.finish()
    need(not hook.data)
    return z
a=run()
need(a['status']=='S3_PRIVATE_ONLY' and a['site']['windows_aligned'])
need(calls==[(s,k) for s in nos.values() for k in [0,1,3]])
for v in a['seeds'].values():
    x=v['point']
    need(x['empty_pool_windows']==1 and x['primary']['losses']==4 and x['variants']['switch']['losses']==4)
    need(sum(x['donor']['own']['gain_sign_counts'])==3 and sum(x['donor']['donor']['gain_sign_counts'])==60)
need(run()==a and run(True)=={'status':'S3_HOLD'})
print('Synthetic PASS; CL488 + pinned CL240, CL474 stub only; no companion validation')
