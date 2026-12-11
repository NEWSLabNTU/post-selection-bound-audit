"""Read the two user-designated complete local project roots; no model imports."""
import datetime,hashlib,json,os,re
from pathlib import Path
roots=[Path('/home/thsxw/Wayformer-NuPlan-master (1)'),Path('/home/thsxw/real-Skillformer-master')]
exclude={'.git','node_modules','venv','.venv','site-packages','envs','maps','sensor_blobs','nuplan-v1.1','nuplan-devkit','__pycache__','processed_data'}
files=[];hits=[];errors=[]
pattern=re.compile(r'z_stats|z_mean|z_std|ego_trajs|npy_path|trajectory_vae|DATA_PATH|data_root|dataset_root|train.*recording|source.*recording',re.I)
secret=re.compile(r'password|passwd|secret|api[_-]?key|access[_-]?token|sshpass',re.I)
for root in roots:
 for directory,dirs,names in os.walk(root,followlinks=False,onerror=lambda e:errors.append(str(e))):
  dirs[:]=[x for x in dirs if x not in exclude and not Path(directory,x).is_symlink() and 'sealed' not in x.lower()]
  for name in names:
   p=Path(directory,name)
   if p.is_symlink() or p.suffix.lower()=='.db':continue
   ext=p.suffix.lower()
   if ext not in {'.py','.ipynb','.sh','.md','.txt','.log','.json','.yaml','.yml','.csv','.npy','.pkl','.pt','.pth','.ckpt','.bak','.gz','.zip'}:continue
   s=p.stat();row=dict(path=str(p),relative_path=p.relative_to(root).as_posix(),root=str(root),bytes=s.st_size,mtime_ns=s.st_mtime_ns)
   if s.st_size<2000000 and ext not in {'.pkl','.pt','.pth','.ckpt','.gz','.zip'}:row['SHA256']=hashlib.sha256(p.read_bytes()).hexdigest()
   files.append(row)
   if ext in {'.npy','.pkl','.pt','.pth','.ckpt','.gz','.zip'} or s.st_size>2000000:continue
   # Audit outputs are secondary evidence, never passed off as original training logs.
   text=p.read_text(encoding='utf-8',errors='replace')
   if ext=='.ipynb':
    try:text='\n'.join(''.join(c.get('source',[])) for c in json.loads(text).get('cells',[]) if c.get('cell_type')=='code')
    except ValueError:continue
   lines=text.splitlines();snippets=[]
   for i,line in enumerate(lines):
    if pattern.search(line) and not secret.search(line):
     context=[x for x in lines[max(0,i-2):min(len(lines),i+4)] if not secret.search(x)]
     snippets.append(dict(line=i+1,context='\n'.join(context)))
   if snippets:hits.append(dict(path=str(p),root=str(root),bytes=s.st_size,SHA256=hashlib.sha256(p.read_bytes()).hexdigest(),snippets=snippets))
print(json.dumps(dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),roots=[str(x) for x in roots],includes_parent_directories=True,files=files,source_snippets=hits,errors=errors,new_or_sealed_data_access=False,model_import=False,model_forward=False,training=False),ensure_ascii=False))
