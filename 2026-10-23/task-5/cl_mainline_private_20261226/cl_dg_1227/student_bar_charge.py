"""Reads student_bar_check.py's worlds once more with 1,200 dense features, keeping each window's errors, and charges the student's own miss, measured in the other batches, before asking whether the swap still wins."""
from bar2 import *
if __name__=='__main__':
    N=20
    with Pool(4) as pool:
        for name in ('step','step x linear','product'):
            o=np.array(pool.map(one,[(name,i,[('dense',1200)]) for i in range(N)],1),float)[:,0]; g,rec=o[:,0],o[:,1]; R=rec.sum()/g.sum(); r=np.random.default_rng(1); b=r.integers(0,N,(4000,N)); lo=np.quantile(rec[b].sum(1)/g[b].sum(1),.025); fire=[0,0,0]
            for i in range(N):
                q=np.load('.w_%s_%d.npz'%(name.replace(' ','_'),i)); k=np.arange(N)!=i; miss=1-rec[k].sum()/g[k].sum(); dr=np.random.default_rng([i,6]).multinomial(n,np.full(n,1/n),size=2000)/n
                for j,c in enumerate((0,miss,.5)): fire[j]+=np.quantile(dr@(q['d']-c*q['g']),.025)>0
            print('%s, 1200 dense features, %d batches: pooled recovery %.0f%%, lower end over batches %.0f%%; swap still wins in %d; after charging the miss measured in the other batches, in %d; after charging half the gain, in %d'%(name,N,100*R,100*lo,*fire),flush=True)
    print('done')
