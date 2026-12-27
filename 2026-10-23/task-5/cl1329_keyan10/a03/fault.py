"""Local synthetic identity + socket and single-window CPU tests. No production caller, files or device."""
import os,sys,socket,tempfile,io,hashlib,zipfile,json
from pathlib import Path
from types import SimpleNamespace as NS
from contextlib import ExitStack
os.environ['OPENBLAS_NUM_THREADS']=os.environ['OMP_NUM_THREADS']='1'
import numpy as np
def sha(b):return hashlib.sha256(b).hexdigest()
def exercise(root):
 from cl1307_keyan10.hp import workers as W
 from cl1306_keyan10.auto.core import pair,interface,identity
 from cl1307_keyan10.hp.controller import Site
 from cl1307_hp_heldout import parent_r2 as P
 from cl1307_hp_heldout.pins import CORE,DEPS
 site=Site(dict(host=socket.gethostname(),uid=os.getuid()),root,json.loads((root/'files.json').read_bytes()))
 m=P.modules(site)
 def one(n):
  slots=list(map(str,range(n)))+[None]*(15-n)
  cands=['a','b'] if n==15 else []
  meta=dict(window_id='z',slot_ids=tuple(slots),cand_ids=tuple(cands),N_w=n-1+len(cands),L_w=len(cands))
  a={k+f:np.zeros((r,21,3),np.float32) for f in m.LED.AGENT_FIELDS for k,r in [('s0_',15),('cand_',len(cands))]}
  s,c=m.LED.window_batches(meta,a);actions=m.LED.actions_for(meta)
  b=m.SEM.build_actions(s,c,actions)
  post=m.LED.check_window(meta,s,c,actions,b)
  size=len(actions)
  side=identity.compact_side(dict(meta,cache_npz_sha256='test',n_actions=size,tensor_sha256=[m.SEM.tensor_digest(b,i) for i in range(size)],post_ids_sha256=[m.LED.sha256_bytes(m.LED.canonical_json(x).encode()) for x in post]))
  t,o,j=zip(*actions)
  d=dict(a_type=np.array(t,'i1'),o_slot=np.array(o,'i2'),i_index=np.array(j,'i4'),top1=np.zeros(size,'i2'),traj=np.zeros((size,6,60,5),'f4'),probs=np.zeros((size,6),'f4'))
  for x in (*a.values(),*d.values()):x.flags.writeable=False
  return NS(key='z',cache=a,meta=meta,side=side,single=d,cache_hash='test',system=W.SEEDS[0])
 for n in (1,9,15):
  p=one(n)
  t,q=pair.historical(m,p)
  assert q.shape==(15,) and t[...].shape==(len(p.single['traj']),30,2)
 print('synthetic historical 1/9/15',flush=True)
 rows=[('fake'+str(i),'r','d') for i in range(4817)]
 def child(site,s,remote):
  assert site.confirm_isolated_cpu_child(W.RUN,s,remote)
  with P.Guard(site,s).take_one_projection(s) as pack:
   assert pack.validate_bytes_and_model_pins()
   pair.historical(pack.modules,pack.windows[0])
   if s==W.SEEDS[0]:
    pair.need(False)
   site.ctl.sendall(W.h(W.wire([W.RUN,W.GRANT,s,os.getpid(),rows,vars(W.pin(s))]))+bytes(4817*32))
   assert site.ctl.recv(1)==b'X'
 with ExitStack() as stack:
  site.fd=os.open(root,os.O_RDONLY|os.O_DIRECTORY)
  site.counter=NS(fd=os.open(os.devnull,os.O_WRONLY))
  work={}
  try:
   for seed in W.SEEDS:
    p=one(15);p.system=seed
    pack=NS(authorised_roster=rows,windows=[p],coefficients={},pin=W.pin(seed),grant=W.GRANT)
    l,r=socket.socketpair();stack.enter_context(l);site.register_pair(seed,l,r)
    with r:proc=site.start_projected_cpu(child,seed,r,pack)
    work[seed]=proc,l
    interface.peer(site,proc,seed)
   pr=work[W.SEEDS[0]][0]
   pr.ctl.settimeout(5)
   try:pr.preflight_result()
   except ValueError as error:
    site.fault_location(error)
   else:raise AssertionError()
  finally:site.stop();os.close(site.fd);os.close(site.counter.fd)
  parse=lambda n:json.loads((root/n).read_bytes())
  a,b=parse('child1.fault'),parse('parent.fault')
  f=[parse('child%d.wait'%j) for j in (1,2,3)]
  assert len(a)==len(b)==5 and a[4]==b[4]=='ValueError' and a[0]<=b[0] and b[1]=='cpu-receive'
  assert f[0][2]==81*256 and all(r[0]=='stop-cleanup' for r in f)
  print('synthetic injected failure',a[1:],b[1:],[(r[0],r[2]) for r in f])
if __name__=='__main__':
 assert sys.flags.isolated and sys.dont_write_bytecode
 b=Path(sys.argv[1]).read_bytes()
 assert sha(b)==sys.argv[2]
 with tempfile.TemporaryDirectory() as d:
  root=Path(d).resolve()
  with zipfile.ZipFile(io.BytesIO(b)) as z:
   with zipfile.ZipFile(io.BytesIO(z.read('cl1312_hp_origin/code_only.zip'))) as w:
    assert all(root in (root/k).resolve().parents for k in w.namelist())
    w.extractall(root)
  assert all(sha((root/k).read_bytes())==h for k,h in json.loads((root/'files.json').read_bytes()).items())
  sys.path.insert(0,str(root))
  exercise(root)
