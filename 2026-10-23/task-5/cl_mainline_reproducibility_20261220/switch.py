"""Construct two finite synthetic populations with identical gain marginals, column covariances and identical per-row mean.
The matching targets are published marginal summaries and normal-equivalent widths, not observed per-example data.
No generation of candidate actual rows. Strictly a nonidentification proof, not a statistical model."""
import itertools,sys,math
from pathlib import Path
import os
for k in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS'):os.environ[k]='1'
import numpy as np
from scipy.optimize import least_squares
sys.path.insert(0,str(Path(__file__).resolve().parent))
from analysis import old,rd,json,eq, n,sid,out
def inputs():
    a=old.read()[0][2]
    x,y,hs,hn,pp,q,ci,ca,act,top,xg,dg,da,toff,cut,M,Mg=a.T
    d=x-y
    L=pp+q+ci+ca
    A=rd('cl989_keyan3_dispatch_womd_open_readings/exec/READINGS.json')
    B=rd('cl989_keyan3_dispatch_womd_open_readings/exec/POST_READ_STDOUT.txt',lambda x:json.loads(x.splitlines()[-1]))
    bands=[t['A']['contribution'][1]['A95'] for t in [B['seeds'][str(i)] for i in sid]+[B['pool']]]
    bands.append(A['endpoints']['W2']['A95'])
    bands=np.array(bands)
    s=(bands[:,1]-bands[:,0])/3.92
    return d,L,da,toff,dg,s,bands
