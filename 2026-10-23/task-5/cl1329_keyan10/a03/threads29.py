"""Offline WSL synthetic comparison. Never imports a producer or loads study material."""
import os,sys,hashlib,zipfile,io,tempfile,subprocess,json,platform
from types import SimpleNamespace as NS
from pathlib import Path
here=Path(__file__).resolve().parent
old=here.parents[1]/'cl1005_multi_object_autobot_dev/heldout_port/code/v1'
def sha(b):return hashlib.sha256(b).hexdigest()
def prepare(root):
 for name,pin in [('numpy','fc7b73d02efb0e18c000e9ad8b83480dfcd5dfd11065997ed4c6747470ae8915'),('threadpoolctl','43a0b8fd5a2928500110039e43a5eed8480b918967083ea48dc3ab9f13c4a7fb')]:
  f,=Path(sys.argv[1]).glob(name+'-*.whl')
  b=f.read_bytes()
  assert sha(b)==pin,(name,sha(b))
  with zipfile.ZipFile(io.BytesIO(b)) as z:
   assert all(root in (root/k).resolve().parents for k in z.namelist())
   z.extractall(root)
 b=(here/'hp29/bound24_r2.zip').read_bytes()
 assert sha(b)=='78d9ae1b477bcd1f8f5418cf71207983836ad58f56e9e13f1a9660c1310c1fa0'
 with zipfile.ZipFile(io.BytesIO(b)) as z,zipfile.ZipFile(io.BytesIO(z.read('cl1312_hp_origin/code_only.zip'))) as w:
  assert all(root in (root/k).resolve().parents for k in w.namelist())
  w.extractall(root)
 assert all(sha((root/k).read_bytes())==h for k,h in json.loads((root/'files.json').read_bytes()).items())
 tab=json.loads((old/'ho_tables.json').read_bytes())['CODE_R3']
 for n in ['actions.py','ho_core.py','cl1005_core.py','cl259_core.py','cl243_core.py','cl244_core.py','cl240_core.py','load_heldout.py','cl162/features_v1.py']:
  v=sha((root/n).read_bytes())
  assert v==(sha((old/n).read_bytes()) if (old/n).exists() else tab[n])
  print('source',n,v)
