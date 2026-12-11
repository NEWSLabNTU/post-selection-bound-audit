"""Read deployment compatibility and resource facts; never imports the SDK."""
import base64,hashlib,json,subprocess
from pathlib import Path
R=Path(__file__).resolve().parent
source=r'''import ast,base64,datetime,hashlib,importlib.util,json,pathlib,shutil,subprocess,sys
gpu=subprocess.run(['nvidia-smi'],capture_output=True,text=True,check=True)
spec=importlib.util.find_spec('matplotlib')
assert spec and spec.submodule_search_locations
font=pathlib.Path(list(spec.submodule_search_locations)[0])/'font_manager.py'
paths={'subprocess':pathlib.Path(subprocess.__file__),'font_manager':font}
rows=[]
for role,p in paths.items():
 b=p.read_bytes();tree=ast.parse(b)
 calls=[]
 for n in ast.walk(tree):
  if isinstance(n,ast.Call):
   name=n.func.id if isinstance(n.func,ast.Name) else n.func.attr if isinstance(n.func,ast.Attribute) else ''
   if name in ('_fork_exec','check_output'):
    calls.append({'line':n.lineno,'name':name,'positional_argument_count':len(n.args),'keyword_count':len(n.keywords),'source':ast.get_source_segment(b.decode(),n)})
 rows.append({'role':role,'path':str(p),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b),'base64':base64.b64encode(b).decode(),'calls':calls})
print(json.dumps({'server_time':datetime.datetime.now().astimezone().isoformat(),'python':sys.version,'executable':sys.executable,'nvidia_smi':gpu.stdout,'free_bytes':shutil.disk_usage('/mnt/disk1/thsxw/unitraj_av2_v1').free,'meminfo':pathlib.Path('/proc/meminfo').read_text(),'sources':rows,'remote_writes':False,'sdk_imported':False}),flush=True)
'''
ssh=['ssh','-i',r'C:\Users\12254\.ssh\id_ed25519','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o',r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts','-o','HostKeyAlgorithms=ssh-ed25519','-o','ConnectTimeout=15','thsxw@10.4.42.243','/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -']
r=subprocess.run(ssh,input=source.encode(),capture_output=True)
for name,b in [('PREFLIGHT_RAW.json',r.stdout),('PREFLIGHT.stderr',r.stderr)]:
 with (R/name).open('xb') as f:f.write(b)
if r.returncode:raise SystemExit(r.returncode)
data=json.loads(r.stdout)
for row in data['sources']:
 b=base64.b64decode(row.pop('base64'));assert hashlib.sha256(b).hexdigest()==row['sha256']
 with (R/(row['role']+'.py.source')).open('xb') as f:f.write(b)
with (R/'PREFLIGHT.json').open('x',encoding='utf-8') as f:json.dump(data,f,indent=2)
print(json.dumps({k:data[k] for k in ['server_time','python','free_bytes','sources']},indent=2))
