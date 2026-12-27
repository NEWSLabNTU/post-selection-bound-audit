"""Vary X inside the one previously constructed synthetic pair only, leaving its cones fixed.
From T5: python -IB -X utf8 cl_mainline_common_support_20261222/slice.py
"""
import numpy as np, scipy, scipy.optimize as opt, scipy.sparse as sp
from pathlib import Path
import hashlib,sys,runpy
prior=Path(__file__).resolve().parent.parent/'cl_mainline_board_20261222'
def pin(name,sha):
    p=prior/name
    assert hashlib.sha256(p.read_bytes()).hexdigest()==sha
    return p
m=runpy.run_path(str(pin('twins.py','74dc938c8c384f541719c0825859c69a892336e54add9931c40f7459c422a9a5')))
lines=pin('TWINS.txt','96d933f371689e7717b046c1aa1c961da594681c759911d180cef0e375e7541d').read_text('utf8').splitlines()
G,M=map(float,lines[35].split()[11:13])
p,c,da,N=map(m.get,('p','cb','DA','N'))
print('Purely synthetic pair. Python NumPy SciPy',sys.version.split()[0],np.__version__,scipy.__version__,'seeds 823 471 131 19301')
delta=2*(M-G)
print('G M, width cap when signs and per-slot displacement fixed',G,M,delta)
print('If 0 and 4.5 in one family, all B at least, all j at least',4.5-delta,c-(G-(4.5-delta))/2)
print('M necessary for full amount endpoints together',G+c)
t=m['mixture'](m['days'](m['tables']()))
h=m['design'](t,1)
D=h['D'];w=t['wt'];U=t['U'];o=h['obj'];xp=h['xp'];day=t['day']
pair=list(m['double'](t,h))
assert len(pair)==2
a=pair[0];X=a[:N];ds=a[D['d']]
assert np.array_equal(D['X'],np.arange(N))
for r in pair:
    m['close']([w@(U*abs(r[:N])),w@(U*r[D['d']])],[G,M])
    m['detail'](t,h,r)
m['close'](pair[0][N:],pair[1][N:])
mplus=w@(ds*U*xp);mminus=w@(ds*U*~xp)
print('Positive, negative displacement budgets, B_lo, B_hi',mplus,mminus,G-2*mminus,2*mplus-G)
assert abs(mplus+mminus-M)<1e-7
mat=sp.csr_matrix((np.ones(N),(day,np.arange(N))),shape=(243,N))
sg=np.where(xp,1.,-1.)
fix=sp.vstack([mat.multiply(z[None,:]) for z in (t['A'],t['H'],t['K'],sg)]+[sp.csr_matrix(w*U*sg)],format='csr')
m['close'](fix@X,fix@pair[1][:N])
eq=sp.vstack([h['eq'][:,:N],fix],format='csr')
rhs=np.r_[h['y']-h['eq'][:,N:]@a[N:],fix@X]
ineq=h['ub'][:,:N]
ub=h['z']-h['ub'][:,N:]@a[N:]
bounds=np.stack([h['lo'][:N],h['hi'][:N]],axis=1)
worlds=[];goals=[]
for sign in (-1.,1.):
    r=opt.linprog(-sign*o[:N],ineq,ub,eq,rhs,bounds=bounds,method='highs-ipm')
    assert r.success,r.message
    B=o[:N]@r.x
    y=np.r_[r.x,a[N:]]
    residual=max(abs(h['eq']@y-h['y']).max(),(h['ub']@y-h['z']).max(),(h['lo']-y).max(),(y-h['hi']).max(),abs(fix@(r.x-X)).max())
    print('Fixed-pair X-only optimization, B, DI, j, max residual',B,da-B,c-(G-B)/2,residual)
    assert residual<3e-7 and G-2*mminus-1e-7<=B<=2*mplus-G+1e-7
    goals.append(B);worlds.append(y)
assert goals[0]<1e-7 and goals[1]>4.5-1e-7
m['check'](t,h,worlds,goals,True)
for r in worlds:m['detail'](t,h,r)
print('A slice of a synthetic relaxation, not a restriction on measured B or j.')
