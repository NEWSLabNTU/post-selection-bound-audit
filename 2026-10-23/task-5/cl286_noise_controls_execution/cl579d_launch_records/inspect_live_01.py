from pathlib import Path
import subprocess,json,hashlib,datetime
C=Path(__file__).resolve().parent;R=C/'records'/'inspect_live_01';R.mkdir()
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,v):
 with (R/n).open('x',encoding='utf-8') as f:json.dump(v,f,indent=2)
files=[Path(__file__),C/'inspect_desktop_01.ps1',C/'inspect_remote_01.py'];before={str(p):sha(p) for p in files};save('before.json',before)
ssh=[r'C:\Windows\System32\OpenSSH\ssh.exe','-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=30','thsxw@10.4.42.241']
calls=[('desktop',['powershell.exe','-NoProfile','-File',str(C/'inspect_desktop_01.ps1')],None),('00_nvidia',ssh+['nvidia-smi'],None),('01_remote',ssh+['/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -'],(C/'inspect_remote_01.py').read_bytes())]
for label,argv,data in calls:
 save(label+'.before.json',dict(argv=argv,at=datetime.datetime.now(datetime.timezone.utc).isoformat()))
 with (R/(label+'.stdout.txt')).open('xb') as out,(R/(label+'.stderr.txt')).open('xb') as err:
  result=subprocess.run(argv,input=data,stdout=out,stderr=err,timeout=120,creationflags=subprocess.CREATE_NO_WINDOW)
 save(label+'.after.json',dict(rc=result.returncode,expected=0,at=datetime.datetime.now(datetime.timezone.utc).isoformat()))
 if result.returncode:print(json.dumps(dict(stopped=label,rc=result.returncode)));raise SystemExit(result.returncode)
save('after.json',dict(unchanged=all(sha(Path(p))==h for p,h in before.items()),scripts={str(p):sha(p) for p in files}))
print('DESKTOP '+(R/'desktop.stdout.txt').read_text(encoding='utf-8-sig'))
data=json.loads((R/'01_remote.stdout.txt').read_bytes());data['log_tail']=data['log_tail'][-2500:];print('REMOTE '+json.dumps(data))
