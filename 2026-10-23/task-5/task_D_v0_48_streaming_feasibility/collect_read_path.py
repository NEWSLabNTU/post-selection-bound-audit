"""Resolve source paths without importing SDK modules; read only two source files."""
import base64, hashlib, json, subprocess, sys
from pathlib import Path
R=Path(__file__).resolve().parent
tag=sys.argv[1]
source='''import base64,datetime,hashlib,importlib.util,importlib.metadata,json,pathlib,subprocess,sys
p=subprocess.run(['nvidia-smi'],capture_output=True,text=True,check=True)
print(json.dumps({'kind':'preflight','server_time':datetime.datetime.now().astimezone().isoformat(),'nvidia_smi':p.stdout}),flush=True)
for package,relative in SOURCE_FILES:
 s=importlib.util.find_spec(package)
 if not s or not s.submodule_search_locations:raise RuntimeError('source package cannot be statically resolved: '+package)
 roots=list(s.submodule_search_locations)
 if len(roots)!=1:raise RuntimeError('ambiguous source root')
 f=pathlib.Path(roots[0])/relative;b=f.read_bytes()
 print(json.dumps({'kind':'source','path':str(f),'relative_path':package+'/'+relative,'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b),'base64':base64.b64encode(b).decode()}),flush=True)
versions={}
for name in ['numpy','torch','h5py','scipy','omegaconf']:
 versions[name]=importlib.metadata.version(name)
print(json.dumps({'kind':'versions','python':sys.version,'executable':sys.executable,'distributions':versions}),flush=True)
'''
files=[('metadrive','scenario/utils.py'),('metadrive','type.py')] if len(sys.argv)>2 else [('scenarionet','common_utils.py'),('metadrive','scenario/scenario_description.py')]
source='SOURCE_FILES='+repr(files)+'\n'+source
ssh=['ssh','-i',r'C:\Users\12254\.ssh\id_ed25519','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o',r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts','-o','HostKeyAlgorithms=ssh-ed25519','-o','ConnectTimeout=15','thsxw@10.4.42.243','/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -']
r=subprocess.run(ssh,input=source.encode(),capture_output=True)
with (R/(tag+'.jsonl')).open('xb') as f:f.write(r.stdout)
with (R/(tag+'.stderr')).open('xb') as f:f.write(r.stderr)
if r.returncode:raise SystemExit(r.returncode)
index=[]
for line in r.stdout.splitlines():
 row=json.loads(line)
 if row['kind']=='source':
  b=base64.b64decode(row.pop('base64'));assert hashlib.sha256(b).hexdigest()==row['sha256']
  dest=R/'sources'/row['relative_path'];dest.parent.mkdir(parents=True,exist_ok=True)
  with dest.open('xb') as f:f.write(b)
 index.append(row)
with (R/(tag+'_INDEX.json')).open('x',encoding='utf-8') as f:json.dump({'exit_code':0,'records':index,'remote_writes':False,'sdk_imported':False},f,indent=2)
print(json.dumps([r for r in index if r['kind']!='preflight'],indent=2))
