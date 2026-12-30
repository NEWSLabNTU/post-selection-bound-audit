"""Small exact lower witness for synthetic study. No task data or scoring. python -B.
Rows scene*time*2, last column is desired y, actions preceding it.
All inputs finite binary64. No coefficient restrictions except the cone signs.
Totals returned before dividing by scene multiplicity * frames. Use Fraction for comparisons.
"""
import math,sys,time
from fractions import Fraction as F
import numpy as np
Q=1<<30
def dyadic(x):
    """e[j]>=0, Xint/2**e = original column. Never round an input."""
    assert x.dtype==np.float64 and np.isfinite(x).all()
    d=x.reshape(-1,x.shape[-1])
    y=np.empty(d.shape,dtype=object); e=[]
    for j in range(d.shape[1]):
        ratios=[float(a).as_integer_ratio() for a in d[:,j]]
        shift=max(v.bit_length()-1 for u,v in ratios);e.append(shift)
        y[:,j]=[u<<(shift-(v.bit_length()-1)) for u,v in ratios]
    return y.reshape(x.shape),e
def limbs(x,b):
    # sign-magnitude chunks; int -> integer-valued binary64
    parts=[];mask=(1<<b)-1
    neg=x<0;v=np.abs(x)
    while True:
        d=np.asarray(v&mask,dtype=np.float64);d[neg]*=-1
        parts.append(d)
        v=v>>b
        if not v.any():break
    return np.ascontiguousarray(np.stack(parts,axis=1).reshape(len(x),-1).T),len(parts)
def combine(a,b):
    ans=[0]*len(a[0])
    for row in a[::-1]:
        ans=[(v<<b)+int(d) for v,d in zip(ans,row)]
    return ans
def solve(G,m,E):
    """Solve G_EE h = L m_E by fraction-free elimination; PSD with m_E in range."""
    rows=[([G[i][j] for j in E]+[m[i]]) for i in E]
    n=len(rows)
    prev=1; keep=[]
    for j in range(n):
        p=rows[j][j]
        assert p>=0
        if p==0:
            assert not any(rows[j][j:])
            continue
        keep.append(j)
        for i in range(j+1,n):
            a=rows[i];d=a[j];r=rows[j]
            for k in range(j+1,n+1):
                a[k]=(a[k]*p-d*r[k])//prev
        prev=p
    L=prev
    h=[0]*len(m)
    for i in keep[::-1]:
        h[E[i]]=(L*rows[i][-1]-sum(rows[i][k]*h[E[k]] for k in keep if k>i))//rows[i][i]
    return h,L,len(keep)
