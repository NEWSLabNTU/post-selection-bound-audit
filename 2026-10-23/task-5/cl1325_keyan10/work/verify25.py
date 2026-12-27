from base25 import *
from types import SimpleNamespace as NS
import importlib.util,random,os,pickle,copy,time
def load(n,p):
 spec=importlib.util.spec_from_file_location(n,p)
 obj=importlib.util.module_from_spec(spec);sys.modules[n]=obj
 spec.loader.exec_module(obj)
 return obj
C=Y/'dense'
v=load('closed25',C/'closed_k6_25.py')
def extract(f,n):
 s=t(f)
 return ast.get_source_segment(s,next(k for k in ast.parse(s).body if getattr(k,'name','')==n))
assert extract(g(8),'quote')==extract(C/'closed_k6_25.py','quote')
def budget(i,g):
 return dict(init_seconds=i/1e9,group_seconds=g/1e9,first_seconds=(i+g)/1e9,estimate_seconds=v.quote(i,g))
def reject(fn,*a):
 try:fn(*a)
 except ValueError:return
 raise AssertionError('missing rejection')
for k in [-1,0,1]:
 b=budget(60*10**9,1240*10**9+k)
 print('budget ns',k,b)
 assert b['estimate_seconds']==172800+(k>0)
 if k<=0:v.check_budget(b,b['first_seconds'])
 else:reject(v.check_budget,b,b['first_seconds'])
for i in [1,60*10**9,615419642186,89502356977331]:
 limit=(165600*2*10**9-2*i)//267
 for g0 in (1,limit):
  b=budget(i,g0);v.check_budget(b,b['first_seconds'])
  reject(v.check_budget,dict(b,estimate_seconds=b['estimate_seconds']-1),b['first_seconds'])
  reject(v.check_budget,b,b['first_seconds']+1e-9)
  reject(v.check_budget,dict(b,init_seconds=True),b['first_seconds'])
 print('max G ns',i,limit)
print('budget PASS',flush=True)
old=g(11);new=C/'k6r3/capture19.py'
assert extract(old,'fit')==extract(new,'fit')
assert extract(old,'scoring').split('    extra=')[0]==extract(new,'scoring').split('    need(not short')[0]
assert extract(old,'scoring').split('    ids=')[1]==extract(new,'scoring').split('    ids=')[1]
assert h(gp:=g(12))=='23fa02647aa2c3fc865d7d3c90c65d8f9f347d82ad8f598907323a9829b4b455'
os.environ['CUDA_VISIBLE_DEVICES']=''
import numpy as np, torch
from numpy.random import default_rng
print(sys.version,torch.__version__,np.__version__)
p=load('policies',gp);n=load('capture25',new)
rng=default_rng(225)
def state():
 return (pickle.dumps(random.getstate()),pickle.dumps(np.random.get_state()),torch.random.get_rng_state().numpy().tobytes())
def controls():
 ids=[];counts=[0]*5
 for i in range(500):
  w=f'pc{i}'
  f=int(hashlib.sha256(('womd-fold-v1|'+w).encode()).hexdigest(),16)%5
  if counts[f]<3:ids.append((w,f));counts[f]+=1
 assert min(counts)==3
 scenes=[];history=[]
 for i,(w,f) in enumerate(ids):
  l=1+(i%2) if i<13 else 0
  k=31;slots=list(range(32));outside=list(range(90,90+l))
  acts=[('S0',-1,-1)]+[('D',u,-1) for u in slots[1:]]+[('R',u,j) for u in slots[1:] for j in range(l)]+[('O',u,-1) for u in slots[1:]]
  ade=rng.uniform(10,50,len(acts));ade[0]=30
  x=ade[32:32+31*l];best=list(map(int,divmod(int(x.argmin()),l))) if l and x.min()<30 else None
  if best:best[0]+=1
  act=acts[32] if i%2 and l else None
  scenes.append({'id':w,'fold':f,'outside':outside,'slots':slots,'actions':acts,'action_ade':ade,'winner':best,'F0-29':dict(S_action=act,C_eval=0.,S=float(bool(act)),N6=float(bool(l)))})
  history.append(dict(cand_ids=outside,slot_ids=slots,s0_obj_trajs=rng.normal(size=(32,21,36)),s0_obj_trajs_mask=np.ones((32,21),bool),cand_obj_trajs=rng.normal(size=(l,21,36)),cand_obj_trajs_mask=np.ones((l,21),bool)))
 N=len(scenes); ss=np.array([bool(s['F0-29']['S_action']) for s in scenes])
 def fit(*a):return NS(s_choice=np.where(ss,0,-1),acted={'S|F0':ss},baseline=np.zeros(N),totals={'S|F0':ss.astype(float),'N6|F0':np.array([float(bool(s['outside'])) for s in scenes])})
 args=(scenes,[None]*N,[None]*N,rng.normal(size=N),rng.normal(size=(N,29)),fit,history)
 # Only synthetic local call-count and control parity. Reduced update schedule, all three real learned paths.
 config=p.core.Config
 p.core.Config=lambda:config(budgets=(1,2,3),threads=1,batch=32,rank_windows=3,rank_pairs=5)
 for seed in p.core.SYSTEMS:
  before=state();a=p.run(*copy.deepcopy(args),seed=seed);z=state()
  assert before==z
  b=n.retained_controls(p,*copy.deepcopy(args),seed)
  assert before==state()
  for key in ('K1','K2','K7','seed','n','n_eligible'):assert a[key]==b[key]
  assert set(a['first'])-set(b['first'])=={'P_del','G_direct','G_rank','G_direct_forced'}
  assert all(a['first'][k]==v for k,v in b['first'].items())
  fits=[a['first'][k]['fits'] for k in p.core.LEARNED];assert fits==[25]*3
  print('controls',seed,fits,'CPU RNG restored; H_cv/K1/K2/K7 match; synthetic stub round-two returns',flush=True)
 bad=copy.deepcopy(args);bad[0][1]['F0-29']['S_action']=None;reject(n.retained_controls,p,*bad,20261006)
 bad=copy.deepcopy(args);bad[0][3]['winner']=[99,9];reject(n.retained_controls,p,*bad,20261006)
 print('K1 / K7 mutants rejected')
controls()
print('PASS synthetic only. Does not estimate whole-group duration or certify K6.')
