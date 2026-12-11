"""Stage A prepares this file only. It cannot start without an explicit B authorization artifact."""
import os,sys,socket,json,time,subprocess,hashlib,struct,math,shutil
from pathlib import Path
N=Path('/root/autodl-tmp/autobot_train_v1');P=Path('/root/autodl-tmp/autobot_prep_v1');PY='/root/miniconda3/envs/autobot_v1/bin/python'
assert socket.gethostname()=='autodl-container-cf62499659-e84c6e05'
auth=json.loads((N/'B_AUTHORIZATION.json').read_text());assert auth['user_text'].startswith('授权阶段 B') and auth['city_rule_frozen']
gate=json.loads((N/'STAGE_A_RESULT.json').read_text());assert gate['phase_A_passed'] and gate['A5_no_missing']
os.environ.update(PYTHONHASHSEED='20261013',PYTHONDONTWRITEBYTECODE='1',WANDB_MODE='disabled',CUBLAS_WORKSPACE_CONFIG=':4096:8',OMP_NUM_THREADS='4')
assert sys.flags.hash_randomization
def sha(p):
 h=hashlib.sha256()
 with Path(p).open('rb') as f:
  for b in iter(lambda:f.read(8<<20),b''):h.update(b)
 return h.hexdigest()
def preflight():
 a=json.loads((N/'A1/result.json').read_text())
 for r in a['code']:assert sha(r['file'])==r['sha256']
 for r in a['cache']:assert sha(r['path'])==r['sha256'] and Path(r['path']).stat().st_size==r['bytes']
 free=shutil.disk_usage(N).free;assert free>=json.loads((N/'A6/budget.json').read_text())['required']
 gpu=subprocess.run(['nvidia-smi','--query-compute-apps=pid','--format=csv,noheader'],capture_output=True,text=True,check=True).stdout.strip();assert not gpu,'other GPU process; stop'
 stamp=str(time.time_ns())
 (N/'logs'/f'gpu_before_{stamp}.txt').write_text(subprocess.run(['nvidia-smi'],capture_output=True,text=True,check=True).stdout)
 (N/'logs'/f'df_before_{stamp}.txt').write_text(subprocess.run(['df','-B1',str(N)],capture_output=True,text=True,check=True).stdout)
 return free
def record_process(p,name):
 (N/'logs/pids.jsonl').open('a').write(json.dumps(dict(name=name,pid=p.pid,time=time.time()))+'\n')
def log_rows(path):
 if not path.exists():return []
 return [json.loads(x) for x in path.read_text().splitlines(keepends=True) if x.endswith('\n') and x.strip()]
def check_order(run,expect,final=False):
 rows=log_rows(run/'order.jsonl')
 for r in rows:assert r['indices']==expect['epochs'][r['epoch']-1]['indices']
 if final:assert [r['epoch'] for r in rows]==list(range(1,101))
 return len(rows)
