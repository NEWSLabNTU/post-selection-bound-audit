"""Read historical project artifacts only; no new-data directory or model import."""
import os,json,hashlib,re,time
from pathlib import Path
roots=[Path('/home/thsxw/Wayformer-NuPlan-master (1)/Wayformer-NuPlan-master'),Path('/home/thsxw/real-Skillformer-master/real-Skillformer-master'),Path('/home/thsxw/real-Skillformer')]
excluded={'.git','node_modules','venv','.venv','__pycache__','wandb','site-packages','nuplan','nuplan-v1.1','maps','sensor_blobs','deps'}
files=[];code=[];commands=[]
for root in roots:
 for directory,dirs,names in os.walk(root,followlinks=False):
  dirs[:]=[d for d in dirs if d not in excluded and not Path(directory,d).is_symlink()]
  for name in names:
   p=Path(directory,name)
   if p.is_symlink():continue
   s=p.stat();ext=p.suffix.lower()
   if ext in {'.pt','.pth','.npy','.pkl','.csv','.log','.json','.yaml','.ckpt'} or name.startswith('events.out.tfevents'):
    row=dict(path=str(p),bytes=s.st_size,mtime_ns=s.st_mtime_ns)
    if s.st_size<1500000 and ext not in {'.pt','.pth','.ckpt'}:row['sha256']=hashlib.sha256(p.read_bytes()).hexdigest()
    files.append(row)
   if ext in {'.py','.ipynb','.sh'} and s.st_size<2000000:
    text=p.read_text(errors='replace')
    if ext=='.ipynb':
     try:text='\n'.join(''.join(c.get('source',[])) for c in json.loads(text).get('cells',[]) if c.get('cell_type')=='code')
     except ValueError:continue
    lines=text.splitlines();matches=[]
    for i,line in enumerate(lines):
     if re.search(r'z_stats|ego_trajs|npy_path|z_mean|z_std|trajectory_vae|training_manifest|training_data_sha',line):
      if re.search(r'password|secret|api_key|access_token',line,re.I):continue
      matches.append(dict(line=i+1,context='\n'.join(lines[max(0,i-2):min(len(lines),i+4)])))
    if matches:code.append(dict(path=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),matches=matches))
# Only retain directly relevant invocation lines, never return unrelated shell history.
for name in ['.bash_history','.zsh_history']:
 p=Path('/home/thsxw')/name
 if not p.exists():continue
 matches=[]
 for line in p.read_text(errors='replace').splitlines():
  if re.search(r'(python|python3).*\b(train_VAE\.py|train_wf\.py|compute_z[^ ]*\.py|.*z_stats.*\.py)',line) and not re.search(r'password|secret|token|ssh|curl|wget|export',line,re.I):matches.append(line)
 commands.append(dict(path=str(p),relevant_training_commands=matches))
print(json.dumps(dict(UTC=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),roots=[str(x) for x in roots],files=files,source_matches=code,training_invocations=commands,new_data_access=False,model_import=False,model_forward=False,training=False),ensure_ascii=False))
