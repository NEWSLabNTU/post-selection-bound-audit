"""Preserve native and remote raw diagnoses before the one permitted P2 retry."""
from pathlib import Path
import hashlib,json,subprocess,sys,time
C=Path(__file__).resolve().parent;R=C/'records';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,v):
    with (R/n).open('x',encoding='utf-8') as f:json.dump(v,f,indent=2)
scripts={str(p):sha(p) for p in (Path(__file__),C/'p2_devnull_diagnostic.py',C/'p2_remote_no_launch_diagnostic.py')};save('p2_diagnostic.before.json',dict(at=time.time(),scripts=scripts));rc=1
ssh=[r'C:\Windows\System32\OpenSSH\ssh.exe','-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=30','thsxw@10.4.42.241'];py='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
try:
    commands=[('p2_diag_native',[sys.executable,'-B',str(C/'p2_devnull_diagnostic.py')],None),('p2_diag_nvidia',ssh+['nvidia-smi'],None),('p2_diag_remote',ssh+[py+' -B -'],(C/'p2_remote_no_launch_diagnostic.py').read_bytes())]
    for name,argv,data in commands:
        save(name+'.argv.json',dict(argv=argv))
        with (R/(name+'.stdout.txt')).open('xb') as out,(R/(name+'.stderr.txt')).open('xb') as err:done=subprocess.run(argv,input=data,stdout=out,stderr=err,timeout=90)
        save(name+'.exit.json',dict(at=time.time(),rc=done.returncode))
        if done.returncode:raise RuntimeError(name+' rc='+str(done.returncode))
    rc=0
finally:
    after={p:sha(Path(p)) for p in scripts};save('p2_diagnostic.after.json',dict(at=time.time(),rc=rc,scripts=after,unchanged=scripts==after));assert scripts==after
