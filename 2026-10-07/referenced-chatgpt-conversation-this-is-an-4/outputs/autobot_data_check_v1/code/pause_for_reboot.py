import os,sys,json,time,signal,hashlib,shutil
from pathlib import Path
N=Path('/root/autodl-tmp/autobot_data_check_v1');P=Path('/root/autodl-tmp/autobot_prepare_v1');host=sys.argv[1]
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(8<<20),b''):h.update(b)
 return h.hexdigest()
out=dict(host=host,time=time.time(),formal_training_started=False,no_gpu=True)
if host=='48329':
 # Only PIDs previously observed as this task's transfer processes. No process-name termination.
 stopped=[]
 for pid in [18004,18014,18005,17973]:
  p=Path('/proc')/str(pid)
  if not p.exists():stopped.append(dict(pid=pid,state='already exited'));continue
  cmd=(p/'cmdline').read_bytes().replace(b'\0',b' ').decode();assert str(N) in cmd,('PID identity changed',pid,cmd)
  with (N/'logs/pids.jsonl').open('a') as f:f.write(json.dumps(dict(pid=pid,name='observed transfer process before pause',command=cmd,time=time.time()))+'\n')
  os.kill(pid,signal.SIGINT);stopped.append(dict(pid=pid,state='SIGINT sent',command=cmd))
 time.sleep(2)
 out['transfer_processes']=stopped
 old={x['path'] for x in json.loads((N/'item8/existing_cache_verified.json').read_text())['rows']}
 manifest=json.loads((N/'item7/CACHE_MANIFEST.json').read_text());good=[];missing=[];partial=[]
 for row in manifest['files']:
  p=P/row['path']
  if not p.exists():missing.append(row['path']);continue
  ok=p.stat().st_size==row['bytes'] and sha(p)==row['sha256']
  if ok:good.append(row['path']);continue
  assert row['path'] not in old,'preexisting smoke cache changed: STOP'
  dest=N/'item8/partial'/row['path'];dest.parent.mkdir(parents=True,exist_ok=True);assert not dest.exists()
  assert p.resolve().is_relative_to(P.resolve()) and dest.resolve().is_relative_to(N.resolve())
  size=p.stat().st_size;shutil.move(str(p),str(dest));partial.append(dict(path=row['path'],saved_as=str(dest),bytes=size));missing.append(row['path'])
 out.update(cache_files_verified=len(good),cache_files_total=len(manifest['files']),missing_cache_files=missing,partial_files_saved=partial,source_method='existing same SSH-agent forwarded rsync path; do not auto-switch')
 (N/'item8/cache_paths_remaining.txt').write_text('\n'.join(missing)+'\n')
 out['cache_paths_remaining_sha256']=sha(N/'item8/cache_paths_remaining.txt')
else:
 out['completed_checks']={}
 for name in ['item4/summary.json','item3/summary.json','item5/capacity_summary.json','item5/validation_identity.json','item6/summary.json']:
  p=N/name;out['completed_checks'][name]=dict(exists=p.exists(),sha256=sha(p) if p.exists() else None)
 out['production_completed']=json.loads((P/'PREPARATION_RESULT.json').read_text())
 out['source_bindings']={name:sha(P/name) for name in ['PREPARATION_RESULT.json','CACHE_MANIFEST.json','manifests/FINAL_TRAIN_WINDOWS.json','manifests/FINAL_VALIDATION_WINDOWS.json','source/config_used.yaml','code/prepare_mini.py']}
 out['deferred_until_wrapper_frozen']=['item7(2) dataset/sampler index','item9 read and CPU forward']
 out['local_agent_state']='last two agents explicitly killed and exit confirmed in local direct_transfer.log'
(N/'PRE_REBOOT_HANDOFF.json').write_text(json.dumps(out,indent=1,ensure_ascii=False))
print(json.dumps({k:v for k,v in out.items() if k not in ['completed_checks','source_bindings','missing_cache_files']},ensure_ascii=False))
