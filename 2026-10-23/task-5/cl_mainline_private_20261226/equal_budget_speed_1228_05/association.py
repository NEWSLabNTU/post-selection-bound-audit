"""Aggregate-only WOMD. No search over real trajectories. The optional feasible table is synthetic."""
from pathlib import Path
import numpy as np,scipy,sys,hashlib,json,re
from scipy.optimize import milp,LinearConstraint,Bounds
from scipy.stats import chi2 as chi
print('python -B -u',sys.version,'numpy',np.__version__,'scipy',scipy.__version__,'deterministic')
src=json.loads(r'''{"6":["cl1329_keyan11\\b2_1226\\deliv\\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md","c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9"],"7":["cl1329_keyan11\\b2_1226\\deliv3\\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md","bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470"],"16":["cl_mainline_private_20261226\\fixed_search_and_speed_1228_04\\records\\layer_example.txt","f1442ecbb56153483c549015c51c770d8806d484265abf86a54df5e442d549f6"]}''')
def read(i):
    p,h=src[str(i)]
    data=Path(p).read_bytes()
    obs=hashlib.sha256(data).hexdigest()
    print(p,'observed',obs,'expected',h)
    assert obs==h
    return data.decode('utf-8-sig').splitlines()
def row(B,i):
    return [s.strip() for s in B[i-1].strip('|').split('|')]
def number(s):return float(s.split()[0].replace(',',''))
def band(s):return np.array([float(x) for x in re.findall(r'-?\d+\.?\d*',s)[:3]])
a,b,old=read(6),read(7),read(16)
g=np.array([int(number(row(a,i)[2])) for i in range(188,191)])
t=np.array([number(row(a,i)[6]) for i in range(188,191)])
w,e=[np.fromstring(row(b,103)[j],dtype=int,sep=',') for j in (1,2)]
s,u=[np.array([band(row(b,i)[j]) for i in range(125,135)]) for j in (8,6)]
z=(s[:,0]-u[:,0])*w/e
n=e.sum()
print('ten layers with zero extension reversed; counts',e,'sum vs tier total',n,g.sum(),'z',z,'tier sizes',g,'tier means',t)
assert n==g.sum()==3247
def V(T):
    X=np.outer(T.sum(1),T.sum(0))/T.sum()
    stat=np.sum((T-X)**2/X)
    return stat,np.sqrt(stat/T.sum()/2)
def spread(p,val):return np.sqrt(p@((val-(p@val))**2))
p=g/n
q=e/n
Z=z-q@z
sig=spread(q,z)
sig_t=spread(p,t)
X=np.outer(g,e)/n
def check_table(T):
    print('margins obs',T.sum(1),T.sum(0),'expected',g,e,'minimum',T.min(),'chi^2, V',V(T))
    print('predicted tier means',T@z/g,'difference',np.diff((T@z/g)[[0,2]])[0])
    assert np.allclose(T.sum(1),g) and np.allclose(T.sum(0),e)
print('---- A. Composition-only implications conditional on published midpoints ----')
cl=np.repeat([0,1,2],4)
ii=np.array([0,1,2,3,3,4,5,6,6,7,8,9])
st=next(k for k,line in enumerate(old) if line.startswith('Integer counts across'))+1
prev=np.fromstring(' '.join(old[st:st+3]).replace('[',' ').replace(']',' '),sep=' ',dtype=int).reshape(3,12)
def group(C,m):return C@np.eye(m.max()+1,dtype=int)[m]
T0=group(prev,ii)
check_table(T0)
print('previous v1 in smallest v2 in largest',T0[0,1]/e[1],T0[2,2]/e[2])
A=np.array([-1.,0.,1.])/p
k=np.sqrt(2*p@(A*A))*sig
gap=t[2]-t[0]
crit=gap/k
print('mean',q@z,'sd',sig,'sd tier',sig_t,'factor',k,'V end floor',crit)
T=X*(1+np.outer(A,Z)*gap/((p@(A*A))*sig**2))
check_table(T)
print('v6 largest conditional',T[2,6]/e[6],'vs unconditional',p[2])
assert abs(V(T)[1]-crit)<1e-10 and T.min()>=0
V0=sig_t/sig/np.sqrt(2)
R=X*(1+np.outer(t-p@t,Z)/(sig**2))
check_table(R)
print('three-bin necessary V, ignoring nonnegativity',V0,'negative counts are infeasible, not interpreted as windows')
err_z=.001*np.sqrt(q@((w/e)**2))
print('Conservative roundoff: 0.001 in all-window S minus N6 plus 0.0005 in tier means',err_z,'tier V>=',(sig_t-.0005)/(np.sqrt(2)*(sig+err_z)),'gap V>=',(gap-.001)/(np.sqrt(2*p@(A*A))*(sig+err_z)))
# Min V over real-valued nonnegative counts. Keep margins and centre target means by a common offset (rounding).
B=np.eye(X.size).reshape(*X.shape,-1)
tot=t+(q@z-p@t)
Ceq=np.stack([*B.sum(0),*B.sum(1)[:2],*(B[:2].transpose(0,2,1)@z)])
rhs=np.r_[e,g[:2],tot[:2]*g[:2]]
r=X.ravel()
active=[]
for j in range(30):
    E=np.vstack((Ceq,np.eye(len(r))[active]))
    b0=np.r_[rhs,np.zeros(len(active))]
    v=np.linalg.solve((E*r)@E.T,b0-E@r)
    out=r*(1+E.T@v)
    if out.min()<-1.e-8:
        active.append(int(np.argmin(out)))
    elif len(active)>0 and np.min(v[len(rhs):])<-1.e-9:
        active.pop(int(np.argmin(v[len(rhs):])))
    else:break
