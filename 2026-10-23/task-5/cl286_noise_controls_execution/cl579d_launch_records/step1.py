from pathlib import Path
import hashlib,json,subprocess,time,shutil
C=Path(__file__).resolve().parent;R=C/'records';P=C.parent/'amendment04_revision09_cl579a_n_r2c'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,v):
 with p.open('x',encoding='utf-8') as f:json.dump(v,f,indent=2)
before={str(p):sha(p) for p in (Path(__file__),C/'server_readonly.py')};save(R/'step1.before.json',before)
free=shutil.disk_usage(C.parent).free;save(R/'local_readings.json',dict(at=time.time(),free_bytes=free,expected_minimum=80000000000,package_entries=[p.name for p in P.iterdir()]))
assert free>=80000000000 and not (P/'n_resume_records_cl579a').exists() and not (P/'APPROVAL_N_R2C_01.json').exists()
ssh=[r'C:\Windows\System32\OpenSSH\ssh.exe','-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=30','thsxw@10.4.42.241']
for label,command,data in [('00_nvidia','nvidia-smi',None),('01_readonly','/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -',(C/'server_readonly.py').read_bytes())]:
 save(R/(label+'.before.json'),dict(argv=ssh+[command],at=time.time()))
 with (R/(label+'.stdout.txt')).open('xb') as out,(R/(label+'.stderr.txt')).open('xb') as err:
  result=subprocess.run(ssh+[command],input=data,stdout=out,stderr=err,timeout=120,creationflags=subprocess.CREATE_NO_WINDOW)
 save(R/(label+'.after.json'),dict(rc=result.returncode,expected=0,at=time.time()));assert result.returncode==0
observed=json.loads((R/'01_readonly.stdout.txt').read_bytes());save(R/'STEP1.json',dict(observed=observed,expected=dict(cl308_processes=[],root_exists=False)))
assert observed==dict(cl308_processes=[],root_exists=False)
save(R/'step1.after.json',dict(scripts={p:sha(Path(p)) for p in before},unchanged=all(sha(Path(p))==h for p,h in before.items())))
print(json.dumps(observed))
