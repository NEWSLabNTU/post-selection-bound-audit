"""P13 read-only metadata via saved SSH-stdin script, first nvidia-smi; no retry."""
from pathlib import Path
import hashlib,json,subprocess,time
C=Path(__file__).resolve().parent;R=C/'records'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,v):
    with (R/n).open('x',encoding='utf-8') as f:json.dump(v,f,indent=2)
scripts=[Path(__file__),C/'p13_remote_query_r1.py'];before={str(p):sha(p) for p in scripts};save('p13.before.json',dict(at=time.time(),scripts=before));rc=1
prefix=[r'C:\Windows\System32\OpenSSH\ssh.exe','-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=30','thsxw@10.4.42.241']
py='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
try:
    for name,remote,data in [('p13_nvidia','nvidia-smi',None),('p13_raw',py+' -B -',(C/'p13_remote_query_r1.py').read_bytes())]:
        argv=prefix+[remote];save(name+'.argv.json',dict(argv=argv))
        with (R/(name+'.stdout.txt')).open('xb') as out,(R/(name+'.stderr.txt')).open('xb') as err:proc=subprocess.run(argv,input=data,stdout=out,stderr=err,timeout=90)
        save(name+'.exit.json',dict(at=time.time(),rc=proc.returncode))
        if proc.returncode:raise RuntimeError(name+' rc='+str(proc.returncode))
    rc=0
finally:
    after={str(p):sha(p) for p in scripts};save('p13.after.json',dict(at=time.time(),rc=rc,scripts=after,unchanged=before==after))
assert before==after
print(json.dumps(dict(rc=rc,raw_output=str(R/'p13_raw.stdout.txt'))))
