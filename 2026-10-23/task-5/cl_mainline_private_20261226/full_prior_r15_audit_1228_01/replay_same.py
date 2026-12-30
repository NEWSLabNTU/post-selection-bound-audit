"""Use the exact previous draw vectors. Positive control has one genuine horizontal opportunity.
Only synthetic arrays enter. python -B replay_same.py"""
import runpy,io,contextlib
from pathlib import Path
from hashlib import sha256
p=Path(r'cl_mainline_private_20261226\neighbour_direction_r15_1228_01\directions.py')
for file,h in [(p,'526908ca83075c82a1e73491b56fc9cde53777527d3cb39b3989a696752ff321'),(Path(__file__).with_name('witness.py'),'1b43956ae975b5f00b61a5035d7bc8546427be445c74b937aa40305330aef27e')]:
    obs=sha256(file.read_bytes()).hexdigest()
    print('script',file,'observed',obs,'expected',h);assert obs==h
from witness import *
out=io.StringIO()
with contextlib.redirect_stdout(out):
    d=runpy.run_path(str(p))
assert out.getvalue().strip().endswith('RESULT: PASS')
print('previous analytic row',next(line for line in out.getvalue().splitlines() if line.startswith('loss gap full')))
idx=d['idx']
A=d['full'].reshape(3,1,2,-1)
Y=d['S'][:,None]
thin=A[...,:3]
full=np.concatenate([thin,np.zeros((3,1,2,5)),A[...,3:]],axis=-1)
F0=[0,1,2,8,9]
J=Proof(thin,Y,[0,1,2],True); P=Proof(full,Y,F0,True)
B=np.zeros_like(Y);B[1,0,0]=1
G=full.copy();G[...,5]=-.25*B
T=Y+.125*B
V=Y+.0625*B
pos=Proof(G,T,F0,True);up=ade_up(T-V)
# If signs were weakened to allow a negative donor, direct prior plus (-0.5)*donor = target.
assert np.array_equal(Y-.5*G[...,5],T)
assert np.array_equal(full[...,8]+full[...,9],Y)
counts=np.stack([(idx==k).sum(1) for k in range(3)],-1).astype(np.int64)
print('draws shape',idx.shape,'expected (2000,300)','counts digest',sha256(counts.tobytes()).hexdigest())
assert idx.shape==(2000,300)
def quant(arr):
    v=sorted(arr);i,j=divmod(len(v)-1,40)
    return (v[i]*(40-j)+v[i+1]*j)/40
res=[];t=time.perf_counter()
for row,c in enumerate([np.array([100,100,100],np.int64),*counts]):
    q=Y*0.; n=int(c.sum());m=int(min(c[1:]))
    if m:q[1,0,1]=m/c[1];q[2,0,1]=-m/c[2]
    l0=J.cert(c,q,audit=row<4)[0]/n
    l1=P.cert(c,q,audit=row<4)[0]/n
    l2=(pos.cert(c,B,audit=row<4)[0]-fixed(c,up))/n
    reduced=F(m,4*n);opt2=F(int(c[1]),16*n)
    assert l0<=reduced and l1==0 and l2==opt2
    res.append([l0,reduced,l1,l2])
print('point exact lower, target analytic, full, positive case',res[0])
for k,label in enumerate(['old reduced lower','old reduced optimum','full lower and optimum','positive L - verified V_upper']):
    vals=[v[k] for v in res[1:]]
    print(label,'q.025',float(quant(vals)),'count strictly positive',sum(x>0 for x in vals),'min',float(min(vals)),'max',float(max(vals)))
print('time prior replay and positive control, seconds',time.perf_counter()-t)
# Exact moment feasibility for repeated positives: equality constraints automatically respected
print('RESULT: PASS')