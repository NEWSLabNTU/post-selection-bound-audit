import pathlib,json,hashlib,subprocess,sys,os,time,base64,tarfile,math
L=pathlib.Path(__file__).resolve().parents[1];D=L/'completed_BC'
PIDLOG=L/'logs/completion_transfer_pids.jsonl'
def reg(pid,label,argv):
 with PIDLOG.open('a',encoding='utf-8') as f:f.write(json.dumps(dict(pid=pid,label=label,argv=argv,utc=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())))+'\n')
reg(os.getpid(),'complete_delivery',sys.argv)
SSH=['ssh','-p','48329','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=15','root@connect.bjb1.seetacloud.com']
def remote(code,output):
 enc=base64.b64encode(code.encode()).decode()
 cmd="env PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=20261013 CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 19 /root/miniconda3/envs/autobot_v1/bin/python -B -c 'import sys,base64;exec(base64.b64decode(sys.argv[1]))' "+enc
 with output.open('wb') as f:
  p=subprocess.Popen(SSH+[cmd],stdout=f,stderr=subprocess.PIPE);reg(p.pid,'delivery_readonly_ssh',SSH+[cmd]);_,err=p.communicate()
 if p.returncode:raise RuntimeError(err.decode(errors='replace'))
code=r'''
import json,socket,hashlib,time,os,ast
from pathlib import Path
n=Path('/root/autodl-tmp/autobot_train_v1');assert socket.gethostname()=='autodl-container-cf62499659-e84c6e05'
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(8<<20),b''):h.update(b)
 return h.hexdigest()
def rows(p):return [json.loads(l) for l in p.read_text().splitlines(keepends=True) if l.endswith('\n') and l.strip()]
out={'readback_utc':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'readonly_pid':os.getpid(),'runs':[],'certifications':{}}
for name in ['autobot','gate_lr1e-3','gate_lr3e-4','noagent_lr1e-3','noagent_lr3e-4']:
 p=n/'runs'/name;m=json.loads((p/'run_meta.json').read_text());t=json.loads((p/'timing.json').read_text());e=rows(p/'epochs.jsonl');s=rows(p/'steps.jsonl');o=rows(p/'order.jsonl');h=rows(p/'eval_history.jsonl');sel=json.loads((p/'selection.json').read_text());rec=json.loads((n/'logs'/('formal_'+name+'_RECEIPT.json')).read_text())
 assert len(e)==len(o)==100 and len(s)==6900 and len(h)==20 and rec['returncode']==0 and not rec['error']
 assert [r['global_step'] for r in s]==list(range(1,6901))
 assert [r['epoch'] for r in e]==list(range(1,101))
 out['runs'].append(dict(name=name,model=m['model'],lr=m['lr'],epochs=100,steps=6900,start_utc=m['machine_fields']['started_utc'],seconds=t['total_seconds'],peak_gpu_MiB=t['peak_gpu_MiB'],selected_epoch=sel['selected_epoch'],smoothed=sel['smoothed'],selected_metrics=next(r for r in h if r['epoch']==sel['selected_epoch']),receipt=rec))
for p in sorted((n/'C').glob('*/*.json')):
 if p.name in ['C1_C2_C3.json','C3_PASS.json','C4_C5.json']:out['certifications'][str(p.relative_to(n))]=json.loads(p.read_text())
out['final_weights']=json.loads((n/'FINAL_WEIGHTS.json').read_text());out['lr_selection']=json.loads((n/'lr_selection.json').read_text())['selected']
out['final_weights_hash_verified']=all(sha(Path(r['path']))==r['sha256'] for r in out['final_weights'])
before=json.loads((n/'snapshots/before.json').read_text());old={r['path']:r for r in before};now={}
for root in json.loads((n/'source/snapshot_roots.json').read_text()):
 for p in Path(root).rglob('*'):
  if p.is_file():s=p.stat();now[str(p)]=dict(path=str(p),bytes=s.st_size,mtime_ns=s.st_mtime_ns)
out['post_BC_snapshot']=dict(before=len(old),after=len(now),changes=[dict(path=k,before=old.get(k),after=now.get(k)) for k in sorted(set(old)|set(now)) if old.get(k)!=now.get(k)])
out['frozen_executor_sha256_verified']=all(sha(n/k)==v for k,v in json.loads((n/'EXECUTOR_FREEZE.json').read_text()).items())
out['source_paths']={}
for p in [Path('/root/autodl-tmp/autobot_prep_v1/impl_v2/train_wrapper.py'),Path('/root/autodl-tmp/autobot_cert_v1/repos/UniTraj/unitraj/datasets/base_dataset.py'),Path('/root/autodl-tmp/autobot_cert_v1/repos/UniTraj/unitraj/models/autobot/autobot.py'),Path('/root/miniconda3/envs/autobot_v1/lib/python3.9/site-packages/torch/utils/data/dataloader.py'),Path('/root/miniconda3/envs/autobot_v1/lib/python3.9/site-packages/torch/utils/data/distributed.py')]:
 s=p.read_text();matches=[dict(line=i+1,text=l.strip()) for i,l in enumerate(s.splitlines()) if any(t in l for t in ['_base_seed','loader.generator','generator=g','g.manual_seed','np.random.shuffle','for batch in loader','num_workers','torch.Generator()'])]
 out['source_paths'][str(p)]=dict(sha256=sha(p),relevant_lines=matches)
print(json.dumps(out,ensure_ascii=False))
'''
if not (D/'COMPLETION_READBACK.json').exists():remote(code,D/'COMPLETION_READBACK.json')
print('READBACK_COMPLETE',flush=True)
tarcode=r'''
import tarfile,sys,socket
from pathlib import Path
n=Path('/root/autodl-tmp/autobot_train_v1');assert socket.gethostname()=='autodl-container-cf62499659-e84c6e05'
with tarfile.open(fileobj=sys.stdout.buffer,mode='w|gz') as t:
 for p in sorted((n/'tests').rglob('*')):
  if p.is_file() and p.suffix in ['.json','.jsonl','.log','.md','.txt']:t.add(p,arcname=str(p.relative_to(n)),recursive=False)
'''
if not tarfile.is_tarfile(D/'TEST_LOGS_SUPPLEMENT.tgz'):remote(tarcode,D/'TEST_LOGS_SUPPLEMENT.tgz')
print('TEST_LOGS_COPIED',flush=True)
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(8<<20),b''):h.update(b)
 return h.hexdigest()
