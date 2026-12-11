"""Search historical source artifacts only. Entire raw/new-data trees excluded."""
import os,json,hashlib,re,time,socket
from pathlib import Path
root=Path('/root/autodl-tmp')
excluded={'.git','envs','deps','site-packages','__pycache__','node_modules','venv','.venv','maps','sensor_blobs','archives','received','data_expansion_audit_v1','source_provenance_followup_v2','new_data','nuplan_confirmation_v1_1','nuplan-v1.1','nuplan-v1.1_val','nuplan-v1.1_train','nuplan-devkit','new_log_data_v1','nuplan_data','data','new_raw_data','projects_raw_data'}
matches=[];artifacts=[];errors=[]
for directory,dirs,names in os.walk(root,followlinks=False,onerror=lambda e:errors.append(str(e))):
 dirs[:]=[d for d in dirs if d not in excluded and not d.lower().startswith(('sealed','confirmation_data','nuplan-v1.1','val_raw','mini_raw')) and not Path(directory,d).is_symlink()]
 for name in names:
  p=Path(directory,name)
  if p.is_symlink():continue
  if p.suffix not in ['.py','.ipynb','.sh','.json'] and name not in ['z_stats.pt','ego_trajs.npy','trajectory_vae_8d_best.pth']:continue
  s=p.stat()
  if name in ['z_stats.pt','ego_trajs.npy','trajectory_vae_8d_best.pth']:
   artifacts.append(dict(path=str(p),bytes=s.st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),mtime_ns=s.st_mtime_ns));continue
  if s.st_size>1500000:continue
  if p.suffix=='.json' and not any(w in name.lower() for w in ['manifest','training_contract','reference','exclusions','provenance']):continue
  text=p.read_text(errors='replace')
  if p.suffix=='.ipynb':
   try:text='\n'.join(''.join(c.get('source',[])) for c in json.loads(text).get('cells',[]) if c.get('cell_type')=='code')
   except ValueError:continue
  if p.suffix=='.json':
   if not re.search(r'trajectory_vae|z_stats',text):continue
   # Only retain fields that are provenance, not evaluation results.
   try:d=json.loads(text)
   except ValueError:continue
   matches.append(dict(path=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),kind='manifest',metadata={k:v for k,v in d.items() if re.search(r'train.*record|training.*source|historical|vae|z_stats|limitation|exclusion_scope',k,re.I)}));continue
  if not ('torch.save' in text and re.search(r'z_stats|z_mean|z_std|\bmean\b',text) and 'std' in text):continue
  snippets=[]
  for i,line in enumerate(text.splitlines()):
   if re.search(r'torch.save|z_stats|source.*manifest|training_data_sha',line) and not re.search(r'password|secret|api_key',line,re.I):snippets.append(dict(line=i+1,text=line))
  matches.append(dict(path=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),kind='source',snippets=snippets))
out=dict(host=socket.gethostname(),UTC=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),artifacts=artifacts,matches=matches,errors=errors,raw_data_directories_excluded=sorted(excluded),new_recording_access=False,sealed_test_access=False,model_forward=False,training=False)
path=root/'source_provenance_followup_v2';path.mkdir(exist_ok=True)
(path/'SERVER_HISTORICAL_SOURCE_PROBE.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
print('HISTORICAL_SOURCE_PROBE',len(artifacts),'artifacts',len(matches),'source candidates','new/sealed untouched')
