"""Synthetic acceptance only. Private working directory under the original CPU environment. No installed package changes."""
from pathlib import Path
import sys,os,hashlib,types,ast,contextlib,json,math,traceback
from fractions import Fraction as Q
from types import SimpleNamespace as NS
import numpy as np
home=Path(__file__).resolve().parent
os.chdir(home);sys.path.insert(0,str(home))
sys.argv[1:]=[str(home)]
import probe_training_gap_smooth as pr
tj,pl=pr.tj,pr.plane
import candidate as ct
def H(f):return hashlib.sha256(Path(f).read_bytes()).hexdigest()
assert [H(f.__file__) for f in (tj,pl,pr.original)]==[pr.__doc__.split(n)[1].lstrip().split()[0] for n in ('training_j.py','plane_29d.py','weights_i.py')]
assert pl.LIMIT==Q(1,1000)
print('checker, expectations, candidate',H(__file__),H('expect.txt'),H(ct.__file__),flush=True)
def same(a,b):
 return all(set(getattr(a,k))==set(getattr(b,k)) and all(getattr(a,k)[n].tobytes()==getattr(b,k)[n].tobytes() for n in getattr(a,k)) for k in ('weights','pred','fine','alt'))
u=np.zeros((1,30,2));u[0,:10,0]=1.;u[0,10:,0]=2.
x=np.zeros_like(u);x[:,:,0]=1
v=np.zeros_like(u);s=np.array([0]);mask=np.array([True]);cols=tj.split(x,v,v,v,v)
def submit(z):
 W={n:np.zeros((2,3+len(t))) for n,t,_ in tj.ARMS}
 for w in W.values():w[0,0]=z
 return ct._decide(u,cols,s,mask,W,2)['B']
def A():
 a,b=tj.bind(u,x,v,v,v,v,s,mask),ct.bind(u,x,v,v,v,v,s,mask)
 m=submit(2.);r=submit(1.9)
 print('A exact, returned, wrong',m.within,b.weights["B"][0,0],not b.unresolved,r.within,same(a,b))
 assert same(a,b) and m.within and not b.unresolved and not r.within and r.better_proved
def B(seed,n,scale):
 world=pr.world(n,np.random.default_rng(seed),corr=.5,scale=scale)
 a=tj.bind(*world)
 previous=ct.isqrt; taken=[]
 def repair(x):
  taken.append(1)
  return previous(x)
 ct.isqrt=repair
 try:b=ct.bind(*world)
 finally:ct.isqrt=previous
 print('unit integer repairs',seed,len(taken),flush=True)
 old=[arm for arm,z in a.audit[2].items() if not z.within]
 spans=lambda t:[max(float(h.gap_bounds[1]) for h in t.audit[k].values()) for k in (2,3)]
 print('B',seed,'original2',old,'original23',a.unresolved,spans(a),'patched23',b.unresolved,spans(b),'identical',same(a,b),flush=True)
 assert old and not b.unresolved and same(a,b)
def C():
 a=submit(1.9)
 assert a.upper-Q(1,3)>pl.LIMIT and not a.within
 limit=pl.LIMIT
 try:
  pl.LIMIT=Q(1)
  b=submit(1.9)
  print('C wrong true excess',float(a.upper-Q(1,3)),'threshold .001 then 1',a.within,b.within)
  assert b.within
 finally:pl.LIMIT=limit
def D():
 rng=np.random.default_rng(20270101);count=0;miss=0
 for j in range(60):
  n=2+(j%3)
  y,c,g,h,d,q,sp,m=pr.world(n,rng,act=.78,scale=(2.,50.,900.)[j%3])
  if j%6==0:g=c.copy()
  sp[:]=0;m[:]=True
  cs=ct.split(c,g,h,d,q)
  W={n:rng.uniform(.01,2.,size=(2,3+len(t))) for n,t,_ in tj.ARMS}
  ans=ct._decide(y,cs,sp,m,W,2)
  for name,ts,_ in ct.ARMS:
   X=np.stack([cs[k] for k in ('x','y','n')+ts],axis=-1)
   w=W[name][0]; opt=pr.polish(y,X,w)
   f=lambda z:np.linalg.norm(y-np.einsum('ntdk,k->ntd',X,z),axis=-1).mean()
   lower=ans[name].lower
   if lower>ans[name].upper or float(lower)>f(w)+1e-10 or float(lower)>f(opt)+1e-6:miss+=1
   count+=1
 print('D weight checks',count,'violations',miss,flush=True)
 assert count==300 and miss==0
 # A deliberately broken version drops the direction cap as well as its checks.
 # With y=(3,4), X=(-3,-4), w>=0, optimum=5. z=(3,4) has allowed sign but gives 25.
 y=np.tile([3.,4.],(1,30,1)); c=-y
 b=pl.block(y,(('x',False,c),),(1,))
 uncapped=tuple(Q(float(a)) for a in y.ravel())
 lo=pl._witness_inner(b,b.y,uncapped)
 assert not pl._unit(b,uncapped) and pl._witness_inner(b,b.columns[0],uncapped)<=0 and lo>5+1e-6
 print('D no-cap control rejected',float(lo),'vs 5')

def E():
 # Execute the actual failure helpers; no production modules, data or launch.
 env=dict(json=json,TAGS=('06','07','08'),ReleaseRefused=type('ReleaseRefused',(Exception,),{}))
 for f,n in [('common.py','mechanism_exception'),('packet_fields_j.py','_check_training_gap'),('entry.py','_holder_failure')]:
  s=next(z for z in ast.parse(Path(f).read_text()).body if isinstance(z,ast.FunctionDef) and z.name==n)
  exec(compile(ast.Module(body=[s],type_ignores=[]),f,'exec'),env)
 v=submit(1.9);w=NS(prior_gap=(Q(1),Q(2)),gap_bounds=(Q(1,200),Q(1,100)),better_proved=False)
 test=NS(unresolved=[(0,4,2,'B'),(2,1,3,'V')],traces={(0,4):NS(audit={2:{'B':v}}),(2,1):NS(audit={3:{'V':w}})})
 with open("private.err","x") as f,contextlib.redirect_stderr(f):
  try:env['_check_training_gap'](test)
  except ValueError as exc:env['_holder_failure'](exc)
  else:raise AssertionError()
 obj=json.loads(Path('private.err').read_text().splitlines()[-1])
 r=obj['issues']
 assert [(z['seed'],z['fold'],z['groups'],z['arm'],z['reason']) for z in r]==[(20261006,4,2,'B','improvable'),(20261008,1,3,'V','unproved')]
 for z,t in zip(r,[v,w]):
  for k,b in zip(['before_mm','after_mm'],[t.prior_gap,t.gap_bounds]):assert z[k][0]<=b[0]<=b[1]<=z[k][1]
 assert Path('private.err').stat().st_mode & 0o077==0
 print('E both reason codes and private stderr checked',H('private.err'))
tasks=[('A',A),('C',C),('E',E)]+[(str(i),lambda i=i,n=n,s=s:B(i,n,s)) for i,n,s in [(24,320,6400),(27,640,3200),(100,640,3200),(103,640,3200),(212,640,1600)]]+[('D',D)]
errors=[]
for name,fun in tasks:
 try:fun()
 except Exception as e:
  errors.append(name);traceback.print_exc()
 print('checked',name,'failed',errors,flush=True)
if errors:raise SystemExit(1)
