"""User-authorized retry of identical read-only commands; keep first failure."""
from pathlib import Path
import hashlib,subprocess,json,datetime
C=Path(__file__).resolve().parent;OLD=C/'records/inspect_live_01';R=C/'records/inspect_status_09';R.mkdir()
def save(n,v):
 with (R/n).open('x',encoding='utf-8') as f:json.dump(v,f,indent=2)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
expected={'inspect_desktop_01.ps1':'af804cd423bf4deee2b08c545119d6c18216bfe017fff1dffbea0393d81c8297','inspect_remote_01.py':'f8ca28eef9a8828556f2d231f15df47c8bd2841cead5bbeb89a9bb112df1d74f'}
for n,h in expected.items():
 save(n+'.identity.json',dict(observed=sha(C/n),expected=h));assert sha(C/n)==h
ssh=[r'C:\Windows\System32\OpenSSH\ssh.exe','-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=30','thsxw@10.4.42.241']
calls=[('desktop',json.loads((OLD/'desktop.before.json').read_bytes())['argv'],None),('00_nvidia',ssh+['nvidia-smi'],None),('01_remote',ssh+['/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -'],(C/'inspect_remote_01.py').read_bytes())]
# VPN reconnected at user request. Remote read-only retry; desktop policy exception was single-use.
for label,argv,data in calls:
 if label=='desktop':argv=['powershell.exe','-NoProfile','-NonInteractive','-Command',(C/'inspect_desktop_01.ps1').read_text()]
 save(label+'.before.json',dict(argv=argv,at=datetime.datetime.now(datetime.timezone.utc).isoformat()))
 with (R/(label+'.stdout.txt')).open('xb') as out,(R/(label+'.stderr.txt')).open('xb') as err:
  result=subprocess.run(argv,input=data,stdout=out,stderr=err,timeout=120,creationflags=subprocess.CREATE_NO_WINDOW)
 save(label+'.after.json',dict(rc=result.returncode,expected=0,at=datetime.datetime.now(datetime.timezone.utc).isoformat()))
 if result.returncode:
  print(json.dumps(dict(stopped=label,rc=result.returncode,error=(R/(label+'.stderr.txt')).read_bytes().decode('utf-8','replace'))));raise SystemExit(result.returncode)
print('DESKTOP '+(R/'desktop.stdout.txt').read_text(encoding='utf-8-sig'))
data=json.loads((R/'01_remote.stdout.txt').read_bytes());data['log_tail']=data['log_tail'][-2500:];print('REMOTE '+json.dumps(data))
save('identity.after.json',dict(scripts={n:sha(C/n) for n in expected},unchanged=all(sha(C/n)==h for n,h in expected.items()),wrapper_sha256=sha(Path(__file__))))
