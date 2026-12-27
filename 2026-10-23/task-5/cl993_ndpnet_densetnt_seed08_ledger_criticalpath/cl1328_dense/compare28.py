from pathlib import Path
import ast,time,sys,hashlib,json
import numpy as np
from types import SimpleNamespace as NS
base=Path("cl1324_keyan10/dense/numeric_a02_r2")
pins=json.loads((base/'FILES.json').read_bytes())
def take(n,names,**env):
 f=next(base.rglob('cl%d_core.py'%n))
 assert hashlib.sha256(f.read_bytes()).hexdigest()==pins[f.relative_to(base).as_posix()]
 tree=ast.parse(f.read_text())
 funcs=[node for node in tree.body if isinstance(node,ast.FunctionDef) and node.name in names.split()]
 assert len(funcs)==len(names.split())
 env.update(np=np)
 exec(compile(ast.Module(body=funcs,type_ignores=[]),str(f),'exec'),env)
 return NS(**env)
C=take(240,'ade_mm gains',SCORE_FRAMES=30,A_S0=0,A_REP=2)
P=take(243,'dhat best_first',C=C)
Z=take(245,'model_key')
K9=take(259,'prior_stack pick_dhat window_realized',C=C,P=P,LAM8=(.1,.2,.3,.5,.7,1.,1.5,2.))
m=take(298,'score_menu realize_menu pass2_window',C=C,Z=Z,K9=K9,N_FOLDS=5)
print(sys.version,np.__version__)
p=Path(__file__).with_name("cl240_core.py")
assert hashlib.sha256(p.read_bytes()).hexdigest()=='a25b29d79bafd739f14fecf23974c504f384eea3694ab2894ba1aea423583645'
ns=dict(np=np,SCORE_FRAMES=30)
tree=ast.parse(p.read_text())
exec(compile(ast.Module(body=[s for s in tree.body if getattr(s,'name','')=='ade_mm'],type_ignores=[]),str(p),'exec'),ns)
old=C.ade_mm
new=ns['ade_mm']
for L in (29,30,31):
 rng=np.random.default_rng(2500)
 N=15
 R=31*L
 acts=[dict(Y=rng.normal(size=(32+R,30,2)),kind=np.array([0]+[1]*31+[2]*R)) for i in range(N)]
 baseb=rng.normal(size=(5,5,N,30,2))
 G=dict(acts=acts,donor=np.roll(np.arange(N),1),base_of=lambda k:np.stack([baseb[a,b,k] for a in range(5) for b in range(5)]),R_of={Z.model_key(a,g):rng.normal(size=(N,30,2)) for a in range(5) for g in range(5)},fold=np.arange(N)%5,a_p=np.repeat(np.arange(5),40),chunk=64,pri_run=np.arange(200))
 elapsed=[0,0]
 for i in range(N):
  out=[None,None]
  for j in ((0,1) if i%2==0 else (1,0)):
   C.gains.__globals__['ade_mm']=(old,new)[j]
   t=time.monotonic_ns()
   out[j]=m.pass2_window(G,i)
   elapsed[j]+=time.monotonic_ns()-t
  for aa,bb in zip(out[0][1:],out[1][1:]):
   for a,b in zip(aa,bb):assert a.dtype==b.dtype and a.shape==b.shape and a.tobytes()==b.tobytes()
 print('paired',L,elapsed,'seconds/fit',[x*3247/N/1e9 for x in elapsed], 'output byte equal')
 dig=hashlib.sha256()
 counts={}
 def audit(Y,y):
  a=old(Y,y)
  b=new(Y,y)
  assert a.tobytes()==b.tobytes() and a.shape==b.shape and a.dtype==b.dtype
  assert Y.flags.c_contiguous and y.flags.c_contiguous and Y.dtype==y.dtype==np.float64
  counts[len(y)]=counts.get(len(y),0)+a.size
  dig.update(a.tobytes())
  return b
 C.gains.__globals__['ade_mm']=audit
 for i in range(N):m.pass2_window(G,i)
 print('ADE equal by size',counts,dig.hexdigest())