stationarity=np.max(abs((out-r)/r-E.T@v))
primal=np.sum((out-r)**2/r)
dual=2*v@(b0-E@r)-np.sum(r*(E.T@v)**2)
print('all-tier optimum common shift',tot-t,'active',active,'nonnegative multiplier obs',v[len(rhs):],'expected >=0')
print('primal/dual chi and KKT error',primal,dual,np.max(abs(E@out-b0)),stationarity,'expected match and errors < 1e-7')
assert out.min()>-1e-7 and (v[len(rhs):]>=-1e-7).all() and abs(primal-dual)<1e-7 and np.max(abs(E@out-b0))<1e-7
check_table(out.reshape(3,10))
print('---- B. Less extreme synthetic witness; published means, same coarse counts as previous example ----')
# Keep coarse count margins & columns. Force positive cell counts and positive within coarse high-minus-low;
# minimize a piecewise linear underestimator for chi^2 plus penalty on peak share. Only feasibility claimed.
cn=group(prev,cl)
row=prev.sum(0)
M=np.eye(prev.size).reshape(*prev.shape,-1)
C10=np.stack([M[:,ii==l].sum(1) for l in range(10)],1)
C3=np.stack([M[:,cl==j].sum(1) for j in range(3)],1)
base=[];low=[];high=[]
nx=prev.size+31
def add(x,lo,hi):
    base.append(np.pad(x,(0,nx-len(x))));low.append(lo);high.append(hi)
for x,y in zip(M.sum(0),row):add(x,y,y)
for h in range(3):
    for j in range(3):add(C3[h,j],cn[h,j],cn[h,j])
    add(z@C10[h]/g[h],t[h]-.00048,t[h]+.00048)
for j in range(3):
    a0=cl==j
    add(z[ii[a0]]@(M[2,a0]/cn[2,j]-M[0,a0]/cn[0,j]),.03,np.inf)
for index,(x,ref) in enumerate(zip(C10.reshape(30,-1),X.ravel())):
    cap=np.zeros(nx);cap[:36]=x;cap[-1]=-e[index%10]
    add(cap,-np.inf,0.)
    for q0 in np.linspace(-1.,2.2,49):
        tangent=np.zeros(nx);tangent[:36]=2*q0*x;tangent[36+index]=-1.
        add(tangent,-np.inf,(2*q0+q0**2)*ref)
objective=np.r_[np.zeros(36),np.ones(30),500.]
res=milp(objective,integrality=np.r_[np.ones(36),np.zeros(31)],bounds=Bounds(np.r_[np.ones(36),np.zeros(31)],np.inf),constraints=LinearConstraint(np.stack(base),low,high),options={'time_limit':10.,'mip_rel_gap':.005})
print('optional witness solver status',res.message,'incumbent?',res.x is not None)
if res.x is not None:
    U=np.rint(res.x[:36]).astype(int).reshape(3,12)
    T=group(U,ii)
    print('Integer 12 and 10 column counts, artificial',U,T,sep='\n')
    print('actual synthetic P3',group(U,cl),'target synthetic P3',cn)
    check_table(T)
    R=group(U*z[ii],cl)/cn;delta=R[2]-R[0]; p3=cn.sum(0)/n
    print('P3 means',R,'P3 high-low',delta,'standardized',delta@p3,'P10 standardized by design',np.average(z-z,weights=e))
    print('peak share',np.max(T/e),'v1-small and v2-large shares',T[0,1]/e[1],T[2,2]/e[2],'min T',T.min())
    assert np.array_equal(group(U,cl),cn) and np.array_equal(U.sum(0),row) and U.min()>=1 and np.max(abs(T@z/g-t))<.0005 and np.all(delta>0)
print('---- C. Sensitivity, CI widths on all windows are not fitted on eligible cases ----')
d=s[:,0]-u[:,0]; sd1=(s[:,2]-s[:,1])/3.92;sd2=(u[:,2]-u[:,1])/3.92
def Q(d,se):
    y=np.average(d,weights=1/se**2)
    stat=np.sum(((d-y)/se)**2)
    return stat,chi.sf(stat,9)
for rho in (0.,.5,.8,.9,.95,.99):
    se=np.sqrt(sd1**2+sd2**2-2*rho*sd1*sd2)
    print('correlation',rho,'all-window approximate Q,p',Q(d,se),'eligible rescaled proxy Q,p',Q(z,se*w/e))
print('critical value',chi.ppf(.95,9),'assumes independent layers, normality, fixed counts and selected within-layer S/N6 correlations')
print('RESULT: PASS')