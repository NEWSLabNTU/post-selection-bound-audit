"""WSL mini metadata and training text only; no cache deserialization or model imports."""
import os,sys,json,hashlib,sqlite3,re,csv
from pathlib import Path
os.nice(19);sys.dont_write_bytecode=True
O=Path('outputs/time_source_audit_v1');I=O/'inputs/local_training';I.mkdir(parents=True,exist_ok=True)
R=[];D=[];E=[]
mini=set(json.loads(Path('outputs/local_source_scope_audit_v3/OFFICIAL_MINI_CATALOG.json').read_text())['recordings'])
def source(p,label):
 if not p.is_file():return
 b=p.read_bytes();(I/label).write_bytes(b);R.append(dict(path=str(p),sha256=hashlib.sha256(b).hexdigest(),bytes=len(b),kind='training_source'))
roots=[Path('/home/thsxw/Wayformer-NuPlan-master (1)/Wayformer-NuPlan-master'),Path('/home/thsxw/real-Skillformer-master/real-Skillformer-master')]
for idx,root in enumerate(roots):
 for rel in ['train_wf.py','Wayformer/wf_dataset.py','Wayformer/wayformer_config.py','config/wayformer.1.json','output/wayformer.1/version_0/hparams.yaml']:
  source(root/rel,('WF' if idx==0 else 'SF_historical')+'_'+rel.replace('/','_'))
raw=Path('/home/thsxw/Wayformer-Nuplan-dataset/nuplan-v1.1/mini')
if not raw.exists():E.append('Declared mini path missing: '+str(raw))
else:
 for p in sorted(raw.rglob('*.db')):
  match=re.match(r'^(.*_veh-\d+)_\d+_\d+$',p.stem)
  if not match or match.group(1) not in mini:raise RuntimeError('Non-mini database refused '+str(p))
  con=sqlite3.connect(p.resolve().as_uri()+'?mode=ro',uri=True)
  try:
   lo,hi,n=con.execute('SELECT min(timestamp),max(timestamp),count(*) FROM lidar_pc').fetchone()
   group=match.group(1);D.append(dict(path=str(p),recording=group,earliest_lidar_us=lo,latest_lidar_us=hi,lidar_rows=n,duration_s=(hi-lo)/1e6,bytes=p.stat().st_size))
   R.append(dict(path=str(p),sha256='NOT_COMPUTED: timestamp-only SQLite access',bytes=p.stat().st_size,kind='mini_timestamp_metadata'))
  finally:con.close()
out=dict(WSL='Ubuntu-22.04',training_roots=[str(p) for p in roots],mini_db_count=len(D),mini_recordings=len({r['recording'] for r in D}),durations=D,errors=E,model_forward=False,cache_deserialization=False,sealed_access=False)
(O/'LOCAL_MINI_METADATA.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
with (O/'LOCAL_FILES_READ.csv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=['path','sha256','bytes','kind']);w.writeheader();w.writerows(R)
print(json.dumps({k:v for k,v in out.items() if k!='durations'},ensure_ascii=False))
