"""student_bar_check.py's worlds with other numbers of random features. 24: cosines alone, penalties .1 and 1, as written in the executor's PLAN_R16.tsv (its inputs there differ); 1200 and 2400: dense, as in student_bar_check.py."""
import student_bar_check as s
from student_bar_check import *
m0,r0,l0=s.maps,s.ridge,s.learn
def maps24(kind,D,z,g):
    P=m0('dense',D,z,g); return [p[:,DIM:] for p in P] if kind=='toy' else P
s.maps=maps24
s.learn=lambda PH,y,tr,fo,te,als=(3.,30.,300.,3000.): l0(PH,y,tr,fo,te,(3.6,36.) if PH[0].shape[1]==24 else als)  # features carry a factor 6 here: .1 and 1 become 3.6 and 36
if __name__=='__main__':
    with Pool(4) as pool:
        for K,N in (([('toy',24)],20),([('dense',1200),('dense',2400)],8)):
            for name in ('step','step x linear','product'):
                o=np.array(pool.map(one,[(name,i,K) for i in range(N)],1),float)
                for k,(kind,D) in enumerate(K):
                    x=o[:,k]; print('%s, %s %d features, %d batches: student recovers %.0f%% of the gain, explains %.0f%% of the movement; swap still better in %d'%(name,kind,D,N,100*x[:,1].sum()/x[:,0].sum(),100*x[:,2].mean(),x[:,4].sum()),flush=True)
    print('done')
