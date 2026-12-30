"""One local synthetic seed, all 4 large-comparator blocks (10/7), original 30 frames, 2,000 bootstrap draws.
python -B bench.py 3247 2000   BLAS=1. This does not implement the study pipeline.
"""
from pathlib import Path
from hashlib import sha256
exp='1b43956ae975b5f00b61a5035d7bc8546427be445c74b937aa40305330aef27e'
a=sha256(Path(__file__).with_name('witness.py').read_bytes()).hexdigest()
print('kernel observed',a,'expected',exp);assert a==exp
from witness import *
import os
def simulate(n,active,regime,rng):
    # binary64 stored values. Structured folds, continuous correlated tracks, fixed score/gate masks.
    t=np.linspace(.15,1,30)[None,:,None]
    def wave(w):
        return w*(rng.normal(size=(n,1,2))*t+.20*rng.normal(size=(n,1,2))*t*t+.055*rng.normal(size=(n,30,2)))
    fold=rng.integers(0,5,size=(n,1,1))
    p=wave(28)
    gate=(rng.random((n,1,1))<.75)
    if active and regime==0:p[:,:,0]*=gate[:,0,:]
    if active:
        cg=p*gate
        n6=(wave(17)*((~gate)|(rng.random((n,1,1))<.5)))
        a0=cg*[1.,0.];a1=cg*[0.,1.]
        atom=(a0*(fold+1)+a1*(6-fold)+2*n6)/8
        direct=(a0*(5-fold)+a1*(fold+1)+(fold+2)*n6)/8
        src=[a0,a1,n6,atom,direct]
    else:
        src=[p*[1.,0.],p*[0.,1.]]
        direct=np.zeros_like(p);atom=np.zeros_like(p)
    ps=p*(.5 if regime==0 else np.where(fold<2,.7,1.5))
    b=wave(21)*(rng.random((n,1,1))<.7)
    d1=atom+b
    d2=b*(.5+.25*fold)
    d3=(.67*b+wave(11))*(rng.random((n,1,1))<.86)
    A=np.stack(src+[d1,d2,d3,ps*[1.,0.],ps*[0.,1.]],axis=-1)
    own=wave(18)*(rng.random((n,1,1))<.68)
    V=direct+own
    # control effect sign across replicas; nonnegative constraints can be binding
    target=direct +.9*own +.1*ps - .17*d3 +.12*d1 + wave(128) + rng.normal(size=(n,30,2))*24
    y=target
    assert max(abs(A).max(),abs(y).max(),abs(V).max())<=2048
    free=[0,1,2,8,9] if active else [0,1,5,6]
    return A,y,V,free
class Proposal:
    def __init__(self,A,y,free):
        self.A=A;self.y=y
        n,T,_,k=A.shape
        # Only for proposing directions; the certificate always gets all columns.
        keep=[]
        for j in range(k):
            if any(np.array_equal(A[...,j],A[...,l]*.5) for l in keep):continue
            keep.append(j)
        self.ids=np.array(keep)
        self.pos=np.array([j not in free for j in keep])
        self.F=~self.pos
        self.x=A[...,keep].reshape(-1,2,len(keep)).copy(order='C')
        self.xx=self.x.reshape(-1,len(keep));self.yy=y.reshape(-1)
        self.T=T
        self.init=np.zeros(len(keep))
    def solve(self,c,cold=False):
        cnt=np.repeat(c,self.T).astype(float)
        total=cnt.sum()
        if total==0:return np.zeros_like(self.y),0.,0,[],0.
        w=self.init.copy()
        eps=1.e-9
        res=(self.yy-self.xx@w).reshape(-1,2)
        for it in range(15):
            length=np.sqrt(res[:,0]**2+res[:,1]**2+eps**2)
            f=cnt@length
            q=res/length[:,None]
            g=-self.xx.T@(q*cnt[:,None]).reshape(-1)
            violation=np.where(self.F|(w>0),abs(g),np.maximum(0,-g))
            if max(violation)/total<2.e-10:break
            z=(self.x[:,0]*q[:,1,None]-self.x[:,1]*q[:,0,None])
            H=z.T@(z*(cnt/length)[:,None])
            H.flat[::len(w)+1]+=1.e-10*np.max(H.diagonal())+1.e-16
            # bound-constrained Newton candidate: solve the tiny quadratic on updated faces.
            b=H@w-g
            on=self.F|(w>0)|(g<0)
            for _ in range(12):
                v=np.zeros_like(w)
                v[on]=np.linalg.solve(H[np.ix_(on,on)],b[on])
                neg=self.pos&(v<0)
                if neg.any():
                    on[neg]=False;continue
                pick=np.where(~on,b-H@v,-np.inf)
                if max(pick)<=1e-12*total:break
                on[np.argmax(pick)]=True
            v[self.pos]=np.maximum(0,v[self.pos])
            for _ in range(15):
                rr=(self.yy-self.xx@v).reshape(-1,2)
                if cnt@np.sqrt(rr[:,0]**2+rr[:,1]**2+eps**2) <= f*(1+2e-15):break
                v=(w+v)/2
            w,res=v,rr
        if cold:self.init=w.copy()
        exactnorm=np.sqrt(res[:,0]**2+res[:,1]**2)
        primal=cnt@exactnorm/total
        q=(1.-2.**-40)*(res/np.maximum(exactnorm[:,None],eps))
        active=self.ids[(w>0)&self.pos]
        assert np.min(w[self.pos])>=0
        return q.reshape(self.y.shape),primal,it+1,active,float(abs(w).max())
