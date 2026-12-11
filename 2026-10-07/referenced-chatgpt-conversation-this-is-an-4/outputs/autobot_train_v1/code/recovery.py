"""Prepared in A; run only after B authorization and a recorded engineering interruption."""
import os,sys,json,time,hashlib,shutil,socket
from pathlib import Path
N=Path('/root/autodl-tmp/autobot_train_v1');assert socket.gethostname()=='autodl-container-cf62499659-e84c6e05'
run=(N/'runs'/sys.argv[1]).resolve();assert run.is_relative_to((N/'runs').resolve()) and run.is_dir()
assert (N/'B_AUTHORIZATION.json').exists() and (run/'ENGINEERING_RESUME_APPROVED.json').exists()
sys.path.insert(0,'/root/autodl-tmp/autobot_prep_v1/impl_v2');import train_wrapper as tw
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(8<<20),b''):h.update(b)
 return h.hexdigest()
def rows(p):
 out=[]
 if p.exists():
  for line in p.read_text().splitlines(keepends=True):
   if not line.endswith('\n'):break
   try:out.append(json.loads(line))
   except json.JSONDecodeError:break
 return out
orders=rows(run/'order.jsonl');epochs=rows(run/'epochs.jsonl');steps=rows(run/'steps.jsonl');evaluations=rows(run/'eval_history.jsonl');candidates=[]
for p in [run/'last.pt',*sorted(run.glob('ckpt_epoch_*.pt'))]:
 if not p.exists():continue
 try:
  ck=tw.load_checkpoint(p);k=ck['epoch']
  assert ck['sampler']==dict(tw.SAMPLER_SPEC,next_set_epoch=k)
  assert len([r for r in steps if r['epoch']<=k])==69*k and ck['global_step']==69*k
  assert [r['global_step'] for r in steps if r['epoch']<=k]==list(range(1,69*k+1))
  for rr in [orders,epochs]:assert [r['epoch'] for r in rr if r['epoch']<=k]==list(range(1,k+1))
  ev=[r for r in evaluations if r['epoch']<=k];assert ev==ck['eval_history']
  assert [r['epoch'] for r in ev]==list(range(5,k+1,5))
  for e in range(5,k+1,5):assert (run/f'eval_epoch_{e:03d}.npz').exists()
  candidates.append((k,p))
 except (AssertionError,KeyError,EOFError,RuntimeError):continue
assert candidates,'no complete checkpoint with coherent logs; stop without changing run'
k,p=max(candidates,key=lambda x:x[0]);backup=N/'interruptions'/(run.name+'_'+time.strftime('%Y%m%dT%H%M%SZ',time.gmtime()));backup.parent.mkdir(exist_ok=True);assert not backup.exists();shutil.copytree(run,backup)
manifest=[dict(path=str(f.relative_to(backup)),bytes=f.stat().st_size,sha256=sha(f)) for f in sorted(backup.rglob('*')) if f.is_file()]
(backup/'SHA256_MANIFEST.json').write_text(json.dumps(manifest,indent=1))
for filename,rr in [('steps.jsonl',steps),('epochs.jsonl',epochs),('order.jsonl',orders),('eval_history.jsonl',evaluations)]:
 (run/filename).write_text(''.join(json.dumps(r)+'\n' for r in rr if r['epoch']<=k))
for pattern in ['ckpt_epoch_*.pt','eval_epoch_*.npz','state_epoch_*.pt']:
 for f in run.glob(pattern):
  if int(f.stem.rsplit('_',1)[1])>k:f.unlink()
for f in run.glob('*.tmp'):f.unlink()
src=backup/p.name;shutil.copy2(src,run/'last.pt');assert sha(run/'last.pt')==sha(src)
(run/'RECOVERY_RECEIPT.json').write_text(json.dumps(dict(epoch=k,checkpoint_source=str(src),backup=str(backup),rolled_back_steps=len(steps)-69*k,rolled_back_epoch_rows=sum(r['epoch']>k for r in epochs),rolled_back_elapsed_time='not recoverable per epoch from frozen wrapper after abrupt interruption; use external process records, report limitation',preexisting_complete_files_after_boundary=[r['path'] for r in manifest if r['path'].startswith(('ckpt_epoch_','eval_epoch_'))]),indent=1))
print('RECOVERY_BOUNDARY',k)
