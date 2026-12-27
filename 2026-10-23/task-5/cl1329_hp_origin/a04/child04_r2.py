"""Synthetic fork/strict reproduction. No files outside code, local wheels, ephemeral synthetic directory."""
from pathlib import Path
import sys,os,tempfile,subprocess
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base))
import synthetic04 as T
def child(root):
 import numpy as np,actions as ACT,threadpoolctl
 from cl1306_keyan10.auto.core import runner,split29
 from cl1307_keyan10.hp.workers import Workers
 from cl1306_keyan10.auto.core import policy as P
 mod=P.policy
 pid=os.getpid()
 def trial(m,a,ws,menus,speed):
  # Historical 4-thread reference generated independently, using the same synthetic seed.
  info,=threadpoolctl.threadpool_info()
  assert info['num_threads']==1 and os.getpid()==pid
  with np.load(root/'historical4.npz') as z:expected={k:z[k] for k in z.files}
  orig=m.ACT.ridge
  def measured(a,arm,F):
   assert scoped.get()==4
   calls.append(arm)
   if arm=='s':
    Z=(F-a['s.mu'])/a['s.safe_sd']
    Z[:,a['s.keep']==0]=0
    mat=Z@a['s.beta']
    assert mat.tobytes()==expected['matmul'].tobytes()
    print('in_scope_matmul_same',True,flush=True)
   return orig(a,arm,F)
  from types import SimpleNamespace
  from cl1306_keyan10.auto.core.bounds import SEEDS
  site=SimpleNamespace(parent_pid=os.getppid(),child_pid=pid,seed=SEEDS[0],active=False,fd=os.open(root,os.O_DIRECTORY))
  m.ACT.ridge=measured
  scoped=runner.scoped(site,m)
  m.ACT.ridge=orig
  calls=[]
  def exercise(fn):
   p=mod(m,a,ws,menus,speed,fn)
   assert scoped.get()==1
   idx=np.flatnonzero([w.L for w in ws])
   picks=np.stack([p['d'].sel[i][0] for i in idx])
   gains=np.stack([p['d'].sel[i][1] for i in idx])
   assert np.array_equal(picks,expected['picks'])
   assert np.array_equal(p['on'],expected['N6_gate'])
   keys=np.array([[repr(p['d'].keys.get((k,i))) for k in P.KS] for i in idx],dtype='S160')
   assert np.array_equal(keys,expected['keys'])
   changed=np.flatnonzero(np.any(expected['gains'].view('u8')!=gains.view('u8'),axis=1))
   failed=[]
   for j,i in enumerate(idx):
    w=ws[i];h=P.choices(p,i)
    z=dict(picks=expected['picks'][j],predicted_gain_mm=expected['gains'][j],n6_acted=bool(expected['N6_gate'][i]),s_rows=h['rows'][1],final={'N6':expected['N6_output'][i]})
    for k in P.KS:
     rows=h['rows'][k]
     z['acted_'+str(k)]=bool(rows)
     # Synthetic combination placeholders. No model call or historical claim.
     t=np.asarray(menus[i][0][rows[0]],np.float64) if rows else np.full((30,2),np.nan)
     z['action_top1_'+str(k)]=t
     v=p['d'].baseline[i]
     z['output_'+str(k)]=m.W.shifted(v,p['d'].native[i],t) if rows else v
     z['final']['S' if k==1 else k]=z['output_'+str(k)]
    w.hist=z
    diag=[]
    try:split29.strict(m,P,w,i,h,p,diag.append)
    except ValueError:raise
    assert not diag
    if not failed:
     z['predicted_gain_mm']=z['predicted_gain_mm'].copy()
     z['predicted_gain_mm'][0]+=1.
     try:split29.strict(m,P,w,i,h,p,lambda flags: Workers.private_first(site,flags))
     except ValueError:pass
     else:raise AssertionError
     import json
     rec=json.loads((root/'child1.split').read_bytes())
     assert rec['gain']['content'] and rec['gain_numeric']
     z['predicted_gain_mm']=expected['gains'][j]
     failed.append(True)
   assert not changed.size and failed
   return p
  for phase in 'HOU':
   hp=exercise(scoped)
   print(phase,'strict',sum(w.L>0 for w in ws),'restored',scoped.get(),flush=True)
  assert calls==['n6','s']*3
  def boom(*args):raise ValueError
  scoped.ridge=boom
  try:scoped(a,'s',expected['F'])
  except ValueError:pass
  else:raise AssertionError
  assert scoped.get()==1
  print('exception_restore private_first strict_reject PASS',flush=True)
  os.close(site.fd)
  return hp
 P.policy=trial
 T.run(root,1)
def boot(root):
 import numpy,threadpoolctl
 assert threadpoolctl.threadpool_info()[0]['num_threads']==1 and len(os.listdir('/proc/self/task'))==1
 pid=os.fork()
 if not pid:
  try:child(root)
  except BaseException:
   import traceback
   traceback.print_exc()
   os._exit(1)
  sys.stdout.flush()
  os._exit(0)
 rc=os.waitpid(pid,0)[1]
 assert rc==0 and threadpoolctl.threadpool_info()[0]['num_threads']==1 and len(os.listdir('/proc/self/task'))==1
 print('parent_single_thread',True)
 with numpy.load(root/'historical4.npz') as a,numpy.load(root/'a031.npz') as b:
  for k in a.files:
   if k=='matmul':continue
   assert a[k].dtype==b[k].dtype and a[k].shape==b[k].shape and a[k].tobytes()==b[k].tobytes(),k
  print('four_thread_vs_scoped_exact',[k for k in a.files if k!='matmul'])
if __name__=='__main__':
 if len(sys.argv)==3:
  sys.path.insert(0,sys.argv[1]);boot(Path(sys.argv[1]))
 else:
  with tempfile.TemporaryDirectory(prefix='hp07_child_') as d:
   T.prepare(Path(d));sys.stdout.flush()
   for n,script in [('4',T.__file__),('1',__file__)]:
    env=dict(os.environ,OMP_NUM_THREADS=n,MKL_NUM_THREADS=n,OPENBLAS_NUM_THREADS=n,CUDA_VISIBLE_DEVICES='')
    subprocess.run([sys.executable,'-IB',script,d,n],env=env,check=True)