def run(root,threads):
 import numpy as np,threadpoolctl
 import cl1005_core as M,cl259_core as K9,cl240_core as C,ho_core as W,actions as ACT,cl244_core as Q
 from cl162 import features_v1 as FV
 from cl1307_hp_heldout.sources import context
 from cl1306_keyan10.auto.core import policy as P,pair
 p,=[x for x in threadpoolctl.threadpool_info() if x['user_api']=='blas']
 assert p['num_threads']==threads
 print(platform.python_version(),np.__version__,p['version'],p['architecture'],threads,sha(Path(p['filepath']).read_bytes()),sha(Path(np._core._multiarray_umath.__file__).read_bytes()),flush=True)
 R=np.random.default_rng(291219)
 n=4817
 count=4081
 idx=np.sort(R.choice(n,count,replace=False))
 L=np.zeros(n,int)
 L[idx]=53
 extra=3139908-15*n-14*L.sum()
 L[idx[:(extra+13)//14]]+=1
 N=L+14
 N[np.flatnonzero(L==0)[0]]-=(14-extra%14)%14
 speed=R.uniform(0,20,n)
 m=NS(ACT=ACT,K9=K9,C=C,M=M,W=W,FV=FV)
 templates={}
 def template(l,nw,t):
  if (l,nw,t) in templates:return templates[l,nw,t]
  nr=1+min(nw,14)+14*l
  traj=R.normal(size=(nr,6,60,5)).astype('f4')
  prob=R.uniform(size=(nr,6)).astype('f4')
  top=prob.argmax(1).astype('i2')
  for u in (traj,prob,top):u.flags.writeable=False
  Y,_=C.top1_xy(traj,prob)
  a=pair.Heads(dict(traj=traj,top1=top))
  assert Y.tobytes()==a[...].tobytes()
  kind=np.r_[0,np.ones(min(nw,14),int),np.full(14*l,2)]
  ss=Q.s0_summary(traj[0],prob[0])
  if l:
   s=R.normal(size=(15+l,21,39)).astype('f4')
   s[:,-1,:2]=0
   s[:,-1,0]=np.arange(len(s))
   cache=dict(s0_obj_trajs=s[:15],cand_obj_trajs=s[15:],s0_obj_trajs_mask=np.ones((15,21),bool),cand_obj_trajs_mask=np.ones((l,21),bool))
   meta=dict(slot_ids=[str(j) for j in range(15)],cand_ids=['c%04d'%j for j in range(l)],L_w=l,N_w=nw)
   cols=[FV.X_O_NAMES.index('ctx_'+j) for j in FV.CTX_NAMES]
   x=FV.window_features(dict(cache,**meta))['x_o'][0,cols]
   ctx=context(m,meta,cache)
   assert x.tobytes()==ctx.tobytes()
  else:x=ctx=None
  templates[l,nw,t]=Y,a,kind,ss,x,ctx
  return templates[l,nw,t]
 menus=[];ws=[];hx=[];ys=[];sums=[];ms=[]
 for i,(l,nw) in enumerate(zip(L,N)):
  Y,a,kind,ss,x,ctx=template(int(l),int(nw),i%9)
  menus.append((a,ss));ys.append(Y[0]);sums.append(ss);ms.append(Y)
  ws.append(NS(kind=kind,L=int(l),ctx18=ctx,meta={'N_w':int(nw)}))
  if l:hx.append(x)
 assert sum(len(v.kind) for v in ws)==3139908
 f=np.column_stack([np.stack(hx),N.astype(float)[idx]/100.,L.astype(float)[idx]/100.,speed[idx],np.stack(sums)[idx]])
 y=np.stack(ys)
 A={}
 for k in (3,10):
  A.update({f'cmed.p{k}_cuts':np.linspace(0,20,k+1)[1:-1],f'cmed.p{k}_median':R.normal(size=(k,30,2)),f'cmed.p{k}_occupied':np.ones(k,'i1')})
 for arm in ('s','n6'):
  for name,u in dict(beta=R.normal(size=(36,60))*.02,keep=np.ones(36,'i1'),mu=R.normal(size=36),safe_sd=R.uniform(.5,3,36),ybar=R.normal(size=60),tau=np.array([0.])).items():A[arm+'.'+name]=u
 A.update({'n6.V':R.normal(size=(10,30,2)), 'n6.b_mm':np.ones(10)*10,'n6.kappa':np.array([.2]),'n6.layer_occupied':np.ones(10,'i1'),'s.lam':np.array([1.])})
 assert set(A)==set(P.DECISION)
 def dump(tag,F,a,r,d,gate,step):
  Z=(F-a['s.mu'])/a['s.safe_sd']
  Z[:,a['s.keep']==0]=0
  def layout(v):return (v.shape,v.strides,v.dtype.str)
  print(tag,threads,len(ws),len(idx),len(templates),layout(F),layout(Z),layout(a['s.beta']),layout(r),flush=True)
  picks=np.stack([d.sel[i][0] for i in idx])
  gains=np.stack([d.sel[i][1] for i in idx])
  acts=np.array([[(k,i) in d.rows for k in P.KS] for i in idx])
  keys=np.array([[repr(d.keys.get((k,i))) for k in P.KS] for i in idx],dtype='S160')
  np.savez(root/(tag+str(threads)+'.npz'),F=F,Z=Z,beta=a['s.beta'],matmul=Z@a['s.beta'],ridge=r,prior=np.stack([d.prior[i] for i in idx]),picks=picks,gains=gains,acts=acts,keys=keys,N6_gate=gate,N6_output=d.baseline-np.where(gate[:,None,None],step,0.))
 corr,b,_,_=ACT.cmed(A,speed)
 rr=ACT.ridge(A,'s',f)
 d=W.Decision(y,y-corr,rr,A['s.lam'][0],A['s.tau'][0],idx)
 for i in idx:
  sw=ws[i].kind==C.A_REP
  d.select(i,ms[i],sw,np.flatnonzero(sw),int(L[i]))
 field=np.full_like(y,np.nan);field[idx]=ACT.ridge(A,'n6',f)
 V=A['n6.V'][b];ip=K9.n6_inner(field,V)
 valid=(A['n6.layer_occupied'][b]!=0)&np.isfinite(ip)&(ip!=0)&(L>0)
 step,score,ok=K9.n6_corr(np.where(valid,ip,0.),V,A['n6.b_mm'][b],valid,A['n6.kappa'][0])
 dump('historical',f,A,rr,d,ok&(score>A['n6.tau'][0]),step)
 B={k:np.array(v,order='C',copy=True) for k,v in A.items()}
 for v in B.values():v.flags.writeable=False
 cap={}
 def capture(a,arm,f):
  r=ACT.ridge(a,arm,f)
  if arm=='s':cap.update(f=f,r=r)
  return r
 m.ACT=NS(cmed=ACT.cmed,ridge=capture)
 hp=P.policy(m,B,ws,menus,speed)
 dump('a03',cap['f'],B,cap['r'],hp['d'],hp['on'],hp['step'])
def compare(root):
 import numpy as np
 for a,b in [('historical1','a031'),('historical4','a034'),('historical1','historical4'),('a031','a034'),('historical4','a031')]:
  with np.load(root/(a+'.npz')) as A,np.load(root/(b+'.npz')) as B:
   print(a,b)
   for k in A.files:
    x,y=A[k],B[k]
    assert x.shape==y.shape and x.dtype==y.dtype
    q=(x.view('V'+str(x.itemsize))!=y.view('V'+str(x.itemsize)))
    print(k,int(q.sum()),x.size,float(np.max(np.abs(x-y))) if x.dtype.kind=='f' else '-')
if __name__=='__main__':
 assert sys.flags.isolated and sys.dont_write_bytecode
 if len(sys.argv)>2:
  root=Path(sys.argv[1]);sys.path.insert(0,str(root));run(root,int(sys.argv[2]))
 else:
  with tempfile.TemporaryDirectory(prefix='hp07_synthetic_') as d:
   root=Path(d);prepare(root);sys.stdout.flush()
   for t in ('1','4'):
    env=dict(os.environ,OMP_NUM_THREADS=t,MKL_NUM_THREADS=t,OPENBLAS_NUM_THREADS=t,CUDA_VISIBLE_DEVICES='')
    subprocess.run([sys.executable,'-IB',__file__,d,t],env=env,check=True)
   sys.path.insert(0,d); compare(root)
