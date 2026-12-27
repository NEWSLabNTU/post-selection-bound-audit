"""Finite witnesses for the paper only. Python stdlib. No reading of records."""
import sys,itertools,math,random
from statistics import mean
from collections import defaultdict
from math import hypot,sqrt
print('python',sys.version)
print('30 equal frames, coordinates in mm, no intercept, two axis prior slopes plus one displacement slope; exact balanced five-fold repeats.')
def test(k,a,b,t=1e-10):
 print(k,'observed',a,'expected',b,'tolerance',t)
 if abs(a-b)>t: raise AssertionError(k)
S=list(itertools.product((-1,1),repeat=4))
def rows(world):
 # row (x,y,delta_x,donor_x,u_x,u_y). All displacements have zero y-component.
 for x,r,s,t in S:
  y=r if world=='prior_function' else t
  own,don=x*r,x*s
  residual=own
  if world=='inverse': residual=-own
  elif world=='interaction':residual=t*own
  elif world=='different_scales':
   own=x+0.1*r;don=s+0.1*t
   residual=0.2*r+0.8*s
  yield (x,y,own,don,x+residual,y)
def cond(rows,extra):
 z=defaultdict(set)
 for x,y,d,b,u,v in rows:z[(x,y,d) if extra else (x,y)].add(u)
 return max(map(len,z.values()))
def score(a):
 x,y,d,b,u,v=a
 g=lambda z:hypot(u,v)-hypot(u-z,v)
 l=lambda z:hypot(x,y)-hypot(x-z,y)
 return g(d)-g(b),l(d)-l(b),(g(d) if l(d)>0 else 0)-(g(b) if l(b)>0 else 0)
def fit(tr,j,norm=False):
 xx=yy=xz=zz=xu=zu=yv=0.
 for row in tr:
  x,y,d,b,u,v=row
  z=row[j] if j else 0.
  w=1/(x*x+y*y+z*z) if norm else 1
  xx+=w*x*x;yy+=w*y*y;xz+=w*x*z;zz+=w*z*z;xu+=w*x*u;zu+=w*z*u;yv+=w*y*v
 beta=(zu-xz*xu/xx)/(zz-xz*xz/xx) if j else 0.
 return ((xu-xz*beta)/xx,yv/yy,beta)
def run(A,j,norm):
 fits=[];err=[]
 for a in range(5):
  tr=[row for b in range(5) if b!=a for row in A]
  k,l,z=fit(tr,j,norm)
  fits.append(z)
  for row in A:
   x,y,d,b,u,v=row
   err.append(hypot(u-k*x-z*(row[j] if j else 0),v-l*y))
 return mean(fits),mean(err)
def signature(row):
 x,y,d,b,u,v=row
 return (x*x,y*y,x*d,x*b,d*d,b*b,d*b,x*u,y*v,d*u,b*u,u*u+v*v)+score(row)
for w in ['prior_function','fresh','inverse','interaction','different_scales']:
 A=list(rows(w))
 print('world',w,'maximum possible u_x count given p, given p+d jointly',cond(A,False),cond(A,True))
 print('own - donor true ungated, score gap, true zero-threshold value',list(map(mean,zip(*map(score,A)))))
 for n in [False,True]:
  bb,base=run(A,None,n);bd,d=run(A,2,n);bb,b=run(A,3,n)
  print('divide-by-combined-norm',n,'beta d,b,d-b',bd,bb,bd-bb,'ADE gains own,donor,diff',base-d,base-b,b-d)
 if w!='different_scales':
  expected={'prior_function':(1,0,1),'fresh':(1,0,1),'inverse':(-1,0,1),'interaction':(0,0,0)}[w]
  test('slopes and ADE delta',max(abs(a-c) for a,c in zip([bd,bb,b-d],expected)),0)
 else:
  bd,d=run(A,2,False);bb,b=run(A,3,False)
  test('two slopes and own ADE minus donor ADE gain',max(abs(a-c) for a,c in zip([bd,bb,b-d],[2,.8/1.01,-.6])),0)
A=list(rows('prior_function'));B=list(rows('fresh'))
test('identical labelled row Gram, score and gain summaries for the two worlds',sum(signature(x)!=signature(y) for x,y in zip(A,B)),0)
test('ungated d-b',mean(score(x)[0] for x in A),(sqrt(10)-sqrt(2))/4)
test('actual equal threshold d-b',mean(score(x)[2] for x in A),(sqrt(5)-1)/4)
# Reduced analytic OLS for both worlds. Sign-rotate x, leave y exact. Response after rotation is 1+r.
# One independent row per scene. Fixed synthetic prior and two menus. Sample rows together, retaining folds.
# 5 folds x 16 scenes, identical 30 frames and equal means across identical replicas; ties never use a gate.
seed=20261226
rng=random.Random(seed)
cells=list(itertools.product(range(5),(-1,1),(-1,1)))
def stats(counts):
 beta=[];g=0;gb=0
 for a in range(5):
  ns=[0,0];q=[0,0];active=set()
  for (k,r,s),n in zip(cells,counts):
   if a==k or n==0:continue
   t=int(s>0);ns[t]+=n;q[t]+=n*r;active.add(r)
  if min(ns)==0 or len(active)!=2:return None
  cm=[q[j]/ns[j] for j in (0,1)]
  beta.append((cm[1]-cm[0])/2)
  mu=sum(q)/sum(ns)
  for (k,r,s),n in zip(cells,counts):
   if a==k:
    g+=n*abs(r-mu)
    gb+=n*abs(r-cm[int(s>0)])
 return (1.,1.-mean(beta),g/sum(counts),gb/sum(counts))
print('synthetic bootstrap row counts 80 seed',seed,'20000 draws, coefficient trained in four folds, average five slopes, ADE test scene-weighted. Both worlds use exactly same draws.')
print('stat: beta own, beta own minus borrowed, own ADE gain, gain difference',stats([4]*20))
boots=[]
for _ in range(20000):
 cnt=[0]*20
 for k in range(80):cnt[rng.randrange(20)]+=1
 z=stats(cnt)
 if z is not None:boots.append(z)
def quant(x,p):
 z=sorted(x);f=p*(len(x)-1);i=int(f)
 return z[i]+(f-i)*(z[i+1]-z[i])
print('valid rows of 20000',len(boots))
for j,x in enumerate(zip(*boots)):print('paired synthetic band',j,quant(x,.025),quant(x,.975))
print('Gram vs ADE: two 30-frame examples, p=(.5,0),d=(1,0),b=(-1,0),u=(1.5,z).')
for Z in [[1.]*30,[0.,sqrt(2)]*15]:
 print('z second moment, ADE gain',mean(z*z for z in Z),mean(hypot(1,z)-abs(z) for z in Z))
# Toy change of a single held-out label. The only feature used is an excluded-fold mean.
print('leak test held-out a=0 changes, others same. given row fold b=1')
for value in [0,4]:
 y=[value,0,0,0,0]
 print('a label, feature excluding b alone, excluding a and b',value,mean(y[:1]+y[2:]),mean(y[2:]))
