import base64,datetime,hashlib,json,subprocess
from pathlib import Path
R=Path(__file__).resolve().parent
SSH=['ssh','-i',r'C:\Users\12254\.ssh\id_ed25519','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o',r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts','-o','HostKeyAlgorithms=ssh-ed25519','-o','ConnectTimeout=15','thsxw@10.4.42.243']
code=r'''
import base64,hashlib,json,os,stat,subprocess,time
from pathlib import Path
gpu=subprocess.run(['nvidia-smi'],capture_output=True,text=True,check=True)
base=Path('/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/src/nuplan-devkit/nuplan')
relative=['database/common/blob_store/creator.py','database/common/blob_store/local_store.py','database/common/blob_store/blob_store.py','database/common/blob_store/cache_store.py','common/maps/nuplan_map/nuplan_map.py']
out={'server_date':subprocess.check_output(['date','--iso-8601=ns'],text=True).strip(),'observed_ns':time.time_ns(),'nvidia_smi':gpu.stdout,'sources':[],'server_write_actions':0,'sdk_imported':False,'map_files':[],'manifest_candidates':[]}
for rel in relative:
 p=base/rel
 if not p.is_file():out['sources'].append({'path':str(p),'missing':True});continue
 b=p.read_bytes();assert len(b)<256*1024
 out['sources'].append({'path':str(p),'relative_path':rel,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'base64':base64.b64encode(b).decode()})
root=Path('/mnt/disk1/thsxw/unitraj_av2_v1/data/raw/nuplan/maps/extracted/nuplan-maps-v1.0')
vp=root/'nuplan-maps-v1.0.json';vb=vp.read_bytes();assert len(vb)<1024*1024
version=json.loads(vb);out['version_json']={'path':str(vp),'sha256':hashlib.sha256(vb).hexdigest(),'bytes':len(vb),'base64':base64.b64encode(vb).decode()}
for city in ['sg-one-north','us-ma-boston','us-nv-las-vegas-strip','us-pa-pittsburgh-hazelwood']:
 v=version[city]['version'];p=root/city/str(v)/'map.gpkg'
 row={'city':city,'version':v,'path':str(p),'content_hashed':False}
 try:
  s=p.lstat();row.update(exists=True,mode=s.st_mode,regular_file=stat.S_ISREG(s.st_mode),symlink=stat.S_ISLNK(s.st_mode),uid=s.st_uid,gid=s.st_gid,logical_bytes=s.st_size,allocated_bytes=s.st_blocks*512,mtime_ns=s.st_mtime_ns,ctime_ns=s.st_ctime_ns,readable_access=os.access(p,os.R_OK))
  if row['regular_file'] and not row['symlink']:
   fd=os.open(str(p),os.O_RDONLY);os.close(fd);row['readonly_open_close_succeeded']=True
 except OSError as exc:row['error']=repr(exc)
 out['map_files'].append(row)
# Only shallow names/metadata at the map root and its existing two parents;
# no data-tree traversal or map-content reads.
for directory in [root,root.parent,root.parent.parent]:
 for p in sorted(directory.iterdir()):
  if p.is_file() and any(t in p.name.lower() for t in ('sha','checksum','manifest','audit','integrity')):
   out['manifest_candidates'].append({'path':str(p),'bytes':p.stat().st_size})
print(json.dumps(out))
'''
q=subprocess.run(SSH+['/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python -B -'],input=code.encode(),capture_output=True,timeout=60)
assert q.returncode==0,q.stderr.decode()
doc=json.loads(q.stdout);doc['local_finished_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat()
(R/'source').mkdir()
for item in doc['sources']:
 if 'base64' not in item:continue
 b=base64.b64decode(item.pop('base64'));assert hashlib.sha256(b).hexdigest()==item['sha256']
 p=R/'source'/item['relative_path'];p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('xb') as f:f.write(b)
 item['local_path']=p.relative_to(R).as_posix()
item=doc['version_json'];b=base64.b64decode(item.pop('base64'))
with (R/'nuplan-maps-v1.0.json').open('xb') as f:f.write(b)
with (R/'CHAIN_EVIDENCE.json').open('x',encoding='utf-8') as f:json.dump(doc,f,indent=2)
print(json.dumps({k:v for k,v in doc.items() if k!='nvidia_smi'},indent=2))
