import base64,hashlib,json,subprocess
from pathlib import Path
R=Path(__file__).resolve().parent
SSH=['ssh','-i',r'C:\Users\12254\.ssh\id_ed25519','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o',r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts','-o','HostKeyAlgorithms=ssh-ed25519','-o','ConnectTimeout=15','thsxw@10.4.42.243']
code=r'''
import base64,hashlib,json,subprocess
from pathlib import Path
g=subprocess.run(['nvidia-smi'],capture_output=True,text=True,check=True)
r=Path('/mnt/disk1/thsxw/unitraj_av2_v1/isolation/d41_life_a1');files=[]
allowed=list((r/'reports').glob('*'))+list((r/'regular').glob('*.json'))+list((r/'regular/run').glob('*.json'))+list((r/'regular/run/isolated-full151-plus1').glob('*'))
for p in sorted(set(allowed)):
 if not p.is_file():continue
 assert p.stat().st_size<4*1024**2,p
 b=p.read_bytes();files.append({'relative_path':p.relative_to(r).as_posix(),'sha256':hashlib.sha256(b).hexdigest(),'data':base64.b64encode(b).decode()})
print(json.dumps({'files':files,'date':subprocess.check_output(['date','--iso-8601=ns'],text=True).strip()}))
'''
q=subprocess.run(SSH+['/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python -B -'],input=code.encode(),capture_output=True,timeout=90)
assert q.returncode==0,q.stderr.decode();doc=json.loads(q.stdout);out=R/'server_evidence';out.mkdir()
for v in doc['files']:
 b=base64.b64decode(v.pop('data'));assert hashlib.sha256(b).hexdigest()==v['sha256'];p=out/v['relative_path'];p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('xb') as f:f.write(b)
with (R/'EVIDENCE_TRANSFER.json').open('x') as f:json.dump(doc,f,indent=2)
path=out/'regular/run/isolated-full151-plus1/dispatch.stderr'
print(path.read_text() if path.exists() else 'NO DISPATCH STDERR')
print((out/'reports/LIFECYCLE_RESULT.json').read_text() if (out/'reports/LIFECYCLE_RESULT.json').exists() else 'FINAL NOT PRESENT')
