"""Read only explicitly named deployed sources; no SDK import or remote files."""
import base64, hashlib, json, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent
REMOTE_ROOT = '/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch'
paths = sys.argv[2:] or ['unitraj/datasets/base_dataset.py', 'unitraj/datasets/autobot_dataset.py', 'unitraj/datasets/wayformer_dataset.py']
tag = sys.argv[1]
remote = '''import base64,datetime,hashlib,json,pathlib,subprocess
p=subprocess.run(['nvidia-smi'],capture_output=True,text=True,check=True)
print(json.dumps({'kind':'preflight','server_time':datetime.datetime.now().astimezone().isoformat(),'nvidia_smi':p.stdout}),flush=True)
root=pathlib.Path(ROOT)
for rel in PATHS:
 f=root/rel
 if f.is_dir():
  print(json.dumps({'kind':'inventory','path':str(f),'children':[x.name for x in f.iterdir()]}),flush=True)
  continue
 b=f.read_bytes()
 print(json.dumps({'kind':'source','path':str(f),'relative_path':rel,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'base64':base64.b64encode(b).decode()}),flush=True)
'''
source='ROOT='+repr(REMOTE_ROOT)+'\nPATHS='+repr(paths)+'\n'+remote
ssh=['ssh','-i',r'C:\Users\12254\.ssh\id_ed25519','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o',r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts','-o','HostKeyAlgorithms=ssh-ed25519','-o','ConnectTimeout=15','thsxw@10.4.42.243','/usr/bin/python3 -B -']
r=subprocess.run(ssh,input=source.encode(),capture_output=True)
with (ROOT/(tag+'.jsonl')).open('xb') as f:f.write(r.stdout)
with (ROOT/(tag+'.stderr')).open('xb') as f:f.write(r.stderr)
if r.returncode:raise SystemExit(r.returncode)
index=[]
for line in r.stdout.splitlines():
 row=json.loads(line)
 if row['kind']!='source':continue
 b=base64.b64decode(row.pop('base64'));assert hashlib.sha256(b).hexdigest()==row['sha256']
 dest=ROOT/'sources'/row['relative_path'];dest.parent.mkdir(parents=True,exist_ok=True)
 with dest.open('xb') as f:f.write(b)
 index.append(row)
with (ROOT/(tag+'_INDEX.json')).open('x',encoding='utf-8') as f:json.dump({'exit_code':r.returncode,'sources':index,'remote_files_written':False,'sdk_imported':False},f,indent=2)
print(json.dumps(index,indent=2))