def templates():
    # i,j acted; I,J are the members also in the high displacement group
    counts=[]
    for i,j,nb,ni,nj,no in [(0,1,423,142,222,50),(0,2,265,16,324,12),(1,2,92,10,22,0)]:
        for a,b,c in ((1,1,nb),(1,0,ni),(0,1,nj),(0,0,no)):
            if c:counts.append((tuple(int(k in [i,j]) for k in range(3)),tuple(int(a if k==i else b if k==j else 0) for k in range(3)),c))
    counts.extend([((1,0,0),(0,0,0),4),((0,0,0),(0,0,0),618)])
    weights=[];mask=[];big=[];sign=[];heavy=[]
    for act,high,count in counts:
        for pos in (1,-1):
            h=count//2+(pos==1)*(count%2)
            for m,s,t in [(max(1,h//45),[pos]*3,1),(h//4,[pos,-pos,pos],0),(h//6,[pos,pos,-pos],0),(h//6,[-pos,pos,pos],0)]:
                if m==0:continue
                weights.append(m);mask.append(act);big.append(high);sign.append(s);heavy.append(t)
            rest=h-max(1,h//45)-h//4-2*(h//6)
            if rest:
                weights.append(rest);mask.append(act);big.append(high);sign.append([pos]*3);heavy.append(0)
    return tuple(map(np.array,(weights,mask,big,sign,heavy)))
def make(tgt,b=26.,trans=3.0):
    d,L,da,toff,dg,s,_=tgt
    R=2772
    weights,A,G,sign,heavy=templates()
    w=weights[:,None]/n
    assert weights.sum()+R==4972
    u=R/n
    # Both 12-row blocks have the same signed, absolute and quadratic totals
    desired=np.r_[(L-toff)-u*b*7/3,da,toff,d-da,dg,(n*s[:3]**2+da**2)-u*b**2*(52/6),
                  (n*s[3:]**2+np.array([da.mean(),d.mean()])**2)-u*b**2*(4/3)**2,trans]
    off=1-A
    def ev(v,jac=False):
        y=v.reshape(A.shape)*sign
        ya=y*A
        ya1=ya.mean(1,keepdims=True)
        all1=y.mean(1,keepdims=True)
        coef=-((sign<0).sum(1,keepdims=True)-(sign<0).astype(int))/6
        if not jac:
            vals=np.r_[np.sum(w*A*sign*y,0),np.sum(w*ya,0),np.sum(w*off*sign*y,0),np.sum(w*off*y,0),np.sum(w*G*y,0),np.sum(w*ya**2,0),np.sum(w*ya1**2),np.sum(w*all1**2),np.sum(w*coef*y)]
            return (vals-desired)/scale
        J=np.empty((21,len(weights),3))
        for r,mat in enumerate((A*sign,A,off*sign,off,G,2*ya)):
            J[3*r:3*r+3]=np.eye(3)[:,None,:]*mat
        J[18]=2*ya1*A/3;J[19]=2*all1/3;J[20]=coef
        return (J*(w*sign)).reshape(21,-1)/scale[:,None]
    scale=np.r_[[10]*3,[3]*3,[.3,.5,1.5],[.3,.5,1.5],[3]*3,[1.e4]*5,4.]
    start=(A*np.array([50,95,210])+off*np.array([1,2,6]))*(.6+heavy[:,None]*4)
    # Keep all extra magnitudes finite and nonzero, seeking a single feasible background, not bounds.
    fit=least_squares(ev,start.ravel(),jac=lambda a:ev(a,True),bounds=(.001,3500),max_nfev=700,ftol=1.e-13,xtol=1.e-13,gtol=1.e-13)
    print('synthetic equality tolerance',fit.nfev,np.max(abs(fit.fun)))
    if np.max(abs(fit.fun))>1.e-8:print('residual',fit.fun);raise ValueError('no match')
    base=fit.x.reshape(A.shape)*sign
    def fill(block,rest):
        return np.vstack((np.tile(np.array(block),(R//len(block),1)),np.repeat(rest,weights,axis=0),np.zeros((n-4972,3))))
    worlds=[]
    for rows in [((-6,-1,3),(1,1,2)),((-6,1,1),(-1,2,3))]:
        core=np.vstack([list(itertools.permutations(r)) for r in rows])
        worlds.append(fill(core*b,base))
    return worlds,fill([[1,1,1]],A),fill([[0,0,0]],G)
def test(draw=False):
    t=inputs();d,L,da,toff,dg,s,tar=t
    worlds,A,G=make(t)
    eq(A.sum(0),[4230,3733,3513]);eq(G.sum(0),[846,747,703])
    assert (G<=A).all() and A.max(1).sum()==4354 and G.max(1).sum()==1516
    eq(np.sort(worlds[0],axis=0),np.sort(worlds[1],axis=0))
    eq(np.cov(worlds[0].T),np.cov(worlds[1].T))
    eq(worlds[0].sum(1),worlds[1].sum(1))
    for name,m in [('I',worlds[0]),('II',worlds[1])]:
        eq(m.mean(0),d);eq(abs(m).mean(0),L)
        eq((m*A).mean(0),da);eq((m*G).mean(0),dg);eq((abs(m)*(1-A)).mean(0),toff)
        v=np.c_[m*A,(m*A).mean(1),m.mean(1)]
        eq(np.std(v,axis=0)/np.sqrt(n),s,1.e-7)
        cols=list(itertools.permutations(range(3),2))
        assert np.all(abs(m[:4972])>0)
        base=m[:4972]
        sign_agree=np.mean([(base[:,i]*base[:,j]>0).mean() for i,j in cols])
        win=np.mean([-np.mean(m[:,j]*(m[:,i]<0)) for i,j in cols])
        common=np.maximum(-m.mean(1),0).mean()
        peak=np.maximum(-m,0).mean()
        out(name+' all same, pair agree (within available), transfer over S, per-case oracle over S, instance oracle over S',np.mean(base.min(1)*base.max(1)>0),sign_agree,win,common,peak)
        assert (peak+2*win)/3<=common+1e-9
        out('corr d, combined A*d, combined d',*np.corrcoef(m.T)[np.triu_indices(3,k=1)],s[3],s[4])
        out('W',*m.mean(0));out('L',*abs(m).mean(0))
        out('A*d',*(A*m).mean(0));out('T_off',*(abs(m)*(1-A)).mean(0));out('G*d',*(m*G).mean(0))
        out('centers and max_abs',*v.mean(0),np.max(abs(m)))
    if draw:
        # Independent finite resampling demonstration, NOT the production index matrix.
        m=worlds[0]
        v=np.c_[m*A,(m*A).mean(1),m.mean(1)]
        g=np.random.default_rng(190433)
        vv=np.array([v[g.integers(0,n,size=(100,n))].mean(axis=1) for _ in range(200)]).reshape(-1,5)
        sim=np.quantile(vv,[.025,.975],axis=0).T
        print('simulated population I (not the production matrix or actual research intervals) and actual bands')
        for ab,cd in zip(sim,tar):out('  sim, target',*ab,*cd)
    print('OK 5858 synthetic rows. No match asserted for actual endpoints, arm-level outcomes, pixel trajectories, zero pattern beyond the specified supports, or unreported observations.')
if __name__=='__main__':test('--simulate' in sys.argv)
