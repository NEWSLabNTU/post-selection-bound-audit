"""Mathematical tests on newly constructed examples only. No experiment files."""
from math import hypot,cos,sin,pi,fsum,sqrt
from random import Random
import sys
seed=6412701
rng=Random(seed)
print('Synthetic only',sys.version,'seed',seed,'absolute tolerance 1e-9')
def check(k,v,w):
 print(k,'observed',v,'expected',w)
 assert abs(v-w)<1e-9
def U(a):return [(a,0.)]*30
def V(a):return [(0.,a)]*30
def mul(a,k):return [(k*x,k*y) for x,y in a]
def add(a,b):return [(x+i,y+j) for (x,y),(i,j) in zip(a,b)]
def L(a):return fsum(hypot(x,y) for x,y in a)/len(a)
def gain(a,b):return L(a)-L(add(a,mul(b,-1)))
def dot(a,b):return fsum(x*i+y*j for (x,y),(i,j) in zip(a,b))/len(a)
def unit(a):return [(x/hypot(x,y),y/hypot(x,y)) if x or y else (0.,0.) for x,y in a]
def proj(a,b):return dot(unit(a),b)
def at0(a,b):return fsum(0 if x or y else hypot(i,j) for (x,y),(i,j) in zip(a,b))/len(a)
def step(a,b):return proj(a,b)-at0(a,b)
def oki(u,d):
 x,y=gain(u,d),gain(mul(u,-1),d)
 return ((x-y)/2,-(x+y)/2)
def val(OK,m):return max(m*o-k for o,k in OK)
def F(OK,r):return (val(OK,r)+val(OK,-r))/2
def directly(u,A,r):
 p=(1+r)/2
 vp=max(p*gain(u,d)+(1-p)*gain(mul(u,-1),d) for d in A)
 vm=max((1-p)*gain(u,d)+p*gain(mul(u,-1),d) for d in A)
 return (vp+vm)/2
def full(A,u):return max(gain(u,d) for d in A)
def h(A,z):return max(dot(z,d) for d in A)
# C=0, any fixed scoring order, two full menus with same size and displacement lengths, A0 the common subset.
A0=[U(0),U(1.5),U(-1.5),V(1),V(-1)]
A=A0+[V(.4),V(-.4)]; B=A0+[U(.4),U(-.4)]
u=U(1)
check('same sorted lengths',int(sorted(map(L,A))==sorted(map(L,B))),1)
check('support over 360 normals',max(abs(h(A,[(cos(i*pi/180),sin(i*pi/180))]*30)-h(B,[(cos(i*pi/180),sin(i*pi/180))]*30)) for i in range(360)),0)
for name,M in [('common',A0),('A',A),('B',B)]:
 ok=[oki(u,d) for d in M]
 check(name+' H',full(M,u),.5)
 check(name+' h',h(M,unit(u)),1.5)
 check(name+' optimal index',max(range(len(M)),key=lambda i: gain(u,M[i])),1)
 check(name+' score winner for p=1.5',max(range(len(M)),key=lambda i: gain(U(1.5),M[i])),1)
 check(name+' weak at r=.5',F(ok,.5),.2 if name=='B' else 0)
 check(name+' intermittent at r=.5',F(ok,1)*.5,.25)
 check(name+' direct noisy',directly(u,[U(1),U(-1),U(0)],.5),.5)
 print('curve',name,[round(F(ok,r/10),4) for r in range(11)])
 check(name+' entire curve formula max residual on 101 points',max(abs(directly(u,M,i/100)-max(i/100-.5,.4*i/100 if name=='B' else 0)) for i in range(101)),0)
