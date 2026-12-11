from pathlib import Path
import hashlib,json
C=Path(__file__).resolve().parent
D=C.parent/'amendment04_revision06_clean_checks'
p=D/'upload_rehearsal.py';before=p.read_bytes();(D/'upload_rehearsal.scp_template').write_bytes(before)
code='''from pathlib import Path
import base64,hashlib,json,shlex,subprocess
C=Path(__file__).resolve().parent;T=C.parent
cfg=json.loads((T/'amendment04/config.json').read_bytes())
identity=json.loads((C/'REHEARSAL_IDENTITY.json').read_bytes())
root=identity['remote_work'];local=Path(identity['task_root'])
members=json.loads((C/'UPLOAD_MEMBERS.json').read_bytes())
payload={name:dict(sha256=sha,data=base64.b64encode((local/name).read_bytes()).decode()) for name,sha in members.items()}
script=r"""
from pathlib import Path,PurePosixPath
import base64,hashlib,json,os,sys,subprocess
root=Path(sys.argv[1]);assert root.is_absolute() and root.parent.resolve()==root.parent
assert not root.exists(), 'new rehearsal root must not already exist'
root.mkdir()
(root/'REHEARSAL_OWNER.json').write_text(json.dumps(dict(uid=os.getuid(),task='CL286 revision06 final-candidate rehearsals',delete_nothing=True))+'\\n')
for name in ('audit','tmp','cache'):(root/name).mkdir()
payload=json.load(sys.stdin)
actual={}
for name,item in sorted(payload.items()):
 relative=PurePosixPath(name)
 assert not relative.is_absolute() and '..' not in relative.parts
 target=root/name
 assert target.resolve().is_relative_to(root) and not target.exists()
 data=base64.b64decode(item['data'],validate=True)
 assert hashlib.sha256(data).hexdigest()==item['sha256']
 target.parent.mkdir(parents=True,exist_ok=True)
 with target.open('xb') as stream:stream.write(data)
 actual[name]=hashlib.sha256(target.read_bytes()).hexdigest()
 assert actual[name]==item['sha256']
print(json.dumps(dict(all_uploaded_hashes_match=True,members=actual,nice=os.getpriority(os.PRIO_PROCESS,0),io_priority=subprocess.check_output(['ionice','-p',str(os.getpid())],text=True).strip())))
"""
# This is a newly created, noninteractive SSH stdin stream, never an existing terminal.
command=shlex.join(['ionice','-c','3','nice','-n','19',cfg['launch']['python'],'-B','-c',script,root])
argv=[cfg['desktop']['ssh'],'-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=20',cfg['desktop']['target'],command]
data=json.dumps(payload).encode()
r=subprocess.run(argv,input=data,capture_output=True,timeout=120)
(C/'241_uploaded_hashes.stdout.txt').write_bytes(r.stdout)
(C/'241_uploaded_hashes.stderr.txt').write_bytes(r.stderr)
(C/'241_upload.command.json').write_text(json.dumps(dict(argv=argv,exit_code=r.returncode,stdin_bytes=len(data),stdin_sha256=hashlib.sha256(data).hexdigest()),indent=2)+'\\n',encoding='utf-8')
assert r.returncode==0,r.stderr.decode(errors='replace')
result=json.loads(r.stdout)
assert result['members']==members and result['nice']==19 and result['io_priority']=='idle'
print(json.dumps(dict(uploaded_members=len(members),all_uploaded_hashes_match=True,nice=result['nice'],io_priority=result['io_priority'])))
'''
p.write_bytes(code.encode())
(D/'UPLOAD_CHANGE.json').write_text(json.dumps(dict(file=str(p),function='module upload driver',reason='Transfer the small fixture package through a new noninteractive SSH stream, with receiver nice 19 and idle I/O verified, retaining every old root.',
    before_sha256=hashlib.sha256(before).hexdigest(),after_sha256=hashlib.sha256(p.read_bytes()).hexdigest()),indent=2)+'\n',encoding='utf-8')
print('Prepared priority-controlled small-file upload; not executed yet.')
