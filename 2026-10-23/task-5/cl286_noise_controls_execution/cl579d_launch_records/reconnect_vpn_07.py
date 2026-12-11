"""User-directed one-time terminal VPN reconnect, then read-only SSH check."""
from pathlib import Path
import subprocess,json,hashlib,datetime,time
C=Path(__file__).resolve().parent;R=C/'records/vpn_reconnect_07';R.mkdir()
def save(n,v):
 with (R/n).open('x',encoding='utf-8') as f:json.dump(v,f,ensure_ascii=True,indent=2)
def run(n,args,timeout=60,data=None):
 save(n+'.before.json',dict(argv=args,at=datetime.datetime.now().astimezone().isoformat(),expected_rc=0))
 p=subprocess.run(args,input=data,capture_output=True,timeout=timeout,creationflags=subprocess.CREATE_NO_WINDOW)
 (R/(n+'.stdout.bin')).write_bytes(p.stdout);(R/(n+'.stderr.bin')).write_bytes(p.stderr)
 v=dict(rc=p.returncode,stdout=p.stdout.decode('gb18030','replace'),stderr=p.stderr.decode('gb18030','replace'),at=datetime.datetime.now().astimezone().isoformat())
 save(n+'.result.json',v);print(n+' '+json.dumps(v,ensure_ascii=True),flush=True)
 if p.returncode:raise SystemExit(p.returncode)
save('identity.before.json',dict(sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()))
run('01_disconnect',['rasdial.exe','NEWSLAB442','/disconnect'])
time.sleep(5)
run('02_connect',['rasdial.exe','NEWSLAB442'])
time.sleep(5)
run('03_connections',['rasdial.exe'])
ssh=[r'C:\Windows\System32\OpenSSH\ssh.exe','-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=30','thsxw@10.4.42.241']
run('04_ssh',ssh+['nvidia-smi'],45)
remote=C/'inspect_remote_01.py'
assert hashlib.sha256(remote.read_bytes()).hexdigest()=='f8ca28eef9a8828556f2d231f15df47c8bd2841cead5bbeb89a9bb112df1d74f'
run('05_run_status',ssh+['/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -'],60,remote.read_bytes())
save('identity.after.json',dict(sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()))
