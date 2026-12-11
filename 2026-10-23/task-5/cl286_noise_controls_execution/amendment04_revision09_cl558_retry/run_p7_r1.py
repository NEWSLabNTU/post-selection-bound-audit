"""P7 single saved-script run; first nvidia-smi and retain raw output."""
from pathlib import Path
import hashlib,json,subprocess,time
C=Path(__file__).resolve().parent;R=C/'records'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,v):
    with (R/n).open('x',encoding='utf-8') as f:json.dump(v,f,indent=2)
scripts={str(p):sha(p) for p in C.glob('*p7*.py')};save('p7.before.json',dict(at=time.time(),scripts=scripts));rc=1
ssh=[r'C:\Windows\System32\OpenSSH\ssh.exe','-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=30','thsxw@10.4.42.241'];py='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
try:
    for name,cmd,data in [('p7_nvidia','nvidia-smi',None),('p7_raw','nice -n 19 ionice -c2 -n7 env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 '+py+' -B -',(C/'p7_upload_and_run_r1.py').read_bytes())]:
        save(name+'.argv.json',dict(argv=ssh+[cmd]))
        with (R/(name+'.stdout.txt')).open('xb') as out,(R/(name+'.stderr.txt')).open('xb') as err:done=subprocess.run(ssh+[cmd],input=data,stdout=out,stderr=err)
        save(name+'.exit.json',dict(at=time.time(),rc=done.returncode));assert done.returncode==0
    rc=0
finally:
    after={p:sha(Path(p)) for p in scripts};save('p7.after.json',dict(at=time.time(),rc=rc,scripts=after,unchanged=before==after) if False else dict(at=time.time(),rc=rc,scripts=after,unchanged=scripts==after));assert scripts==after
