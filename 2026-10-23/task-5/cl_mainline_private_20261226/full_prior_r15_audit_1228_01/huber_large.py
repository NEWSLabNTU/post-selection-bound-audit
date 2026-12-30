"""Same optional second-origin analysis for the larger shape's only outlier block. All rows/draws retained;
the Huber surrogate produces directions only. Lower certificate and loss are unchanged."""
from hashlib import sha256
from pathlib import Path
s=Path(__file__).with_name('bench_fix.py')
exp='55225acbc97026514827650833bf942de62d1939749c45b5024ecadcb2f82b29'
print('original proposal observed',sha256(s.read_bytes()).hexdigest(),'expected',exp)
assert sha256(s.read_bytes()).hexdigest()==exp
from bench_fix import *
class Huber(Proposal):
    def solve(self,c,cold=False):
        cnt=np.repeat(c,self.T).astype(float)
        total=cnt.sum()
        if total==0:return np.zeros_like(self.y),0.,0,[],0.
        w=self.init.copy()
        eps=2.**-10
        res=(self.yy-self.xx@w).reshape(-1,2)
        for it in range(60):
            length=np.sqrt(res[:,0]**2+res[:,1]**2)
            interior=length<eps
            f=cnt@(length+.5/eps*np.maximum(eps-length,0.)**2)
            q=res/np.maximum(length[:,None],eps)
            g=-self.xx.T@(q*cnt[:,None]).reshape(-1)
            violation=np.where(self.F|(w>0),abs(g),np.maximum(0,-g))
            if max(violation)/total<2.e-10:break
            z=(self.x[:,0]*q[:,1,None]-self.x[:,1]*q[:,0,None])
            z[interior]=0
            H=z.T@(z*(cnt/np.maximum(length,eps))[:,None])
            if np.any(interior):
                xc=self.x[interior].reshape(-1,len(w))
                H+=xc.T@(xc*np.repeat(cnt[interior]/eps,2)[:,None])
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
                l=np.sqrt(rr[:,0]**2+rr[:,1]**2)
                if cnt@(l+.5/eps*np.maximum(eps-l,0.)**2)<=f*(1+2e-15):break
                v=(w+v)/2
            w,res=v,rr
        if cold:self.init=w.copy()
        exactnorm=np.sqrt(res[:,0]**2+res[:,1]**2)
        primal=cnt@exactnorm/total
        q=(1.-2.**-40)*(res/np.maximum(exactnorm[:,None],eps))
        active=self.ids[(w>0)&self.pos]
        assert np.min(w[self.pos])>=0
        return q.reshape(self.y.shape),primal,it+1,active,float(abs(w).max())

n=4972
rng=np.random.default_rng(12281802+n)
counts=np.vstack([np.ones(n,dtype=np.int64),rng.multinomial(n,np.ones(n)/n,size=2000)]).astype(np.int64)
m=int(np.floor(n*.19))
print('seed',12281802+n,'n block',n,m,'draws',len(counts)-1,'python',sys.version,'np',np.__version__)
A,y,V,free=simulate(m,True,0,rng)
P=Proof(A,y,free)
M=Proposal(A,y,free)
retry=Huber(A,y,free)
old=[];new=[];ta=0.;tb=0.;tick=time.perf_counter()
for i,c in enumerate(counts[:,:m]):
    t=time.perf_counter()
    q,pr,its,ac,_=M.solve(c,cold=i==0)
    lo=P.cert(c,q,prefer=ac)[0]/(int(c.sum())*30)
    gap=pr-float(lo)
    old.append(gap)
    ta+=time.perf_counter()-t
    if gap>.001:
        t=time.perf_counter()
        q2,pr2,ii,ac2,_=retry.solve(c)
        lo2=P.cert(c,q2,prefer=ac2)[0]/(int(c.sum())*30)
        gap=min(pr,pr2)-float(max(lo,lo2))
        tb+=time.perf_counter()-t
        print('draw, starter iters, prior gap, Huber iters, both gap',i,its,old[-1],ii,gap)
    new.append(gap)
print('seconds primary/extra/total',ta,tb,time.perf_counter()-tick)
for label,r in [('first',old),('use both available',new)]:
    print(label,'count >.001 diagnostic, gap quantiles min med p95 max',sum(x>.001 for x in r[1:]),np.quantile(r[1:],[0,.5,.95,1]))
    assert min(r)>-1.e-8
print('expected 1 first draw gaps >.001 per matching seed block, observed',sum(x>.001 for x in old[1:]))
print('RESULT: PASS')