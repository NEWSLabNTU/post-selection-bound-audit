"""Read installed module files without importing SDK or writing server files."""
import base64,datetime,hashlib,json,subprocess
from pathlib import Path
R=Path(__file__).resolve().parent
SSH=['ssh','-i',r'C:\Users\12254\.ssh\id_ed25519','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o',r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts','-o','HostKeyAlgorithms=ssh-ed25519','-o','ConnectTimeout=15','thsxw@10.4.42.243']
code=r'''
import base64,hashlib,importlib.util,json,subprocess
from pathlib import Path
gpu=subprocess.run(['nvidia-smi'],capture_output=True,text=True,check=True)
paths={'nuplan':['planning/scenario_builder/nuplan_db/nuplan_scenario.py','planning/scenario_builder/nuplan_db/nuplan_scenario_utils.py'], 'scenarionet':['converter/nuplan/utils.py']}
out={'server_time':subprocess.check_output(['date','--iso-8601=ns'],text=True).strip(),'nvidia_smi':gpu.stdout,'imports_sdk':False,'files':[]}
for module,rels in paths.items():
 spec=importlib.util.find_spec(module)
 assert spec and spec.submodule_search_locations
 root=Path(next(iter(spec.submodule_search_locations)))
 for rel in rels:
  p=root/rel;b=p.read_bytes();out['files'].append({'module':module,'relative_path':rel,'path':str(p),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b),'base64':base64.b64encode(b).decode()})
print(json.dumps(out))
'''
q=subprocess.run(SSH+['/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python -B -'],input=code.encode(),capture_output=True,timeout=90)
with (R/'SDK_CAPTURE.stderr').open('xb') as f:f.write(q.stderr)
assert q.returncode==0,q.stderr.decode()
out=json.loads(q.stdout);folder=R/'sdk_source';folder.mkdir()
for item in out['files']:
 b=base64.b64decode(item.pop('base64'));assert hashlib.sha256(b).hexdigest()==item['sha256']
 p=folder/(item['module']+'_'+Path(item['relative_path']).name)
 with p.open('xb') as f:f.write(b)
 item['local_path']=str(p)
out['local_capture_time']=datetime.datetime.now().astimezone().isoformat()
with (R/'SDK_SOURCE_MANIFEST.json').open('x') as f:json.dump(out,f,indent=2)
print(json.dumps({k:v for k,v in out.items() if k!='nvidia_smi'},indent=2))
