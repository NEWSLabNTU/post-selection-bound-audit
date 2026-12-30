"""SUPP04 50(ii), 29N section 3. Only constructed one-frame points. No data reader."""
from pathlib import Path
import hashlib,sys,math,time,datetime
import numpy as np
here=Path(__file__).resolve().parent
sys.path[:0]=[str(here),str(here.parent)]
from bound_n import check,sha,rec,work,t5
for line in (rec/'lock.txt').read_text('utf8').splitlines():
    f,h=line.split()
    check('locked '+f,sha(here/f),h)
for k,line in enumerate((rec/'sources.txt').read_text('utf8').splitlines(),1):
    f,h=line.split()
    path=(t5 if k in (1,2,3,4,5,8,9,10) else work)/f
    check('binding '+f,sha(path),h)
check('first launch', (rec/'started.txt').exists(),False)
with (rec/'started.txt').open('x',encoding='utf8') as fp:
    print(datetime.datetime.now().astimezone().isoformat(),sha(Path(__file__)),file=fp)
import paired_b3 as B
import pending04 as P
B.bind(['paired_b3.py','base.py','Kernel.cs','worker.ps1','pending04.py','reference04.py'])
start=time.perf_counter()
# Independent scalar loss for each move from the supplied multiplicities.
own=np.array([[1.,(160*math.hypot(1,.8)+41*.8)/201],
              [(160*math.sqrt(2)+41)/201,(80*(1.8+.2)+41*.8)/201]])
shared_ref=own.mean(axis=0)
base=160/201
reference=base-own
shape_ref=(160*math.hypot(1,.8)+41*.8-201)/402
print('analytic loss XY',own.tolist(),'shared',shared_ref.tolist(),'shape',shape_ref)
def near(item,actual,expected):
    print(item,'observed',np.asarray(actual).tolist(),'expected',np.asarray(expected).tolist())
    P.close(50,item,actual,expected,1e-8/1000)
def display(x,n):return np.round(np.asarray(x),n).tolist()
# These are the only two windows. The kernel stores 30 copies of one frame and averages them.
def repeat(x):return np.repeat(np.asarray(x,dtype=float)[...,None,:],30,axis=-2)
p=repeat([0,0])
menu=repeat([[1.,0.],[0.,.8]])
x=np.asarray([[-1.,0.]]*80+[[1.,0.]]*80+[[0.,0.]]*41)
local=repeat(np.stack([x,x[:,::-1]]))
check('shape',local.shape,(2,201,30,2))
check('one frame replicated',bool(np.all(local==local[:,:,:1,:]) and np.all(menu==menu[:,:1,:])),True)
kappa=1
tau=-math.inf
check('forced gate',tau,-math.inf)
check('kappa',kappa,1)
with B.Engine() as eng:
    centers=eng.median(p+kappa*local)
    near('two local centers',centers[:,0],np.zeros((2,2)))
    check('centers every frame',np.count_nonzero(centers),0)
    mixed=np.concatenate([e-c for e,c in zip(local,centers)])
    pivot=eng.median(mixed[None])[0]
    check('mixed median',np.count_nonzero(pivot),0)
    shared=kappa*(mixed-pivot)
    check('shared size',shared.shape,(402,30,2))
    check('unchanged equal mixture',bool(np.array_equal(shared,np.concatenate(local))),True)
    def rank(origin,cloud):
        result=eng.score(([0,2,2],menu),origin[None,None],cloud[None,None],np.array([0]),False)[0,0]
        return int(result[3]),bool(result[0]>tau),float(result[0])/1000
    # Cost of both actions on the unaltered shared cloud.
    cost=np.array([B.L(shared-d).mean()/1000 for d in menu])
    near('shared loss',cost,shared_ref)
    check('shared six decimals',display(cost,6),[1.164861,1.070895])
    positive=[]
    negative=[]
    for i,(e,m) in enumerate(zip(local,centers)):
        q,A,sq=rank(p,kappa*e)
        s,As,ss=rank(m,shared)
        n=int(np.argmin(P.r.lengths(menu-m)))
        pool,Ap,_=rank(p,shared)
        check('forced flags '+str(i),(A,As,Ap),(True,True,True))
        check('Q shared nearest ordinals '+str(i),(q,s,n),[(0,1,1),(1,1,1)][i])
        print('window',i,'Q shared nearest moves',menu[[q,s,n],0].tolist())
        near('local and shared best scores '+str(i),[sq,ss],[reference[i,q],base-shared_ref[s]])
        check('forced despite negative simulated scores '+str(i),bool(sq<0 and ss<0),True)
        raw=np.stack([B.gain(e,d)/1000 for d in menu])
        near('equal own-sample gain '+str(i),raw.mean(1),reference[i])
        observed=raw[[q,s,n]].mean(1)
        check('realized gains six decimals '+str(i),display(observed,6),
              [[-.203980,-.386567,-.386567],[-.163184]*3][i])
        print('window',i,'own expected gains',observed.tolist())
        def parts(common_ordinal):
            # Feed the same 201 constructed outcomes to the original contrast. Pool is held fixed.
            vals=B.contrast(np.full(201,A),np.full(201,Ap),raw[q],raw[common_ordinal],raw[n],raw[pool],
                  menu[q:q+1],menu[common_ordinal:common_ordinal+1],menu[pool:pool+1])
            return np.array([vals[t].mean() for t in ('scoring','shape')])
        positive.append(parts(s))
        # Single change to the shared argument only. Local rather than the combined cloud.
        wrong,flag,_=rank(m,kappa*e)
        check('wrong common choice and gate '+str(i),(wrong,flag),(i,True))
        negative.append(parts(wrong))
result=np.mean(positive,axis=0)
bad=np.mean(negative,axis=0)
print('positive by receiver',np.asarray(positive).tolist(),'negative by receiver',np.asarray(negative).tolist())
near('analytic scoring and shape',result,[0.,shape_ref])
check('note 10 digits',display(result,10),[0.,.0912934716])
check('quoted 5 digits',display(result,5),[0.,.09129])
P.close(50,'signed display case 2',np.round(result,4),[0.,.0913],0.)
check('signed four digits',display(result,4),[0.,.0913])
check('negative zero shape',float(bad[1]),0.)
P.close(50,'negative local as shared',np.round(bad,4),[0.,.0913],0.,False)
for line in (rec/'lock.txt').read_text('utf8').splitlines():
    f,h=line.split()
    check('post '+f,sha(here/f),h)
print('COMPLETE 50(ii) scoring shape',result.tolist(),'local as shared',bad.tolist(),'elapsed',time.perf_counter()-start)
