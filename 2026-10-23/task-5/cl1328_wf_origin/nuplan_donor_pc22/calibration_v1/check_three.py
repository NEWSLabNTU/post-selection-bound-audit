"""Only synthetic values; no endpoints, site assets, real ledger or persistence."""
import sys,hashlib,types,math
import numpy as np
from pathlib import Path
assert sys.flags.optimize==0
D=Path(__file__).resolve().parent
def load(p,h):
    b=p.read_bytes()
    assert hashlib.sha256(b).hexdigest()==h
    m=types.ModuleType(p.stem)
    exec(compile(b,str(p),'exec'),vars(m))
    return m
A=load(D/'three.py','5ad9d9af9ff384f097a257e21afab06aa9a6d317e5a19a1aef0fa5d749316dc2')
R=load(D.parent/'donor_r5.py','31a20b6e6a163dcf1c5503614033391cb6d94d9b152ec1c8a9d5699b86bc98bf')
C=load(D.parents[2]/'wayformer_posttraining_ports/policy31/cl1206_7b/fit241/code/frozen/cl259/cl240_core.py',
       'bcc8709adcda5cc2c3fe98326764340e065ba5968338b49ff849cf50bf54eb0e')
N=types.SimpleNamespace
n=10; idx=np.arange(n);ids=tuple(x*64 for x in '9faebcd012')
days=tuple('AABCDDEFGH')
speed=np.array([1,1,1,1,2,2,5,.3,np.nan,1])
M=N(n=n,complete=True,next=n,keys=tuple(map(str,idx)),packages={},data={},rows={},issues={},v0=speed)
keep=[(np.zeros((30,2)),{}) for _ in idx]
for j,s in enumerate(A.SEEDS):
    P=np.zeros((n,30,2))
    P[:,:,0]=np.array([1,-2,1,-1,0,2,1,1,1,1])[:,None]
    P[3,:,1]=np.linspace(-1,1,30,dtype=np.float32)
    cm=P*(0.25+j*.125)
    cm[2]=0
    cm[4,:,0]=1
    cm[0,:,1]=.375
    H=np.zeros(n)
    M.data[s]={'H':H,'C-med':C.ade_mm(cm,np.zeros_like(cm))}
    M.packages[s]=dict(system=s,windows=[],private=dict(S0=P,C_med=cm,window_id=ids))
    M.rows[s]=[];M.issues[s]=[None]*n
    M.issues[s][9]='mask'
    for i in idx:
        L=(5 if i==0 else 0 if i==1 else 1)
        kinds=['S0']+['D']*(31 if L else 3)+['R']*(31*L)
        M.rows[s].append(dict(key=str(i),window_id=ids[i],vehicle_day=days[i],L=L))
        M.packages[s]['windows'].append(dict(window_id=ids[i],vehicle_day=days[i],
            actions=[dict(kind=k) for k in kinds],candidate_ids=list(range(L))))
        if i==9:continue
        a=len(kinds)
        t=np.zeros((a,6,30,2),np.float32)
        top=np.full(a,3,np.int16);top[0]=2
        p=np.eye(6,dtype=np.float32)[top]
        t[0,2]=P[i]
        if L:
            t[32:,3]=P[i]
            t[32,3,:,0]-=.25
            t[-1,3,:,0]+=.25
            t[33,3,:,1]-=.25
            H[i]=max(0.,C.ade_mm(P[i],keep[i][0])-C.ade_mm(t[32:,3].astype(float),keep[i][0]).min())
        for a0 in (p,t,top):a0.flags.writeable=False
        keep[i][1][s]=(t,p,top)

def run_trace(mod,fn):
    calls=[];old=mod._draw
    def traced(j,k,pool):
        r=old(j,k,pool)
        calls.append((j,k,tuple(r)))
        return r
    mod._draw=traced
    try:return fn(M,keep,C),calls
    finally:mod._draw=old
ref,calls=run_trace(R,R.from_buffers)
(a,x),calls2=run_trace(A,A.run)
assert calls2==calls and len(calls)==18
def check_base(result):
    for s in A.SEEDS:
        assert set(result[s])==set(ref[s])
        for k in ref[s]:assert np.array_equal(result[s][k],ref[s][k],equal_nan=True)
check_base(a)
def ade(z):return 1000*math.fsum(math.hypot(*r) for r in z)/30
for j,s in enumerate(A.SEEDS):
    z=x[s];private=M.packages[s]['private']
    assert z['fault'] is None and z['empty_menu']==1
    assert z['prime'].dtype==np.float64 and z['prime'].shape==(n,3)
    assert z['reason'].dtype==np.uint8 and np.array_equal(z['valid'],z['reason']==0)
    assert np.isnan(z['prime'][~z['valid']]).all()
    assert np.all(z['reason'][6:8]==5) and np.all(z['reason'][8]==4) and np.all(z['reason'][9]==1)
    assert z['prime'][1,2]==z['prime'][2,2]==0 and z['prime'][4,2]>0
    for col,arm in enumerate(('H','H_nat')):
        assert np.array_equal(z['prime'][:,col],ref[s][arm][1],equal_nan=True)
    for i in range(6):
        pos=sorted(ids).index(ids[i])
        draw,=[v for seed,k,v in calls if seed==j and k==pos]
        P=private['S0'];c=private['C_med'][i]
        v=keep[i][1][s][0][32:,3].astype(float)
        options=[c]+[c+(u-P[i]) for u in v]
        def oracle(y):return ade(c-y)-min(ade(u-y) for u in options)
        assert abs(oracle(keep[i][0])-z['H_C'][i])<1e-9
        scores=[]
        for d in draw:
            assert days[d]!=days[i] and ade(P[d])>0
            target=c-ade(c)/ade(P[d])*P[d]
            assert abs(ade(c-target)-ade(c))<1e-9
            scores.append(oracle(target))
        assert abs(math.fsum(scores)/20-z['prime'][i,2])<1e-9
old=A._calibrated
def fail_once(*args):
    A._calibrated=old
    raise ArithmeticError('synthetic')
A._calibrated=fail_once
(b,f),trace=run_trace(A,A.run)
check_base(b)
assert calls==trace and f[A.SEEDS[0]]['fault']==('ArithmeticError','_calibrated')
assert np.isnan(f[A.SEEDS[0]]['prime'][:,2]).all()
for s in A.SEEDS[1:]:assert np.array_equal(x[s]['prime'],f[s]['prime'],equal_nan=True)
M.packages[A.SEEDS[-1]]['system']=A.SEEDS[0]
try:A.run(M,keep,C)
except ValueError:pass
else:raise AssertionError('seed identity')
print('PASS synthetic: 3 seeds x 10; 18 shared draws x20 match r5 in order; native outputs unchanged; scalar mm oracle, zero scale, zero native error, empty menu/pool, speed, mask, seed mismatch, fault isolation.')
