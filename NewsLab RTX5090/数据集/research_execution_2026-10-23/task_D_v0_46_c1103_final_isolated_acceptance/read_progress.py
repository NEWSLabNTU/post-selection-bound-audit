import datetime,json,subprocess
from pathlib import Path
R=Path(__file__).resolve().parent
SSH=['ssh','-i',r'C:\Users\12254\.ssh\id_ed25519','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o',r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts','-o','HostKeyAlgorithms=ssh-ed25519','-o','ConnectTimeout=15','thsxw@10.4.42.243']
code=r'''
import json,subprocess
from pathlib import Path
g=subprocess.run(['nvidia-smi'],capture_output=True,text=True,check=True)
r=Path('/mnt/disk1/thsxw/unitraj_av2_v1/isolation/d46_final_a1');out={'date':subprocess.check_output(['date','--iso-8601=ns'],text=True).strip(),'nvidia_smi':g.stdout,'files':{}}
for name in ['reports/LIFECYCLE_RESULT.json','reports/lifecycle_controller.stdout','reports/lifecycle_controller.stderr','reports/lifecycle_actual_D_CLI.stderr','regular/run/FAILED.json','regular/run/FINAL.json','regular/final_status.json']:
 p=r/name
 if p.exists():out['files'][name]=p.read_text()[-24000:]
p=r/'reports/LIFECYCLE_LAUNCH.json'
if p.exists():
 launch=json.loads(p.read_text());stat=Path('/proc',str(launch['pid']),'stat');out['controller_stat']=stat.read_text() if stat.exists() else 'ABSENT'
print(json.dumps(out))
'''
started=datetime.datetime.now(datetime.timezone.utc).isoformat()
q=subprocess.run(SSH+['/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python -B -'],input=code.encode(),capture_output=True,timeout=60)
target=R/('PROGRESS_'+datetime.datetime.now().strftime('%Y%m%d_%H%M%S')+'.json')
with target.open('xb') as f:f.write(q.stdout)
assert q.returncode==0,q.stderr.decode();doc=json.loads(q.stdout);doc.pop('nvidia_smi');doc['local_started_utc']=started;print(json.dumps(doc,indent=2))
