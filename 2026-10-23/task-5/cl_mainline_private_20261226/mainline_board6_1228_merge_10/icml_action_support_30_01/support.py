import hashlib,re,sys
from pathlib import Path
def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def test(x,actual,expected):
    print(x, 'observed',actual,'expected',expected)
    if actual!=expected: raise SystemExit(1)
refs={"37":["cl_supp04_paired_futures_20261229\\next_n\\step_p\\records\\seed_20261006.npz","b2029eae1d64b227f22aaba687c7da5db0d3a549931ea0bd88dbb5d66f8fcbf6"],"38":["cl_supp04_paired_futures_20261229\\next_n\\step_p\\records\\seed_20261007.npz","47667af32b1093bb878aa3396759193260021d3ffa30c55422e0050aac015e46"],"39":["cl_supp04_paired_futures_20261229\\next_n\\step_p\\records\\seed_20261008.npz","2d7ee5ef23ddfd0ae2d918d3549768247165b8a4c31ddc59e77ea9f1598b8543"],"40":["cl_supp04_paired_futures_20261229\\next_n\\step_p\\records\\paired.npz","05c83c97fde54102104dd381b26e9f579331fade9f8c1d00d370657098582baa"]}
# A local sensitivity calculation, Q1 of simulated skew example 29P. No refitting.
import numpy as np, math, itertools
print("python -IB -X utf8",sys.argv[0],"Python",sys.version,"numpy",np.__version__)
for name,h in refs.values(): test(name,sha(name),h)
n=460
def L(v):return np.hypot(v[...,0],v[...,1]).mean(axis=-1)*1000
x=np.zeros((3,n)); dist=np.zeros_like(x); equiv=np.zeros((3,n,2))
for h in range(3):
    with np.load(refs[str(37+h)][0],allow_pickle=False) as z:
        seed=int(z['seed'])
        test("seed",seed,20261006+h)
        test("Q1",str(z['cols'][2]),"question1")
        m=z['eligible'].astype(bool)
        test("excluded indices",np.flatnonzero(~m).tolist(),list(range(13,n,37)))
        q,s,r,p=z['ordinals'].T
        A,P=z['gates'].astype(bool).T
        x[h]=z['reference'][:,2]
        other=z['reference'][:,6:8].copy()
    # Only synthetic menu construction, using the stream of fixtures.make(world='skew').
    rng=np.random.default_rng(seed)
    X=rng.standard_normal((n,36));rng.normal(0,.6,(n,30,2))
    u=X[:,0,None,None]*np.linspace(.25,1.,30)[None,:,None]
    sig=np.concatenate((.06*u,.02*u),axis=2)
    alt=sig+rng.normal(0,.025,(n,30,2))
    rng.normal(0,.009,(n,30,2));rng.random((n,1,1))
    for i in np.flatnonzero(m):
        a=rng.normal(0,.09,(8+i%9,30,2))[3:]
        a[0]=a[-1]=alt[i];a[1]=sig[i]
        rng.normal(0,.04,(6,30,2))
        dist[h,i]=A[i]*L(a[q[i]]-a[r[i]])
        equiv[h,i]=[A[i]*L(a[q[i]]-a[s[i]]),L(A[i]*a[q[i]]-P[i]*a[p[i]])]
    test("two stored envelopes within inherited 1e-8 mm",np.max(abs(other-equiv[h]))<=1.e-8,True)
    test("|gain| bounded by actual distance",np.all(abs(x[h])<=dist[h]+1.e-8),True)
u=x.mean(0); b=dist.mean(0); M=int(m.sum()); T=u.sum()
ix=np.flatnonzero(b>0)
test("eligible, distinct keys, differing rows",(M,len(ix),int((dist>0).sum())),(447,6,6))
with np.load(refs["40"][0],allow_pickle=False) as z:
    draws=z["draws"]; old=z["eligible"][:,2]
test('draws',draws.shape,(2000,n))
v=u[draws].sum(1)/m[draws].sum(1)
test("paired original vs direct absolute error <=1e-8 mm",np.max(abs(np.r_[T/M,v]-old))<=1.e-8,True)
test("direct positive negative zero draws",((v>0).sum(),(v<0).sum(),(v==0).sum()),(1987,9,4))
print('Eligible Q1 unaltered simulated mean, paired band',T/M,np.quantile(v,[.025,.975]))
print('winners, losers, signed gross components, distance, mm per eligible key',(u>0).sum(),(u<0).sum(),u[u>0].sum()/M,u[u<0].sum()/M,b.sum()/M)
# Scenarios keep denominator and fitted outputs. For one differing seed per key,
# the loss bound is attainable by putting that key's future on the opposing output.
def top(arr,k):return np.sort(arr)[-k:].sum()
order=ix[np.argsort(-b[ix],kind="stable")]
print('by distance, gain vs distance in mm per eligible key',[(round(u[i]/M,8),round(b[i]/M,8)) for i in order])
print('k  zero_by_dist   universal_floor_when_zeroed   worst_zero_up_to_k   floor_when_future_changes_up_to_k')
for k in range(1,7):
    df=(T-top(u+b,k))/M
    zf=(T-top(np.maximum(u,0),k))/M
    vals=[(u[j].sum(),b[j].sum()) for length in range(k+1) for t in itertools.combinations(ix,length) for j in [list(t)]]
    refz=min(T-a for a,d in vals)/M
    refd=min(T-a-d for a,d in vals)/M
    print(k,(T-u[order[:k]].sum())/M,(T-top(b,k))/M,zf,df)
    test('independent enumeration (two bounds) within 1e-12',max(abs(df-refd),abs(zf-refz))<1.e-12,True)
print('Conditional necessary distances only, NOT measurements of Wayformer movement.')
# Mainline r7_4, lines 84,123. Published precision .001 mm.
print('Wayformer ordinary z equivalent, not a calibrated z',1.773*3.92/(2.841-.707))
for k in (1,6,32):
    print('If <=k keys explain the entire observed net, minimum average inter-arm distance over top k mm, displayed and allowing for rounding',k,3247*1.773/k,3247*(1.773-.0005)/k)
# Separate exact toy: p(win)=5/n, p(loss)=1/n, rest 0. Gains +1 / -5, true mean zero.
N=5858
prob=(1-1/N)**N-sum(math.comb(N,j)*(5/N)**j*(1-6/N)**(N-j) for j in range(4))
print('P(no losses and >=4 wins) under toy law',prob,'upper P(no wins in a redraw | this event)',(1-4/N)**N)
print("No inference on real adverse tails. No change to the registered criterion.")
