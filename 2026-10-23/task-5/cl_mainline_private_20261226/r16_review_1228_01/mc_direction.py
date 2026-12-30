"""Separate simulation check of the conditional mean length. Fixed four synthetic worlds only.
Independent from the supplied finite redraws. No model or field data. New simulation only.
Plan: batches 1000:1004, A=128 for direction, B=256 for projection and upper.
Report simultaneous two one-sided 98.75% Cantelli (union >=97.5%) for MC redraw noise only.
Do not change any choice or repeat to obtain separation. No inference about study labels."""
from pathlib import Path
from hashlib import sha256
import sys,numpy as np
here=Path(r'cl_mainline_private_20261226\cl_dg_1227')
for f,h in [('menu_worlds.py','79160a0b0346d3e4376ed6dedcd704b9588fa21dd7cd615c15093601f7a56c46'),('prior_share.py','8aeea4cbc2e547be0352558ef03d806376a212edbcb1ce05a09b130c5cadb866')]:
    got=sha256((here/f).read_bytes()).hexdigest()
    print('observed',got,'expected',h)
    assert h==got
sys.path.insert(0,str(here))
import prior_share as P
import menu_worlds as M
print('Synthetic only',sys.version,np.__version__)
print('frames, candidates, profile mean observed',M.F,M.M,M.ST.mean(),'expected',6,8,7/12)
assert M.F==6 and M.M==8 and abs(M.ST.mean()-7/12)<1e-12
a,b=128,256
allvals=[]
for i in range(4):
    w=P.world(1000+i,own=.3)
    z,u,S,fo,rr=[w[k] for k in ('z','u','s','fold','rr')]
    n=len(fo);assert n==3247
    f=np.empty_like(S);learn=P.learner(z,i)
    for fold in range(5):
        tr,te=np.flatnonzero(fo!=fold),np.flatnonzero(fo==fold)
        f[te]=learn((S/rr[:,None,None]).reshape(n,-1),tr,fo[tr],te)[0].reshape(-1,6,2)*rr[te,None,None]
    p=w['prior']*np.array(M.LAMS)[w['rule'][fo,0].astype(int),None,None]
    cut=w['rule'][fo,1]; initial=M.err(p)
    def meanpath(seed,m):
        g=np.random.default_rng([20261228,361,seed,i])
        v=np.zeros((n,2))
        for rep in range(m):
            xy=g.normal(size=(n,8,2))*.05
            xy[:,:,0]+=.27*g.normal(size=(n,1))
            xy*=rr[:,None,None]
            loss=np.zeros((n,8))
            for t,scale in enumerate(M.ST):
                loss+=np.sqrt((p[:,t,0,None]-scale*xy[:,:,0])**2+(p[:,t,1,None]-scale*xy[:,:,1])**2)
            gain=initial[:,None]-loss/6
            q=np.argmax(gain,axis=1)
            v+=xy[np.arange(n),q]*(gain[np.arange(n),q]>cut)[:,None]
        return M.prof(v/m)-f
    first=meanpath(1,a);test=meanpath(2,b)
    proj=M.dot(M.unit(first),test).mean()
    upper=M.err(test).mean()
    g=(M.err(u-f)-M.err(u-S)).mean()
    print('batch n, observed gain, A length, B projection, B length',i,n,g,M.err(first).mean(),proj,upper,'expected proj<=B length')
    assert proj<=upper
    allvals.append((g,proj,upper,(rr**2).sum()))
g,lo,hi,ss=np.array(allvals).mean(0)
# X selected endpoint length <= rr*(.27 |H| + .05 sqrt(sum_j ||Z_j||^2)).
# Independence of redraws across i and reps. Var(average path projection) bounded by sum of second moments.
# Var(J(mean - f)) bounded by E[J(mean - population mean)^2] using the same sum.
var=(7/12*(.27+.05*4))**2*ss/(4*n*n*b)
m=(79*var)**.5
print('Fixed-design observed gain',g,'expected displayed 3.06')
print('B projection and length',lo,hi,'variance bound each',var,'margin',m)
print('MC only joint nominal .975 interval',lo-m,hi+m,'for ideal mean length. Lower endpoint > realized gap?',lo-m>g)
print('No inference about new samples or models. End.')