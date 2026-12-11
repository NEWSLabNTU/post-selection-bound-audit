"""Read only the two exact source files named by runtime evidence."""
import datetime,hashlib,json,subprocess
from pathlib import Path
root=Path(__file__).resolve().parent
remote=r'''
import hashlib,json,subprocess
from pathlib import Path
gpu=subprocess.run(['nvidia-smi'],capture_output=True,text=True,check=True)
base=Path('/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/lib/python3.9')
paths=[base/'site-packages/torch/distributed/nn/jit/instantiator.py',base/'tempfile.py']
files={}
for p in paths:
    b=p.read_bytes();files[str(p)]={'sha256':hashlib.sha256(b).hexdigest(),'text':b.decode()}
print(json.dumps({'nvidia_smi':gpu.stdout,'server_date':subprocess.check_output(['date','--iso-8601=ns'],text=True).strip(),'files':files},sort_keys=True))
'''
args=['ssh','-i',r'C:\Users\12254\.ssh\id_ed25519','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o',r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts','-o','HostKeyAlgorithms=ssh-ed25519','-o','ConnectTimeout=15','thsxw@10.4.42.243','/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python -B -']
p=subprocess.run(args,input=remote.encode(),capture_output=True,timeout=45)
out=root/'owner_source';out.mkdir()
(out/'RAW.json').write_bytes(p.stdout);(out/'SSH.stderr').write_bytes(p.stderr)
assert p.returncode==0,p.stderr.decode()
r=json.loads(p.stdout)
for path,v in r['files'].items():
    b=v['text'].encode();assert hashlib.sha256(b).hexdigest()==v['sha256'];(out/Path(path).name).write_bytes(b)
print(json.dumps({path:v['sha256'] for path,v in r['files'].items()},indent=2))
