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
for L in (29,30,31):
 rng=np.random.default_rng(2500)
 N=15
 R=31*L
 acts=[dict(Y=rng.normal(size=(32+R,30,2)),kind=np.array([0]+[1]*31+[2]*R)) for i in range(N)]
 baseb=rng.normal(size=(5,5,N,30,2))
 G=dict(acts=acts,donor=np.roll(np.arange(N),1),base_of=lambda k:np.stack([baseb[a,b,k] for a in range(5) for b in range(5)]),R_of={Z.model_key(a,g):rng.normal(size=(N,30,2)) for a in range(5) for g in range(5)},fold=np.arange(N)%5,a_p=np.repeat(np.arange(5),40),chunk=64,pri_run=np.arange(200))
 start=time.monotonic_ns()
 for i in range(N):m.pass2_window(G,i)
 elapsed=(time.monotonic_ns()-start)/1e9
 print('L',L,'15 paired',elapsed,'per fit',elapsed*3247/N,'dual6',elapsed*3247/N*6,'K1x3',elapsed*3247/N*3)
