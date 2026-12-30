"""Synthetic 3247 local raw diagnostic. Reconstruct second block and inspect originally failing region, without witness or acceptance."""
from bench import *
n=3247;rng=np.random.default_rng(12281802+n)
counts=np.vstack([np.ones(n,dtype=np.int64),rng.multinomial(n,np.ones(n)/n,size=2000)]).astype(np.int64)
start=int(n*.19);nn=int(n*.39)
simulate(start,True,0,rng)
A,y,V,free=simulate(nn,True,1,rng)
M=Proposal(A,y,free)
print('n,block rows,Q,Q^2',n,nn,Q,Q**2)
for idx in [0]+list(range(1001,2001)):
    c=counts[idx,start:start+nn]
    q,p,j,ac,w=M.solve(c,cold=idx==0)
    z=np.trunc(q*Q).astype(np.int64)
    y2=np.sum(z*z,axis=-1)
    bad=np.argwhere(y2>Q**2)
    if len(bad):
        i,t=bad[0];print('idx nbad i t count',idx,len(bad),i,t,c[i])
        print('q',q[i,t].tolist(),'z',z[i,t].tolist(),'Z squares sum',y2[i,t],'diff',y2[i,t]-Q**2)
        print('q binary input ratios',[float(v).as_integer_ratio() for v in q[i,t]])
        break