"""Aggregate constraints only. See the original TWINS construction for the exact relaxation.
T5: python -IB -X utf8 cl_mainline_common_support_20261222/fixed.py
"""
import numpy as np, scipy, scipy.optimize as opt, scipy.sparse as sp
from pathlib import Path
import hashlib,sys,runpy
prior=Path(__file__).resolve().parent.parent/'cl_mainline_board_20261222'
def pin(name,sha):
    p=prior/name
    assert hashlib.sha256(p.read_bytes()).hexdigest()==sha
    return p
mod=runpy.run_path(str(pin('twins.py','74dc938c8c384f541719c0825859c69a892336e54add9931c40f7459c422a9a5')))
lines=pin('TWINS.txt','96d933f371689e7717b046c1aa1c961da594681c759911d180cef0e375e7541d').read_text('utf8').splitlines()
vals=[tuple(map(float,lines[i-1].split()[8:])) for i in (36,37,39)]
G,M=vals[0][3:5]
assert all(r[3:5]==(G,M) for r in vals)
p,c,da=map(mod.get,('p','cb','DA'))
print('Python NumPy SciPy',sys.version.split()[0],np.__version__,scipy.__version__,'seeds 823 471 131 19301')
print('Old synthetic G_U M_U, amount endpoints B',G,M,max(-G,G-2*c),min(G,2*p-G),flush=True)
t=mod['mixture'](mod['days'](mod['tables']()))
h=mod['design'](t,1)
D=h['D'];w=t['wt'];U=t['U'];o=h['obj']
agg=np.zeros_like(o);agg[D['X']]=w*U*np.where(h['xp'],1.,-1.)
disp=np.zeros_like(o);disp[D['d']]=w*U
bounds=np.stack([h['lo'],h['hi']],axis=1)
def run(lock_m):
    eq=sp.vstack([h['eq'],sp.csr_matrix(agg)]+([sp.csr_matrix(disp)] if lock_m else []),format='csr')
    rhs=np.r_[h['y'],G,M] if lock_m else np.r_[h['y'],G]
    print('G fixed, M fixed?',lock_m,'columns, equalities, inequalities',eq.shape[1],eq.shape[0],h['ub'].shape[0],flush=True)
    worlds=[];goals=[max(-G,G-2*c),min(G,2*p-G)]
    for direction,goal in zip((-1.,1.),goals):
        r=opt.linprog(-direction*o,h['ub'],h['z'],eq,rhs,bounds=bounds,method='highs-ipm',options={'time_limit':120})
        print(r.message,flush=True)
        if not r.success:return False
        a=r.x
        err=max(abs(eq@a-rhs).max(),(h['ub']@a-h['z']).max(),(h['lo']-a).max(),(a-h['hi']).max())
        print('target B, achieved B, DI, max violation',goal,o@a,da-o@a,err,flush=True)
        assert err<3e-7
        if abs(o@a-goal)>3e-7:return False
        worlds.append(a)
    mod['check'](t,h,worlds,goals,False)
    for a in worlds:
        mod['detail'](t,h,a)
        x,y,d,e=(a[D[n]] for n in ('X','Y','d','e'))
        i=w@(t['I']*np.maximum(x-np.maximum(y,0.),0.))
        j=w@(t['I']*np.maximum(np.minimum(y,0.)-x,0.))
        mod['close']([w@(U*abs(x)),i,j],[G,p-(G+o@a)/2,c-(G-o@a)/2])
        if lock_m:mod['close'](w@(U*d),M)
    print('Verified both endpoints; the two solutions share the schedule, not all continuous coordinates.')
    return True
if not run(True):assert run(False)
