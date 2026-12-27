"""Stress tests of the interpretation, not estimates for any particular fitted model.
A bounded iid Rademacher scene sign. No evaluation label is used in its own fit.
Common grouping in advance. Three identical seeds. One active speed group in 5 folds.
All 2003 entries in list have the same scene losses under the minimum-norm tie in empty blocks.
Bootstrap refits solve direct columns exactly, including on the original support."""
import numpy as np
from math import sqrt
N=3247;m=325;M=5*m;b=2000
def show(k,v,target):
    print(k,'observed',v,'expected',target);assert v==target
# Direct three independent channels reconstruct orthogonal nuisance frames exactly,
# or zeros with a signed optimum of 0. No support in the 26 affected frames.
# For each active scene u_t=(10Y_i,0) t<=26, elsewhere zero. S_t=(10*sign,0).
# Score improvement for trial s>=0: 10*(1-|Y_i-sign*s|). On [0,1] linear.
# Inner sign for f in the training data excluding a,f is the product of other three fold majorities.
# Hence inner gain at s=1 equals active_gain * prod_{j!=a}T_j * sum_{f!=a}|Z_f|/4m.
# In the score fold the sign is the product excluding only a. Inactive group S is zero.
q=10*26/30
def check_inner():
    g=np.random.default_rng(485)
    Y=2*g.integers(2,size=(5,m))-1
    T=np.sign(Y.sum(axis=1))
    for a in range(5):
        train_value=[]
        for f in range(5):
            if f==a:continue
            sign=np.prod([T[j] for j in range(5) if j not in (a,f)])
            train_value.extend(q*(1.-np.abs(Y[f]-sign)))
        outer=np.prod(np.delete(T,a))
        formula=outer*q*np.sum(abs(np.delete(Y.sum(axis=1),a)))/(4*m)
        print('held-out fold',a,'training mean',np.mean(train_value),'identity target',formula,'fitted weight',int(outer==1))
        assert abs(np.mean(train_value)-formula)<1e-12
    show('min abs nonzero training difference exceeds signed tolerance',q*4/(4*m)>1e-6,True)
check_inner()
def infer(ntrial,seed):
    rg=np.random.default_rng(seed)
    count=np.zeros(3,dtype=int)
    positive=np.zeros(6,dtype=int); total=positive.copy()
    for start in range(0,ntrial,100):
        n=rg.binomial(m,.5,(100,5))
        signs=np.sign(2*n-m)
        active=(np.prod(signs,axis=1,keepdims=True)*signs==1)
        k=active.sum(axis=1)
        plus=(active*n).sum(axis=1)
        # Conditional on the observed out-of-fold vectors the paired resample
        # is exactly a 3-category multinomial. Draw active count, then positives.
        for j,(num,pos) in enumerate([(k*m,plus),(k*m,rg.binomial(k*m,.5)),(np.full(100,M),n.sum(axis=1))]):
            nactive=rg.binomial(N,num[:,None]/N,(100,b))
            nplus=rg.binomial(nactive,pos[:,None]/np.maximum(1,num[:,None]))
            d=q*(2*nplus-nactive)/N
            accepted=np.quantile(d,.025,axis=1,method='linear')>0
            count[j]+=accepted.sum()
            if j==0:
                total+=np.bincount(k,minlength=6);positive+=np.bincount(k[accepted],minlength=6)
    print('seed',seed,'batches',ntrial,'draws',b,'expected true gain=0 for every fit')
    print('positive lower: overlapping-fold, independent validation at same k, frozen sign always +1',count,'rates',count/ntrial)
    print('overlap successes by #active folds',positive,'batch counts',total)
    return count
total=infer(10000,122701)+infer(10000,122702)
print('total positives per 20000',total,'rates',total/20000,'Monte Carlo SE',np.sqrt((total/20000)*(1-total/20000)/20000))
print('Comparator is constant here, so this stresses fixed-output resampling and generalization, not a special penalty for taking the minimum.')
# Additional fixed-list finite-sample check: 14 frames S=+100 with target +100 except rare -100,
# 14 frames S=+99.9 against target -100, 2 frames for direct X only. On all-common training optimum s=1.
# q0=1/2000 makes every s in [0,1] tie in population. On all-common sample every difference > 0.
pos=14*(100-99.9)/30; neg=-14*(100+99.9)/30;p=1/2000
print('fixed list tail example: g0, g1, population, exact probability all ordinary',pos,neg,(1-p)*pos+p*neg,(1-p)**N)
show('population tie in tail example',abs((1-p)*pos+p*neg)<1e-12,True)
print('done synthetic checks')