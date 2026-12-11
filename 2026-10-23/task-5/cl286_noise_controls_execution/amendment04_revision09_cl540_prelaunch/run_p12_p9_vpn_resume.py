"""First nvidia-smi, then the saved read-only query via stdin; no upload or retry."""
from pathlib import Path
import hashlib,json,subprocess,time
C=Path(__file__).resolve().parent;R=C/'records'
SSH=r'C:\Windows\System32\OpenSSH\ssh.exe';TARGET='thsxw@10.4.42.241'
PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,v):
    with (R/n).open('x',encoding='utf-8') as f:json.dump(v,f,indent=2)
scripts=[Path(__file__),C/'p12_p9_vpn_resume_query.py'];before={str(p):sha(p) for p in scripts}
save('p12_p9_vpn_resume.before.json',dict(at=time.time(),scripts=before));rc=1
try:
    for name,remote,data in [('p12_p9_vpn_resume_nvidia','nvidia-smi',None),('p12_p9_vpn_resume_query','nice -n 19 ionice -c2 -n7 env PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 '+PY+' -B -',(C/'p12_p9_vpn_resume_query.py').read_bytes())]:
        argv=[SSH,'-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=30',TARGET,remote]
        save(name+'.argv.json',dict(argv=argv,stdin_sha256=None if data is None else hashlib.sha256(data).hexdigest()))
        with (R/(name+'.stdout.txt')).open('xb') as out,(R/(name+'.stderr.txt')).open('xb') as err:proc=subprocess.run(argv,input=data,stdout=out,stderr=err)
        save(name+'.exit.json',dict(at=time.time(),rc=proc.returncode))
        print(json.dumps(dict(step=name,rc=proc.returncode)),flush=True)
        if proc.returncode:raise RuntimeError(name+' rc='+str(proc.returncode))
    rc=0
finally:
    after={str(p):sha(p) for p in scripts};save('p12_p9_vpn_resume.after.json',dict(at=time.time(),rc=rc,scripts=after,unchanged=before==after))
assert before==after
