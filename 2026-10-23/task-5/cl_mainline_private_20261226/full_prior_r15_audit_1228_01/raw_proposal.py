"""Local synthetic first batch, only print proposed and quantized components. No scientific decision."""
import numpy as np
from bench import Proposal,simulate,Q
import sys
for n in (4972,3247):
    rng=np.random.default_rng(12281802+n)
    counts=np.vstack([np.ones(n,dtype=np.int64),rng.multinomial(n,np.ones(n)/n,size=2000)]).astype(np.int64)
    nn=int(np.floor(n*.19)); A,y,V,free=simulate(nn,True,0,rng)
    M=Proposal(A,y,free)
    print('n,block rows,Q,Q^2',n,nn,Q,Q*Q)
    for idx,c in enumerate(counts[:,:nn]):
        q,p,j,ac,w=M.solve(c,cold=idx==0)
        if j>=15: print('at iteration budget',idx,j,'max w',w,'primal',p,'active',ac)
        z=np.trunc(q*Q).astype(np.int64)
        y2=np.sum(z*z,axis=-1)
        bad=np.argwhere(y2>Q**2)
        if len(bad):
            i,t=bad[0]
            print('idx nbad i t count',idx,len(bad),i,t,c[i])
            print('q',q[i,t].tolist(),'z',z[i,t].tolist(),'Z squares sum',y2[i,t],'diff',y2[i,t]-Q**2)
            print('q binary input ratios',[float(v).as_integer_ratio() for v in q[i,t]])
            break
        if n==3247 and idx>=360:break
print('example q [1,2^-29] naive norm',np.linalg.norm([1.,2.**-29]),'integer lengths squared',Q**2+4,Q**2)