items=[('autobot','autobot',None),('gate_lr1e-3','gate',.001),('gate_lr3e-4','gate',.0003),('noagent_lr1e-3','noagent',.001),('noagent_lr3e-4','noagent',.0003)]
(N/'runs').mkdir(exist_ok=True)
for name,kind,lr in items:
 run=N/'runs'/name
 if (run/'B_COMPLETE.json').exists():continue
 preflight();expect=json.loads((N/'A4'/('expected_order_'+name+'.json')).read_text())
 args=[PY,'-B',str(P/'impl_v2/train_wrapper.py'),'--model',kind,'--spec',str(N/'formal_spec.json'),'--run-dir',str(run),'--epochs','100']
 if lr is not None:args+=['--lr',str(lr)]
 if run.exists():
  assert (run/'ENGINEERING_RESUME_APPROVED.json').exists(),'existing run: no recorded engineering-resume decision'
  subprocess.run([PY,'-B',str(N/'code/recovery.py'),name],check=True);args+=['--resume']
 stamp=str(time.time_ns());start=time.time()
 with (N/'logs'/f'{name}.{stamp}.log').open('wb') as f:p=subprocess.Popen(args,cwd=N,stdout=f,stderr=subprocess.STDOUT,stdin=subprocess.DEVNULL)
 record_process(p,name)
 try:
  while p.poll() is None:check_order(run,expect);time.sleep(3)
 except BaseException:
  p.terminate();p.wait();raise
 assert p.returncode==0,(name,p.returncode);check_order(run,expect,True)
 steps=log_rows(run/'steps.jsonl');epochs=log_rows(run/'epochs.jsonl');ev=log_rows(run/'eval_history.jsonl')
 assert len(steps)==6900 and [r['global_step'] for r in steps]==list(range(1,6901)) and [r['epoch'] for r in epochs]==list(range(1,101)) and [r['epoch'] for r in ev]==list(range(5,101,5))
 for r in steps:
  for k in ['loss_hex','grad_norm_pre_hex','grad_norm_post_hex']:assert math.isfinite(struct.unpack('>f',bytes.fromhex(r[k]))[0])
 meta=json.loads((run/'run_meta.json').read_text());assert meta['code_sha256']['train_wrapper.py']==sha(P/'impl_v2/train_wrapper.py') and meta['code_sha256']['spec:formal_spec.json']==sha(N/'formal_spec.json')
 for s in [meta['numeric_state_before_build'],meta['numeric_state_at_train_start']]:assert s['float32_matmul_precision']=='highest' and s['deterministic_algorithms'] and not s['deterministic_warn_only'] and not s['cuda_matmul_tf32'] and not s['cudnn_tf32'] and s['PYTHONHASHSEED']=='20261013'
 for r in epochs:assert r['order_ids_sha256']==expect['epochs'][r['epoch']-1]['wrapper_order_ids_sha256']
 subprocess.run([PY,'-B',str(P/'impl_v2/metrics.py'),str(run/'eval_history.jsonl'),str(run/'selection.json')],check=True)
 (run/'B_COMPLETE.json').write_text(json.dumps(dict(returncode=0,start=start,end=time.time(),epochs=100,steps=6900,order_passed=True),indent=1))
 subprocess.run(['nvidia-smi'],stdout=(N/'logs'/f'gpu_after_{name}.txt').open('w'),check=True)
 subprocess.run(['df','-B1',str(N)],stdout=(N/'logs'/f'df_after_{name}.txt').open('w'),check=True)
sys.path.insert(0,str(P/'impl_v2'));import metrics
selection={}
for prefix in ['gate','noagent']:
 candidates=[]
 for name,kind,lr in items:
  if kind==prefix:
   run=N/'runs'/name;chosen=metrics.select_checkpoint(log_rows(run/'eval_history.jsonl'));candidates.append(dict(run=name,lr=lr,chosen=chosen))
 best=min(candidates,key=lambda x:(x['chosen']['smoothed'],0 if x['lr']==.001 else 1));selection[prefix]=dict(selected=best,candidates=candidates)
(N/'lr_selection.json').write_text(json.dumps(selection,indent=1))
final=[]
auto=json.loads((N/'runs/autobot/selection.json').read_text());choices=[('autobot','autobot',auto['selected_epoch'])]+[(kind,selection[kind]['selected']['run'],selection[kind]['selected']['chosen']['epoch']) for kind in ['gate','noagent']]
for kind,name,epoch in choices:
 path=N/'runs'/name/f'ckpt_epoch_{epoch:03d}.pt';final.append(dict(model=kind,run=name,epoch=epoch,path=str(path),sha256=sha(path)))
(N/'FINAL_WEIGHTS.json').write_text(json.dumps(final,indent=1))
(N/'B_COMPLETE.json').write_text(json.dumps(dict(time=time.time(),runs=5,automatic_C_pending=True),indent=1))
print('FIVE_RUNS_COMPLETE; continue authorized phase C')
