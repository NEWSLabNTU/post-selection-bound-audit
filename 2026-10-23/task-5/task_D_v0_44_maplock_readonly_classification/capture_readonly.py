import base64,datetime,hashlib,json,subprocess
from pathlib import Path
R=Path(__file__).resolve().parent
SSH=['ssh','-i',r'C:\Users\12254\.ssh\id_ed25519','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o',r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts','-o','HostKeyAlgorithms=ssh-ed25519','-o','ConnectTimeout=15','thsxw@10.4.42.243']
code=r'''
import base64,hashlib,json,os,stat,subprocess,time
from pathlib import Path
gpu=subprocess.run(['nvidia-smi'],capture_output=True,text=True,check=True)
prefix=Path('/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/src/nuplan-devkit/nuplan')
paths=[prefix/'database/maps_db/gpkg_mapsdb.py',prefix/'common/maps/nuplan_map/map_factory.py']
out={'server_date':subprocess.check_output(['date','--iso-8601=ns'],text=True).strip(),'observed_ns':time.time_ns(),'nvidia_smi':gpu.stdout,'sources':[],'server_write_actions':0,'sdk_imported':False}
for p in paths:
 b=p.read_bytes();assert len(b)<256*1024
 out['sources'].append({'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'base64':base64.b64encode(b).decode()})
lock=Path('/mnt/disk1/thsxw/unitraj_av2_v1/data/raw/nuplan/maps/extracted/nuplan-maps-v1.0/.maplocks')
def meta(p):
 s=p.lstat();return {'name':p.name,'mode':s.st_mode,'uid':s.st_uid,'gid':s.st_gid,'inode':s.st_ino,'size':s.st_size,'allocated_bytes':s.st_blocks*512,'mtime_ns':s.st_mtime_ns,'ctime_ns':s.st_ctime_ns,'symlink':stat.S_ISLNK(s.st_mode)}
try:
 info=meta(lock);out['maplocks']={'path':str(lock),'exists_now':True,'stat':info,'historical_pretest_existence_proven':False,'entries':[]}
 if stat.S_ISDIR(info['mode']) and not info['symlink']:
  with os.scandir(lock) as entries:
   for i,e in enumerate(entries):
    if i>=128:out['maplocks']['listing_truncated']=True;break
    try:out['maplocks']['entries'].append(meta(Path(e.path)))
    except OSError as exc:out['maplocks']['entries'].append({'name':e.name,'error':repr(exc)})
except FileNotFoundError:out['maplocks']={'path':str(lock),'exists_now':False,'historical_pretest_existence_proven':False}
except OSError as exc:out['maplocks']={'path':str(lock),'error':repr(exc),'historical_pretest_existence_proven':False}
print(json.dumps(out))
'''
started=datetime.datetime.now(datetime.timezone.utc).isoformat()
q=subprocess.run(SSH+['/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python -B -'],input=code.encode(),capture_output=True,timeout=60)
if q.returncode:
 with (R/'CAPTURE_ERROR.json').open('x') as f:json.dump({'returncode':q.returncode,'stderr':q.stderr.decode(errors='replace'),'retry':False},f,indent=2)
 raise SystemExit(q.returncode)
doc=json.loads(q.stdout);doc['local_started_utc']=started;doc['local_finished_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat()
(R/'source').mkdir()
for item in doc['sources']:
 b=base64.b64decode(item.pop('base64'));assert hashlib.sha256(b).hexdigest()==item['sha256']
 target=R/'source'/Path(item['path']).name
 with target.open('xb') as f:f.write(b)
 item['local_path']=str(target.relative_to(R))
with (R/'READONLY_EVIDENCE.json').open('x',encoding='utf-8') as f:json.dump(doc,f,indent=2)
print(json.dumps({k:v for k,v in doc.items() if k!='nvidia_smi'},indent=2))