def correction(G,m,free,prefer=()):
    k=len(m)-1; E=set(free)|set(prefer)
    steps=0
    while True:
        steps+=1
        h,L,rk=solve(G,m,sorted(E))
        u=[v*L-sum(hj*g for hj,g in zip(h,row)) for row,v in zip(G,m)]
        assert L>0 and all(u[j]==0 for j in E)
        pos={j for j in range(k) if u[j]>0}
        if not pos:break
        E.update(pos)
        assert steps<=k+1
    en=sum(x*y for x,y in zip(h,m))
    assert en>=0
    # s >= sqrt(ener), integer ceil. min count >=1 for included frames.
    s=math.isqrt(en//L)
    if s*s*L<en:s+=1
    return u[-1],L,h,s,rk,steps,u
class Proof:
    def __init__(self,A,y,free,oracle=False):
        self.n,self.T,two,k=A.shape
        assert two==2 and y.shape==(self.n,self.T,2)
        self.free=tuple(free); self.k=k
        assert set(self.free)<=set(range(k))
        H=np.concatenate((A,y[...,None]),axis=-1)
        Z,self.exp=dyadic(H); P=Z.reshape(self.n,2*self.T,k+1)
        if oracle:self.raw=P
        # exact scene-wise Grams, once. array type object forces Python integer multiplication
        assert isinstance(P[0,0,0],int)
        G=P.swapaxes(1,2)@P
        ii,jj=np.triu_indices(k+1)
        self.ij=list(zip(ii,jj)); self.bg=30
        self.gg,self.ng=limbs(G[:,ii,jj],self.bg)
        # Each multiply accumulated exactly even if dot is reassociated.
        self.bz=17
        self.bx=min(27,52-self.bz-(2*self.T*self.n).bit_length())
        assert self.bx>0
        self.aa,self.na=limbs(P.reshape(-1,k+1),self.bx)
        assert (1<<self.bx)*(1<<self.bz)*2*self.T*self.n < (1<<53)
    def cert(self,c,q,prefer=(),audit=False):
        # q is arbitrary from optimizer; truncate first and check integer unit balls
        assert c.dtype==np.int64 and (c>=0).all() and c.max()<=2**20
        n=int(c.sum()); assert 0<=n<=2**20
        if not n:return F(0),{'empty':True}
        assert np.isfinite(q).all() and np.max(np.abs(q))<=1.01 and q.shape==(self.n,self.T,2)
        z=np.trunc(q*Q).astype(np.int64)
        assert np.max(np.sum(z*z,axis=-1))<=Q**2
        v=(z*c[:,None,None]).ravel()
        # signed base 2^bz; truncate at most 3 chunks
        mask=(1<<self.bz)-1
        b0=(v&mask).astype(float); b1=v>>self.bz
        if b1.min()<=-1<<self.bz or b1.max()>=1<<self.bz:
            B=np.column_stack((b0,b1&mask,b1>>self.bz)).astype(float)
        else:B=np.column_stack((b0,b1))
        p=(self.aa@B).reshape(self.na,self.k+1,-1)
        tmp=[combine(p[:,:,i],self.bx) for i in range(B.shape[1])]
        m=combine(tmp,self.bz)
        sums=combine((self.gg@c.astype(float)).reshape(self.ng,-1),self.bg)
        G=[[0]*(self.k+1) for j in range(self.k+1)]
        for (i,j),a in zip(self.ij,sums):G[i][j]=a;G[j][i]=a
        u,L,h,s,rk,steps,mout=correction(G,m,self.free,prefer)
        lower=F(max(u,0), (1<<self.exp[-1])*L*(Q+s))
        if audit:
            # independent full verification directly in the original rows with Python integers
            vr=self.raw.reshape(-1,self.k+1)
            cc=np.repeat(c,2*self.T).astype(object)
            assert list(vr.T@v.astype(object))==m
            assert (vr.T@(vr*cc[:,None])).tolist()==G
            zz=z.ravel().astype(object)*L-vr@np.array(h,dtype=object)
            assert all(a*a+b*b<=((Q+s)*L)**2 for (a,b),w in zip(zz.reshape(-1,2),cc[::2]) if w)
            vals=list(vr.T@(zz*cc))
            assert vals==mout and max(vals[:-1])<=0 and all(vals[j]==0 for j in self.free)
            assert lower==max(F(0),F(vals[-1],(1<<self.exp[-1])*L*(Q+s)))
        return lower,dict(rankE=rk,steps=steps,pad=s/Q,empty=False)
def unit(z):
    d=np.sqrt(np.sum(z*z,axis=-1))
    return z/np.where(d>0,d,np.inf)[...,None]
def ceil_sqrt(x):
    s=math.isqrt(x)
    return s+(s*s!=x)
def ade_up(delta):
    # certified upper on the given dyadic error table, per scene SUM frames, units 2^-40.
    # residual input treated exactly as supplied; if given two raw coordinates, subtract in integers first
    y,e=dyadic(delta)
    d=max(max(e),40)
    return [sum((ceil_sqrt((a<<(d-e[0]))**2+(b<<(d-e[1]))**2)+(1<<(d-40))-1)>>(d-40) for a,b in row) for row in y]
def fixed(c,up):
    return F(sum(int(v)*u for v,u in zip(c,up)),1<<40)
