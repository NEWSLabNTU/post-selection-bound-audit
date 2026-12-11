"""CL535 read-only 241 commands; first nvidia-smi, then saved script via stdin."""
from pathlib import Path
import hashlib,json,subprocess,time
C=Path(__file__).resolve().parent;R=C/'records'
SSH=r'C:\Windows\System32\OpenSSH\ssh.exe'
TARGET='thsxw@10.4.42.241'
PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
OPTIONS=['-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=20']
def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def save(name,value):
 with (R/name).open('x',encoding='utf-8') as stream:json.dump(value,stream,indent=2)
before={str(path):sha(path) for path in (Path(__file__),C/'environment_query.py')}
save('environment.before.json',dict(at=time.time(),scripts=before));rc=1
try:
 for name,remote,data in [('environment_nvidia_smi','nvidia-smi',None),('environment_raw','nice -n 19 ionice -c2 -n7 env PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 '+PY+' -B -',(C/'environment_query.py').read_bytes())]:
  argv=[SSH]+OPTIONS+[TARGET,remote]
  save(name+'.argv.json',dict(argv=argv,stdin_script=None if data is None else str(C/'environment_query.py')))
  with (R/(name+'.stdout.txt')).open('xb') as out,(R/(name+'.stderr.txt')).open('xb') as err:
   result=subprocess.run(argv,input=data,stdout=out,stderr=err,timeout=90)
  save(name+'.exit.json',dict(rc=result.returncode,at=time.time()))
  if result.returncode:raise RuntimeError(name+' rc='+str(result.returncode))
 rc=0
finally:
 after={path:sha(path) for path in before}
 save('environment.after.json',dict(at=time.time(),rc=rc,scripts=after,unchanged=before==after))
assert before==after
print((R/'environment_raw.stdout.txt').read_text(encoding='utf-8'))
