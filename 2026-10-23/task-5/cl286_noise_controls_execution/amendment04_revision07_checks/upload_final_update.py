from pathlib import Path
import base64
import hashlib
import json
import shlex
import subprocess

C=Path(__file__).resolve().parent
identity=json.loads((C/'REHEARSAL_IDENTITY.json').read_bytes())
local=Path(identity['task_root'])
members=json.loads((C/'STAGING_UPDATE_MEMBERS.json').read_bytes())
payload={name:dict(record,data=base64.b64encode((local/name).read_bytes()).decode()) for name,record in members.items()}
script=r'''
from pathlib import Path,PurePosixPath
import base64,hashlib,json,os,subprocess,sys
root=Path('/home/thsxw/cl131/cl286_rehearsal241_03')
assert root.resolve()==root and (root/'REHEARSAL_OWNER.json').is_file()
run_root=root/'preflight_runs'
entries=list(run_root.iterdir()) if run_root.exists() else []
assert all(p.is_dir() and p.name=='probe' and not any((p/n).exists() for n in ('launch.json','preflight.identity.json','heartbeat.json','terminal.json')) for p in entries), 'root03 has a real or unknown run; no update allowed'
if entries:
    assert (run_root/'probe/h_attempts/probe/rehearsal/SYNTHETIC_NOT_RESULTS.txt').read_text()=='synthetic bookkeeping only; no run_role called\n'
payload=json.load(sys.stdin)
backup=root/'engineering_rev07/previous_package'
assert not backup.exists()
for name,item in payload.items():
    relative=PurePosixPath(name)
    assert not relative.is_absolute() and '..' not in relative.parts
    path=root/name
    assert path.resolve().is_relative_to(root)
    assert hashlib.sha256(path.read_bytes()).hexdigest()==item['before'], name
    assert hashlib.sha256(base64.b64decode(item['data'],validate=True)).hexdigest()==item['after'],name
backup.mkdir()
for name,item in payload.items():
    path=root/name
    old=backup/name;old.parent.mkdir(parents=True,exist_ok=True)
    with old.open('xb') as f:f.write(path.read_bytes())
    temp=path.with_name(path.name+'.rev07.tmp')
    with temp.open('xb') as f:f.write(base64.b64decode(item['data']));f.flush();os.fsync(f.fileno())
    os.replace(temp,path)
actual={name:hashlib.sha256((root/name).read_bytes()).hexdigest() for name in payload}
assert all(actual[name]==item['after'] for name,item in payload.items())
manifest=json.loads((root/'amendment04/manifest.json').read_bytes())
assert all(hashlib.sha256((root/'amendment04'/name).read_bytes()).hexdigest()==digest for name,digest in manifest.items())
print(json.dumps(dict(changed_members=actual,manifest_members_verified=len(manifest),nice=os.getpriority(os.PRIO_PROCESS,0),ionice=subprocess.check_output(['ionice','-p',str(os.getpid())],text=True).strip(),no_real_preflight_runs=True,retained_prior_probe_directories=[p.name for p in entries],backup=str(backup))))
'''
command=shlex.join(['ionice','-c2','-n7','nice','-n','19','/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python','-B','-c',script])
argv=[r'C:\Windows\System32\OpenSSH\ssh.exe','-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=20','thsxw@10.4.42.241',command]
data=json.dumps(payload).encode()
r=subprocess.run(argv,input=data,capture_output=True,timeout=180)
(C/'FINAL_UPDATE.stdout.json').write_bytes(r.stdout)
(C/'FINAL_UPDATE.stderr.txt').write_bytes(r.stderr)
(C/'FINAL_UPDATE.command.json').write_text(json.dumps(dict(argv=argv,rc=r.returncode,stdin_bytes=len(data),stdin_sha256=hashlib.sha256(data).hexdigest()),indent=2)+'\n')
assert r.returncode==0,r.stderr.decode(errors='replace')
value=json.loads(r.stdout)
assert value['nice']==19 and value['ionice']=='best-effort: prio 7'
print(json.dumps(value))