# sign-odd cost, derivative, bounds, posterior channel. One case includes zero frames.
def randpath(n):return [(rng.uniform(-2,2),rng.uniform(-2,2)) if rng.random()>.09 else (0.,0.) for _ in range(n)]
def prob(m,v):return ((1+m)/2,(1-m)/2)
run=[0.]*10
for i in range(450):
 u=randpath(30); A=[U(0)]+[mul(randpath(30),rng.uniform(.01,1.8)) for _ in range(6)]; A.append(mul(u,rng.uniform(.3,1.7)))
 ok=[oki(u,d) for d in A]
 r=rng.uniform(.001,.999)
 def squared(u,d):
  return fsum(min(hypot(i,j)**2/(2*hypot(x,y)),2*hypot(i,j)) if x or y else 2*hypot(i,j) for (x,y),(i,j) in zip(u,d))/30
 for d,(o,k) in zip(A,ok):
  g=proj(u,d);D=gain(u,d);s=step(u,d)
  run[0]=max(run[0],D-g,g-D-squared(u,d))
  run[1]=max(run[1],-k,abs(D-(o-k)),abs(o)+k-L(d))
  run[2]=max(run[2],D-s,s-g)
  run[3]=max(run[3],r*abs(o)-k-(r*abs(g)-at0(u,d)))
 run[4]=max(run[4],abs(directly(u,A,r)-F(ok,r)))
 run[5]=max(run[5],F(ok,r)-r*F(ok,1))
 a=rng.uniform(0,r);b=rng.uniform(r,1)
 fval=((b-r)*F(ok,a)+(r-a)*F(ok,b))/(b-a)
 run[6]=max(run[6],F(ok,r)-fval,fval-r*F(ok,1))
 q=rng.uniform(r/2,1-r/2)
 post=[(q,r/(2*q)),(1-q,-r/(2*(1-q)))]
 run[7]=max(run[7],abs(sum(w*m for w,m in post)),abs(sum(w*abs(m) for w,m in post)-r),sum(w*val(ok,m) for w,m in post)-r*F(ok,1))
 M=A[:4]
 rad=max(min(L(add(d,mul(x,-1))) for x in M) for d in A)
 run[8]=max(run[8],F(ok,r)-F(ok[:4],r)-rad)
 # Lower certificate for positive directional derivative along a known direction, with zeros treated exactly.
 d=mul(u,.7)
 e=step(u,d)
 c=fsum((a*a+b*b)/(2*hypot(x,y)) if x or y else 0 for (x,y),(a,b) in zip(u,d))/30
 k=min(1,e/(2*c)) if c else 1
 run[9]=max(run[9],k*e-k*k*c-gain(u,mul(d,k)))
for name,v in zip(['two-sided','odd costs','derivative endpoint','signed conditional tangent','direct enumeration','chord','two-level posterior','asymmetric posterior','covering radius','small-step witness'],run):check('450 cases max excess '+name,v,0.)
# projection bounds and actual value of information
check('example high support gap',h([U(-1.5),U(1.5)],U(1)),1.5)
check('actual information gap',full([U(-1.5),U(1.5),U(0)],U(1)),.5)
M=[U(0),U(1)]
check('constant direction support gap',.5*(h(M,unit(U(.1)))+h(M,unit(U(1))))-h(M,U(1)),0)
check('variable size, information gap',.5*sum(full(M,U(t)) for t in [.1,1])-max(.5*sum(gain(U(t),d) for t in [.1,1]) for d in M),.4)
u=U(1)
for z in [-1,.25,1,1.5,3]:
 d=U(z);print('one signed ray to',z,'derivative',step(u,d),'endpoint',gain(u,d),'half',gain(u,mul(d,.5)))
check('zero atom mean direction .4 corrected derivative',.6*step(U(0),U(1))+.4*step(U(1),U(1)),-.2)
check('parallel binary small-b gain (b=.01, optimal x=1)',.505*gain(U(1),U(1))+.495*gain(U(-1),U(1)),.01)
check('ungated unweighted direction alignment',.5*(proj(U(3),U(1))+proj(U(-3),U(1))),0)
check('ungated size-weighted gain',.5*(gain(U(3),U(2))+gain(U(-3),U(1))),.5)
# two-fold support difference Jensen projection at the right anchor.
print('RESULT: PASS')