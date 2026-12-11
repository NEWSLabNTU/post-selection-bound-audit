import os,sys,pathlib,json,hashlib,subprocess,csv
base=pathlib.Path('/root/autodl-tmp');out=base/'column_list_v2'
snap=json.loads((out/'snapshots_before.json').read_text());manifest=json.loads((out/'source_manifest.json').read_text())
for rel in ['data_size_learning_curve_v1/common.py']:
 p=base/rel;d=p.parent
 if str(d) not in snap:
  items=[]
  for q in sorted(d.iterdir()):
   s=q.lstat();items.append(dict(name=q.name,directory=q.is_dir(),size=s.st_size,mtime_ns=s.st_mtime_ns))
  snap[str(d)]=items
 raw=p.read_bytes();dest=out/'sources'/rel;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(raw)
 manifest.append(dict(path=str(p),sha256=hashlib.sha256(raw).hexdigest(),copy=str(dest),copy_sha256=hashlib.sha256(dest.read_bytes()).hexdigest()))
 print('WRAPPER_SOURCE',str(p),'SHA256',hashlib.sha256(raw).hexdigest())
 lines=raw.decode().splitlines();keep=set()
 for i,line in enumerate(lines):
  if any(t in line for t in ['native_runtime','diagnostics','extract.py','project_root','runtime','exec(']):keep.update(range(max(0,i-2),min(len(lines),i+28)))
 for i in sorted(keep):print(f'{i+1:4}: {lines[i]}')
(out/'snapshots_before.json').write_text(json.dumps(snap,indent=1))
(out/'source_manifest.json').write_text(json.dumps(manifest,indent=1))
after={};changes=[];scopes=json.loads((out/'snapshot_scopes.json').read_text())
for dirname,items in snap.items():
 d=pathlib.Path(dirname);new=[]
 paths=[d/i['name'] for i in items] if dirname in scopes else sorted(d.iterdir())
 for p in paths:
  s=p.lstat();new.append(dict(name=p.name,directory=p.is_dir(),size=s.st_size,mtime_ns=s.st_mtime_ns))
 new=sorted(new,key=lambda x:x['name']);after[dirname]=new
 if sorted(items,key=lambda x:x['name'])!=new:changes.append(dict(directory=dirname,before=items,after=new))
(out/'snapshots_after.json').write_text(json.dumps(after,indent=1))
comparison=dict(directories=len(snap),entries=sum(len(v) for v in snap.values()),changes=changes,unchanged=not changes,scope=scopes)
(out/'snapshot_comparison.json').write_text(json.dumps(comparison,indent=1));print('SNAPSHOT_COMPARISON',json.dumps({k:v for k,v in comparison.items() if k!='scope'}))
env={};processes=[]
for args in [['nvidia-smi'],['df','-h','/root/autodl-tmp'],['df','-B1','/root/autodl-tmp'],['free','-g'],['nproc']]:
 p=subprocess.Popen(args,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
 print('REGISTERED_CHILD_PID',p.pid,'COMMAND',args,flush=True);stdout,stderr=p.communicate()
 processes.append(dict(pid=p.pid,command=args,exit_code=p.returncode,ended=p.poll() is not None))
 env[' '.join(args)]=dict(stdout=stdout,stderr=stderr,exit_code=p.returncode)
print('END_ENVIRONMENT',json.dumps(env));print('CHILD_PROCESSES_ENDED',all(p['ended'] for p in processes))
(out/'end_environment.json').write_text(json.dumps(dict(environment=env,processes=processes),indent=1))
F=json.loads((out/'dependencies.json').read_text())
for name,M in F['models'].items():print('DONOR_COUNTS',name,json.dumps(M['donors']))
evidence=json.loads((out/'sample_evidence.json').read_text())
print('SAMPLE_SUMMARY',json.dumps([{k:r[k] for k in ['model','scene_id','N','K','pool_indices_exact','tokens_exact','rank_K_key_m2','rank_Kplus1_key_m2','equal_key_excess','key_max_difference_vs_saved']} for r in evidence]))