receipt=json.loads((D/'FINAL_RECEIPT_B_C.json').read_text())
assert sha(D/'B_C_OUTPUTS.tgz')==receipt['archive_sha256']
E=D/'evidence';E.mkdir(exist_ok=True)
for filename in ['B_C_OUTPUTS.tgz','TEST_LOGS_SUPPLEMENT.tgz']:
 with tarfile.open(D/filename,'r:gz') as t:
  for m in t.getmembers():
   p=pathlib.PurePosixPath(m.name)
   assert not p.is_absolute() and '..' not in p.parts and not any(':' in x for x in p.parts) and (m.isfile() or m.isdir()),'unsafe archive member'
   assert (E/pathlib.Path(*p.parts)).resolve().is_relative_to(E.resolve()),'archive path outside delivery'
  t.extractall(E)
manifest=json.loads((D/'B_C_MANIFEST.json').read_text());expected={r['path']:r for r in manifest}
checked=[]
for p in sorted(E.rglob('*')):
 if p.is_file() and str(p.relative_to(E)).replace('\\','/') in expected:
  k=str(p.relative_to(E)).replace('\\','/');r=expected[k];assert p.stat().st_size==r['bytes'] and sha(p)==r['sha256'],k;checked.append(k)
for w in json.loads((D/'FINAL_WEIGHTS.json').read_text()):
 p=E/pathlib.PurePosixPath(w['path'].split('/autobot_train_v1/')[1]);assert sha(p)==w['sha256']
(D/'LOCAL_VERIFICATION.json').write_text(json.dumps(dict(files_checked=len(checked),all_present_expected_files_match=True,final_weights=3,source_report_matches=sha(D/'report.md')==receipt['report_sha256'],source_archive_matches=True,test_log_archive_sha256=sha(D/'TEST_LOGS_SUPPLEMENT.tgz'),utc=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())),indent=2),encoding='utf-8')
print('LOCAL_ARCHIVE_VERIFIED',len(checked),flush=True)
