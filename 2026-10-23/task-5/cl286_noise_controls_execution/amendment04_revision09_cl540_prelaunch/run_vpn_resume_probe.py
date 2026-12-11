"""User-directed VPN resume: nvidia-smi then original-query process probe only."""
from pathlib import Path
import hashlib,json,shlex,subprocess,time
C=Path(__file__).resolve().parent;R=C/'records'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,v):
    with (R/n).open('x',encoding='utf-8') as f:json.dump(v,f,indent=2)
start=json.loads((R/'p12_p9_r1.before.json').read_bytes())['at'];finish=json.loads((R/'p12_p9_r1_query.exit.json').read_bytes())['at']
query=C/'vpn_resume_process_probe.py';scripts={str(p):sha(p) for p in (Path(__file__),query)};save('vpn_resume.before.json',dict(at=time.time(),scripts=scripts,user_instruction='不要停止，刚才是vpn重连了'))
ssh=[r'C:\Windows\System32\OpenSSH\ssh.exe','-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=30','thsxw@10.4.42.241'];py='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python';rc=1
try:
    for name,cmd,data in [('vpn_resume_nvidia','nvidia-smi',None),('vpn_resume_probe',shlex.join([py,'-B','-',str(start),str(start+60)]),query.read_bytes())]:
        save(name+'.argv.json',dict(argv=ssh+[cmd]))
        with (R/(name+'.stdout.txt')).open('xb') as out,(R/(name+'.stderr.txt')).open('xb') as err:done=subprocess.run(ssh+[cmd],input=data,stdout=out,stderr=err,timeout=90)
        save(name+'.exit.json',dict(at=time.time(),rc=done.returncode));assert done.returncode==0
    rc=0
finally:
    after={p:sha(Path(p)) for p in scripts};save('vpn_resume.after.json',dict(at=time.time(),rc=rc,scripts=after,unchanged=scripts==after));assert scripts==after
print(json.dumps(dict(rc=rc,stdout=str(R/'vpn_resume_probe.stdout.txt'))))
