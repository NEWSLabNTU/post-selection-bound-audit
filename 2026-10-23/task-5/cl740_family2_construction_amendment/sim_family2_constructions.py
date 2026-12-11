import random, itertools, collections
def induced(sig, S):
    # sig: dict on U; induced permutation on subset S
    out={}
    for o in S:
        x=sig[o]
        while x not in S: x=sig[x]
        out[o]=x
    return out
def rankmap(k1,k2,S):
    a=sorted(S,key=lambda o:k1[o]); b=sorted(S,key=lambda o:k2[o])
    return {a[r]:b[r] for r in range(len(S))}
rnd=random.Random(1)
# uniformity: U of 7, S of 4, count induced perms
U=list(range(7)); S=[0,2,3,5]
c=collections.Counter()
N=240000
for _ in range(N):
    p=U[:]; rnd.shuffle(p); sig=dict(zip(U,p))
    m=induced(sig,set(S)); c[tuple(m[o] for o in S)]+=1
vals=list(c.values()); print('induced perms seen',len(c),'of 24; min/max freq',min(vals)/N*24,max(vals)/N*24)
fp=sum(v for k,v in c.items() if any(k[i]==S[i] for i in range(4)))/N
print('P(some fixed point) induced',round(fp,4),'uniform=',round(1-sum((-1)**k/__import__('math').factorial(k) for k in range(5)),4))
# retention under churn: window of n objects, e exits + e entries between adjacent windows
def ret(n,e,trials=20000):
    rr=rc=tot=0
    for _ in range(trials):
        pool=list(range(n+e))
        W1=set(range(n)); out=set(rnd.sample(sorted(W1),e)); W2=(W1-out)|set(range(n,n+e))
        Uall=list(W1|W2); k1={o:rnd.random() for o in Uall}; k2={o:rnd.random() for o in Uall}
        p=Uall[:]; rnd.shuffle(p); sig=dict(zip(Uall,p))
        r1,r2=rankmap(k1,k2,W1),rankmap(k1,k2,W2); c1,c2=induced(sig,W1),induced(sig,W2)
        for o in W1&W2:
            tot+=1; rr+=r1[o]==r2[o]; rc+=c1[o]==c2[o]
    return rr/tot, rc/tot
for n in (14,30):
    for e in (0,1,2,4):
        r,cc=ret(n,e,4000); R1=1/n
        print(f'n={n} swaps={e}: rank R2={r:.3f} kappa={(r-R1)/(1-R1):.3f} | cycle R2={cc:.3f} kappa={(cc-R1)/(1-R1):.3f}')
