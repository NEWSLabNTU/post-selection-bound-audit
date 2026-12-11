"""Audit explicit historical archives, reading metadata/source only, never execute."""
import datetime,hashlib,json,os,re,sys,tarfile
from pathlib import Path
if os.name=='nt':
 paths=sorted(Path('C:/Users/12254/Downloads').glob('*.tar.gz'))
else:
 paths=[Path('/home/thsxw/real-Skillformer-master/skillformer_cloud_transfer.tar.gz'),Path('/home/thsxw/real-Skillformer-master/skillformer_r2_cloud_minimal.tar.gz')]
secret=re.compile(r'password|passwd|secret|api[_-]?key|access[_-]?token|sshpass',re.I)
records=[]
def scope_fields(data):
 if isinstance(data,dict):
  return {k:v for k,v in data.items() if not secret.search(k) and re.search(r'train|val|data|source|origin|native|config|vae|z_stat|record|parent|log|path|sha|signature|scope|limitation|initial|manifest|evidence|sample',k,re.I) and not re.search(r'metric|gain|utility|result|ADE|loss|history',k,re.I)}
 return data if isinstance(data,list) and len(data)<200 else dict(type=type(data).__name__)
for path in paths:
 if not path.is_file():continue
 # No newly sealed/raw data archives are eligible even if later downloaded.
 if re.search(r'sealed|new_data|raw_data|nuplan.*(?:val|train|mini)',path.name,re.I):continue
 print('SOURCE_ARCHIVE_BEGIN',path.name,path.stat().st_size,file=sys.stderr,flush=True)
 members=[];evidence=[];errors=[]
 try:
  with tarfile.open(path,'r:gz') as tf:
   for m in tf:
    members.append(dict(name=m.name,bytes=m.size,mtime=m.mtime))
    if not m.isfile() or m.size>2500000 or re.search(r'(^|/)sealed[^/]*(/|$)',m.name,re.I):continue
    name=Path(m.name).name
    read_json=name.endswith('.json') and bool(re.search(r'manifest|contract|provenance|reference|exclusion|split_audit|cache_audit|source_audit|assets',name,re.I))
    read_source=name in ['train_VAE.py','train_wf.py','wf_dataset.py','wayformer_config.py'] or bool(re.search(r'(?:compute|make|save|fit|latent|z).*(?:stat|norm).*\.(py|sh|ipynb)$',name,re.I))
    read_log=name.endswith(('.txt','.log','.md')) and bool(re.search(r'train|vae|norm|stat|source|provenance',name,re.I))
    if not (read_json or read_source or read_log):continue
    raw=tf.extractfile(m).read();sha=hashlib.sha256(raw).hexdigest();text=raw.decode('utf-8',errors='replace')
    if read_json:
     try:d=json.loads(text)
     except ValueError:continue
     fields=scope_fields(d)
     evidence.append(dict(member=m.name,SHA256=sha,archive_member_mtime=m.mtime,kind='metadata',source_fields=fields))
    else:
     if name.endswith('.ipynb'):
      try:text='\n'.join(''.join(c.get('source',[])) for c in json.loads(text).get('cells',[]) if c.get('cell_type')=='code')
      except ValueError:continue
     lines=text.splitlines();hits=[]
     for i,line in enumerate(lines):
      if re.search(r'z_stats|z_mean|z_std|ego_trajs|npy_path|trajectory_vae|DATA_PATH|dataset|train.*record|source.*record|torch.save|np.save',line,re.I) and not secret.search(line):
       hits.append(dict(line=i+1,context='\n'.join(x for x in lines[max(0,i-2):min(len(lines),i+4)] if not secret.search(x))))
     evidence.append(dict(member=m.name,SHA256=sha,archive_member_mtime=m.mtime,kind='source_or_log',snippets=hits))
 except (OSError,tarfile.TarError) as e:errors.append(str(e))
 records.append(dict(path=str(path),bytes=path.stat().st_size,members=members,evidence=evidence,errors=errors))
 print('SOURCE_ARCHIVE_DONE',path.name,'members',len(members),'source_records',len(evidence),file=sys.stderr,flush=True)
print(json.dumps(dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),archives=records,raw_DB_arrays_or_model_weights_not_parsed=True,archive_code_never_executed=True,new_or_sealed_data_access=False,model_forward=False,training=False),ensure_ascii=False))
