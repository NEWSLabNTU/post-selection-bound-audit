"""Synthetic fork/strict reproduction. No files outside code, local wheels, ephemeral synthetic directory."""
from pathlib import Path
import sys,os,tempfile,subprocess
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base))
import threads29 as T
def child(root):
 import numpy as np,actions as ACT,threadpoolctl
 from scope29 import ScopedRidge
 from cl1306_keyan10.auto.core import policy as P
 import split29
 mod=P.policy
 pid=os.getpid()
 def trial(m,a,ws,menus,speed):
  # Historical 4-thread reference generated independently, using the same synthetic seed.
  info,=threadpoolctl.threadpool_info()
  assert info['num_threads']==1 and os.getpid()==pid
  with np.load(root/'historical4.npz') as z:expected={k:z[k] for k in z.files}
  orig=m.ACT.ridge
  def measured(a,arm,F):
   if arm=='s':
    Z=(F-a['s.mu'])/a['s.safe_sd']
    Z[:,a['s.keep']==0]=0
    mat=Z@a['s.beta']
    assert mat.tobytes()==expected['matmul'].tobytes()
    print('in_scope_matmul_same',True,flush=True)
   return orig(a,arm,F)
  scoped=ScopedRidge(os.getppid(),pid,measured,info['filepath'])
  def exercise(fn):
   m.ACT.ridge=fn
   p=mod(m,a,ws,menus,speed)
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
    except ValueError as e:
     tb=e.__traceback__
     while tb and not (tb.tb_frame.f_code is P.anchor.__code__ and tb.tb_lineno==74):tb=tb.tb_next
     assert tb and len(diag)==1
     v=diag[0]
     assert not any(v['picks'].values()) and v['gain_numeric'] and v['gain']['content']
     assert not any(v['threshold_side']) and not any(v['N6_output'].values())
     for rec in v['per_k'].values():
      assert not rec['key'] and not rec['acted'] and not any(rec['final'].values())
     failed.append(j)
   assert np.array_equal(changed,failed)
   print('strict_74_failed_windows',len(failed),'out_of',len(idx),'restored',scoped.get(),'child_tasks',len(os.listdir('/proc/self/task')),flush=True)
   return p,failed
  _,f=exercise(orig)
  hp,pass2=exercise(scoped)
  assert f and not pass2 and scoped.get()==1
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
   if k=='matmul':
    # T.dump recomputes this debug product AFTER restoring single-thread BLAS.
    with numpy.load(root/'historical1.npz') as one:
     assert one[k].tobytes()==b[k].tobytes()
     print('post_restore_product_matches_one',True)
    continue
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
