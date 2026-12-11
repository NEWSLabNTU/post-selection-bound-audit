import base64,hashlib,json,subprocess
from pathlib import Path
R=Path(__file__).resolve().parent
SSH=['ssh','-i',r'C:\Users\12254\.ssh\id_ed25519','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o',r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts','-o','HostKeyAlgorithms=ssh-ed25519','-o','ConnectTimeout=15','thsxw@10.4.42.243']
code=r'''
import base64,hashlib,json,os,subprocess
from pathlib import Path
gpu=subprocess.run(['nvidia-smi'],capture_output=True,text=True,check=True)
base=Path('/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/src/ScenarioNet/scenarionet/converter/nuplan')
out={'server_date':subprocess.check_output(['date','--iso-8601=ns'],text=True).strip(),'nvidia_smi':gpu.stdout,'sdk_imported':False,'server_write_actions':0,'sources':[]}
for rel in ['utils.py','block_utils/route_utils.py']:
 p=base/rel;b=p.read_bytes();assert len(b)<256*1024
 out['sources'].append({'path':str(p),'relative_path':rel,'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b),'base64':base64.b64encode(b).decode()})
store=os.environ.get('NUPLAN_DATA_STORE');cache=os.environ.get('NUPLAN_CACHE_FROM_S3')
out['current_readonly_ssh_configuration']={'scope':'CURRENT_READONLY_SSH_NOT_DEAD_WORKER_ENVIRONMENT','NUPLAN_DATA_STORE_set':store is not None,'NUPLAN_DATA_STORE':store if store in ('local','http','s3',None) else 'UNRECOGNIZED_VALUE_NOT_EXPOSED','NUPLAN_CACHE_FROM_S3_set':cache is not None,'NUPLAN_CACHE_FROM_S3':cache if cache in ('true','false','True','False','TRUE','FALSE',None) else 'UNRECOGNIZED_VALUE_NOT_EXPOSED','remote_urls_or_credentials_read':False}
print(json.dumps(out))
'''
q=subprocess.run(SSH+['/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python -B -'],input=code.encode(),capture_output=True,timeout=60)
assert q.returncode==0,q.stderr.decode();doc=json.loads(q.stdout)
for item in doc['sources']:
 b=base64.b64decode(item.pop('base64'));assert hashlib.sha256(b).hexdigest()==item['sha256']
 p=R/'source/scenarionet'/item['relative_path'];p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('xb') as f:f.write(b)
 item['local_path']=p.relative_to(R).as_posix()
with (R/'VECTOR_BINDING_EVIDENCE.json').open('x',encoding='utf-8') as f:json.dump(doc,f,indent=2)
print(json.dumps({k:v for k,v in doc.items() if k!='nvidia_smi'},indent=2))
