"""Purely synthetic; paired bounds in 30-frame ADE, including the zero action."""
import sys,random,math
from fractions import Fraction as F
print(sys.version,sys.argv,"seed 271209. Synthetic only.")
def check(note,x,want):
    print(note,x,'expected',want)
    assert x==want
def menu(z,d,q,u,t):
    ids=list(range(len(d)))
    H=[0]
    while len(H)<min(len(ids),8):
        H.append(max((i for i in ids if i not in H),key=lambda i:min(z(d[i],d[j]) for j in H)))
    H=sorted(H)
    def s(i):return z(q,d[0])-z(q,d[i])
    def g(i):return z(u,d[0])-z(u,d[i])
    def best(A):return max(A[1:],key=s)
    i,k=best(ids),best(H)
    a=i if s(i)>t else 0
    b=k if s(k)>t else 0
    j=min(H,key=lambda r:z(d[a],d[r]))
    miss=int(a not in H)
    r=min(z(d[i],d[o]) for o in H[1:])
    eps=z(d[a],d[j])
    cap=miss*max(z(d[a],d[o]) for o in H)
    cost=g(a)-g(b)
    loss=g(j)-g(b)
    return (cost,eps,loss,cap,s(i)-t,r,a,b,s(i)-s(k),z(d[a],d[b]),miss)
x=F(9999,1000)
for h in (0,F(1,3)):
    row=menu(lambda x,y:abs(x-y),[0,1,2,3,4,5,6,10,x],x+h/1000,10,F(19997,2000))
    w= (x,F(1,1000),10,x) if h==0 else (F(-1,1000),F(1,1000),0,x)
    check('L_S, epsilon, snap advantage, B',row[:4],w)
# The margin test cannot use zero action. Empty slots are not added to the replacement list.
def dist(x,y):return sum(math.hypot(a-c,b-d) for (a,b),(c,d) in zip(x,y))/30
rng=random.Random(271209)
def track():return [(rng.uniform(-2,2),rng.uniform(-2,2)) for _ in range(30)]
n=1600; counts=[0]*5
changes=exits=0
for it in range(n):
    d=[[(0.,0.)]*30]+[track() for _ in range(rng.randint(8,14))]
    q,u=track(),track()
    row=menu(dist,d,q,u,rng.uniform(-.8,.1))
    l,e,v,b,m,r,a,k,drop,delta,miss=row
    counts[0]+=int(abs(l-v)<=e+1e-12)
    counts[1]+=int(abs(l)<=delta+1e-12 and delta<=b+1e-12)
    counts[2]+=int(0<=drop<=r+1e-12)
    counts[3]+=int(not (m>r and k==0))
    counts[4]+=int(miss or a==k)
    changes+=int(a!=k); exits+=int(a!=0 and k==0)
check('snap, envelope, score loss, margin, unaffected',counts,[n]*5)
print('changed and exits, descriptive only',changes,exits)
print('RESULT: PASS')