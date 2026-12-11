import os,sys,json,time,hashlib,subprocess,socket,signal,struct,math,shutil,ctypes
from pathlib import Path
N=Path('/root/autodl-tmp/autobot_train_v1');P=Path('/root/autodl-tmp/autobot_prep_v1');PY='/root/miniconda3/envs/autobot_v1/bin/python'
assert socket.gethostname()=='autodl-container-cf62499659-e84c6e05'
def sha(p):
 h=hashlib.sha256()
 with Path(p).open('rb') as f:
  for b in iter(lambda:f.read(8<<20),b''):h.update(b)
 return h.hexdigest()
def utc():return time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())
def put(path,value):
 path=Path(path);path.parent.mkdir(parents=True,exist_ok=True);tmp=path.with_name(path.name+'.tmp');tmp.write_text(json.dumps(value,ensure_ascii=False,indent=1));tmp.replace(path)
def register(pid,label,argv):
 with (N/'logs/pids_r3.jsonl').open('a') as f:f.write(json.dumps(dict(pid=pid,label=label,argv=argv,utc=utc()))+'\n')
def rows(path):
 if not Path(path).exists():return []
 out=[]
 for line in Path(path).read_text().splitlines(keepends=True):
  if not line.endswith('\n'):break
  if line.strip():out.append(json.loads(line))
 return out
def env(gpu=False):
 e=os.environ.copy();e.update(PYTHONHASHSEED='20261013',PYTHONDONTWRITEBYTECODE='1',WANDB_MODE='disabled',CUBLAS_WORKSPACE_CONFIG=':4096:8',OMP_NUM_THREADS='4' if gpu else '1',MKL_NUM_THREADS='4' if gpu else '1',OPENBLAS_NUM_THREADS='4' if gpu else '1',CUDA_VISIBLE_DEVICES='0' if gpu else '',TZ='UTC');return e
def cpu(argv,label):
 p=subprocess.Popen(argv,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,env=env());register(p.pid,label,argv);out,err=p.communicate();put(N/'logs'/(label+'_'+str(p.pid)+'.json'),dict(returncode=p.returncode,stdout=out,stderr=err));
 if p.returncode:raise RuntimeError(label+' failed: '+err[-1000:])
 return out
def gpu_free():
 s=cpu(['nvidia-smi','--query-compute-apps=pid','--format=csv,noheader'],'gpu_free');assert not s.strip(),'other GPU process; stop'
def freeze():
 files=[p for p in (N/'code_r3').glob('*.py')];return {str(p.relative_to(N)):sha(p) for p in sorted(files)}
def frozen_ok():
 expected=json.loads((N/'EXECUTOR_FREEZE.json').read_text());assert freeze()==expected,'executor changed since tests'
def observe(run,expected,target=None):
 rr=rows(Path(run)/'order.jsonl');ee=rows(Path(run)/'epochs.jsonl')
 if rr:assert [r['epoch'] for r in rr]==list(range(1,len(rr)+1)),'order epoch sequence'
 for r in rr:
  e=r['epoch']-1;want=expected['epochs'][e];assert r['indices']==want['indices'],'read-order mismatch'
 for r in ee:
  e=r['epoch']-1;want=expected['epochs'][e]
  if 'wrapper_order_ids_sha256' in want:assert r['order_ids_sha256']==want['wrapper_order_ids_sha256'],'read identity mismatch'
  if 'indices_sha256' in want:assert r['order_indices_sha256']==want['indices_sha256'],'index hash mismatch'
 meta=Path(run)/'run_meta.json'
 if meta.exists() and 'order_sha' in expected:assert json.loads(meta.read_text())['order_sha']==expected['order_sha'],'dataset base order changed'
 if target is not None:assert len(rr)==target and len(ee)==target,'incomplete epoch records'
 return len(rr)
def terminate(p):
 if p.poll() is None:
  p.terminate()
  try:p.wait(timeout=10)
  except subprocess.TimeoutExpired:p.kill();p.wait()
LIBC=ctypes.CDLL(None)
def parent_death_stop():
 if LIBC.prctl(1,signal.SIGTERM,0,0,0)!=0:os._exit(98)
def run_sequence(plan):
 """Same production entry for GPU training and CPU placeholder monitor tests."""
 for item in plan['commands']:
  frozen_ok();label=item['label'];gpu=item.get('gpu',False);budget=item.get('smoke_budget',False)
  if gpu:gpu_free()
  spent=0.;count=0
  ledger=N/'tests/SMOKE_LEDGER.json'
  if budget:
   prior=json.loads(ledger.read_text()) if ledger.exists() else [];count=len(prior);spent=sum(x.get('seconds',0) for x in prior);assert count<8 and spent<900,'smoke budget exhausted'
   record=dict(label=label,started_utc=utc(),seconds=0.,returncode=None);prior.append(record);put(ledger,prior)
  expect=json.loads(Path(item['expected']).read_text()) if item.get('expected') else None
  start=time.monotonic();log=N/'logs'/(label+'_'+str(time.time_ns())+'.log')
  with log.open('wb') as f:p=subprocess.Popen(item['argv'],stdin=subprocess.DEVNULL,stdout=f,stderr=subprocess.STDOUT,env=env(gpu),cwd=N,preexec_fn=parent_death_stop)
  register(p.pid,label,item['argv']);k=None;error=None
  try:
   while p.poll() is None:
    if budget and spent+time.monotonic()-start>=900:raise RuntimeError('cumulative smoke wall budget reached')
    if expect:k=observe(item['run'],expect)
    time.sleep(.25 if not gpu else 1)
   if p.returncode:raise RuntimeError(label+' rc='+str(p.returncode))
   if expect:observe(item['run'],expect,item['target_epoch'])
  except BaseException as exc:error=str(exc);terminate(p)
  elapsed=time.monotonic()-start
  if budget:prior[-1].update(seconds=elapsed,returncode=p.returncode,pid=p.pid);put(ledger,prior)
  put(N/'logs'/(label+'_RECEIPT.json'),dict(pid=p.pid,returncode=p.returncode,seconds=elapsed,error=error,log=str(log),observed_epoch=k))
  if error:raise RuntimeError(error)
  if gpu:cpu(['nvidia-smi'],'gpu_after_'+label)
 return True
if __name__=='__main__':
 register(os.getpid(),'sequence_driver',sys.argv)
 try:run_sequence(json.loads(Path(sys.argv[1]).read_text()))
 except BaseException as e:put(N/'logs'/(Path(sys.argv[1]).stem+'_FAILED.json'),dict(error=str(e),utc=utc()));raise
