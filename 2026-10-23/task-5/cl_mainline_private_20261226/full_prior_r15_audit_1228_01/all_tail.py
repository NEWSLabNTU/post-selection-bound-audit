"""Whole synthetic 3247 replay with targeted, second-origin Huber proposals; offline 3-worker diagnostic. All rows/draws retained;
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

from concurrent.futures import ThreadPoolExecutor
n=3247
rng=np.random.default_rng(12281802+n)
counts=np.vstack([np.ones(n,dtype=np.int64),rng.multinomial(n,np.ones(n)/n,size=2000)]).astype(np.int64)
size=np.floor(n*np.array([.19,.39,.13,.29])).astype(int);size[-1]+=n-size.sum()
print('python numpy seed n sizes',sys.version,np.__version__,12281802+n,n,size)
data=[simulate(m,g<2,g%2,rng) for g,m in enumerate(size)]
def part(g):
    t0=time.perf_counter()
    A,y,V,free=data[g]
    M=Proposal(A,y,free);retry=Huber(A,y,free)
    P=Proof(A,y,free)
    X,e=dyadic(np.concatenate([y,V],axis=-1));D=max(40,max(e))
    for j,h in enumerate(e):X[...,j]=X[...,j]<<(D-h)
    delta=X[...,:2]-X[...,2:]
    vu=[sum((ceil_sqrt(a*a+b*b)+(1<<(D-40))-1)>>(D-40) for a,b in row) for row in delta]
    start=int(sum(size[:g]));nn=size[g];ret=[];sec=0.;big=0
    for i,c in enumerate(counts[:,start:start+nn]):
        denom=int(c.sum())*30
        q,pr,its,ac,_=M.solve(c,cold=i==0)
        lo=P.cert(c,q,prefer=ac)[0]; Vup=fixed(c,vu)
        l=lo; p=pr
        if denom and pr-float(lo)/denom>.001:
            big+=1
            t=time.perf_counter()
            q2,pr2,ii,ac2,_=retry.solve(c)
            lo2=P.cert(c,q2,prefer=ac2)[0]
            p=min(p,pr2);l=max(l,lo2)
            sec+=time.perf_counter()-t
        ret.append((lo,l,Vup,pr*denom,p*denom))
    print('block',g,'number of second proposals',big,'extra seconds',sec,'seconds all',time.perf_counter()-t0,flush=True)
    return ret
def report(parts):
    got=list(zip(*parts))
    vals=[[sum(x)/(n*30) for x in zip(*row)] for row in got]
    for l,k,name in [(0,3,'first'),(1,4,'max certified of first and second')]:
        gap=[r[k]-float(r[l]) for r in vals[1:]]
        print(name,'count > .001; min median p95 max',sum(x>.001 for x in gap),np.quantile(gap,[0,.5,.95,1]))
        assert min(gap)>-1e-8
        b=sorted([r[l]-r[2] for r in vals[1:]])
        qq=(b[49]+39*b[50])/40
        print(name,'exact quantile displayed as float',float(qq),'positive',sum(v>0 for v in b),'P-V approximate',np.quantile([v[k]-float(v[2]) for v in vals[1:]],.025))
    print('rows with smaller lower after retry observed',sum(r[1]<r[0] for r in vals),'expected 0')
    assert all(r[1]>=r[0] for r in vals)
t=time.perf_counter()
with ThreadPoolExecutor(max_workers=3) as ex:parts=list(ex.map(part,[0,1,2,3]))
report(parts)
print('total seconds from thread start, not a single-thread timing',time.perf_counter()-t)
print('RESULT: PASS')