def go(n,b):
    t0=time.perf_counter()
    rng=np.random.default_rng(12281802+n)
    print('Python',sys.version,'numpy',np.__version__,'seed',12281802+n,'n',n,'draws',b,'BLAS',[(a,os.environ.get(a)) for a in ['OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS']])
    by=np.array([.19,.39,.13,.29])
    size=np.floor(n*by).astype(int);size[-1]+=n-size.sum()
    # shared scene boot across four disjoint cells of one seed
    counts=np.vstack([np.ones(n,dtype=np.int64),rng.multinomial(n,np.ones(n)/n,size=b)]).astype(np.int64)
    assert np.all(counts.sum(1)==n)
    sumLB=[F(0) for _ in counts];sumP=np.zeros(b+1);sumV=[F(0) for _ in counts]
    start=0;tot=np.zeros(5)
    for g,nn in enumerate(size):
        active=g<2
        A,y,V,free=simulate(nn,active,g%2,rng)
        it0=time.perf_counter();P=Proof(A,y,free,oracle=True);it1=time.perf_counter()
        # use a verified upper for V based on the actual dyadic y and V. Difference represented in exact integer units.
        X,e=dyadic(np.concatenate([y,V],axis=-1));D=max(40,max(e))
        for j,h in enumerate(e):X[...,j]=X[...,j]<<(D-h)
        delta=X[...,:2]-X[...,2:]
        vu=[sum((ceil_sqrt(a*a+b*b)+(1<<(D-40))-1)>>(D-40) for a,b in row) for row in delta]
        M=Proposal(A,y,free)
        ts=time.perf_counter();data=[]
        print('block',g,'n',nn,'columns',A.shape[-1],'segments A/G',P.na,P.ng,'Gram/setup',round(it1-it0,3),'with V',round(ts-it0,3),flush=True)
        for idx,c in enumerate(counts[:,start:start+nn]):
            at=time.perf_counter()
            q,pr,steps,ac,coef=M.solve(c,cold=idx==0)
            bt=time.perf_counter()
            low,info=P.cert(c,q,prefer=ac)
            vt=fixed(c,vu)
            ct=time.perf_counter()
            if idx==0:
                d1,d2=P.cert(c,q,prefer=ac,audit=True)
                assert low==d1
            # floating primal here is only a tightness diagnostic
            sumLB[idx]+=low/(30*n); sumP[idx]+=pr*c.sum()/n;sumV[idx]+=vt/(30*n)
            local=pr-float(low)/(30*max(1,int(c.sum())))
            data.append([bt-at,ct-bt,local,steps,coef,info.get('pad',0),info.get('rankE',0)])
            if idx==b//2 or idx==20:print('at',idx,'elapsed',round(time.perf_counter()-ts,2),'avg last diagnostics',np.mean(data,axis=0),flush=True)
        z=np.array(data)
        tt=time.perf_counter()-it0
        print('block times: setup,proposal,exact+V,total',np.round([ts-it0,*z[:,:2].sum(0),tt],4),'gap quantiles',np.quantile(z[:,2],[0,.5,.95,1]),'gap >.001',sum(z[:,2]>.001),'max w',max(z[:,4]),flush=True)
        tot+=np.array([ts-it0,*z[:,:2].sum(0),tt,nn])
        start+=nn
        del P,A,M,X
    L=np.array(list(map(float,sumLB))); V=np.array(list(map(float,sumV)))
    dif=[u-v for u,v in zip(sumLB,sumV)]
    gap=sumP-L
    print('overall time setup,proposal,exact+V,block total,n',tot,'all in',time.perf_counter()-t0)
    print('point L, primal float, V-upper',L[0],sumP[0],V[0])
    print('gaps min median p95 max',np.quantile(gap,[0,.5,.95,1]),'count >0.001',sum(gap[1:]>.001),'count L above float primal by >1e-8 expected 0',sum(gap< -1e-8))
    assert not np.any(gap< -1e-8)
    print('draws L-V>0 exact count',sum(d>0 for d in dif[1:]),'linear lower quantile, exact 2.5% of b-1 then shown to float')
    s=sorted(dif[1:]);k,f=divmod(b-1,40); print('L-V q025',float((s[k]*(40-f)+s[k+1]*f)/40),'P-V approx q025',np.quantile(sumP[1:]-V[1:],.025))
    print('scope ONLY synthetic one seed one comparator, no official starts or production pipeline. RESULT: PASS')
if __name__=='__main__':go(int(sys.argv[1]),int(sys.argv[2]))