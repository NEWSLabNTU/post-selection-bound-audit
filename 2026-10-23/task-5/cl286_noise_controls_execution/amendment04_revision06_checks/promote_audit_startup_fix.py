from pathlib import Path
import hashlib,json
from remote import execute
C=Path(__file__).resolve().parent
proof=json.loads((C/'AUDIT_STARTUP_PROBES.json').read_bytes())
assert len(proof['cases'])==4 and proof['candidate_roles_invoked']==proof['remote_worker_signals']==0
items=[]
for folder,root in ((C,'/home/thsxw/cl131/cl286_rehearsal241_02'),(C.parent/'amendment04_revision06_clean_checks','/home/thsxw/cl131/cl286_rehearsal241_03')):
    items.append(dict(root=root,before=hashlib.sha256((folder/'audit_exec.before_startup_fix.py').read_bytes()).hexdigest(),
                      after=hashlib.sha256((folder/'audit_exec.py').read_bytes()).hexdigest()))
script='ITEMS='+repr(items)+'''\n
from pathlib import Path
import datetime,hashlib,json,os,uuid
results=[]
for item in ITEMS:
    root=Path(item['root']);assert root.resolve()==root and (root/'REHEARSAL_OWNER.json').is_file()
    current=root/'audit_exec.py';staged=root/'audit_exec.startup_fix.py'
    before=current.read_bytes();after=staged.read_bytes()
    assert hashlib.sha256(before).hexdigest()==item['before']
    assert hashlib.sha256(after).hexdigest()==item['after']
    backup=root/'audit_exec.before_startup_fix.py'
    with backup.open('xb') as stream:stream.write(before)
    temporary=root/('audit_exec.'+uuid.uuid4().hex+'.tmp')
    with temporary.open('xb') as stream:
        stream.write(after);stream.flush();os.fsync(stream.fileno())
    os.replace(temporary,current)
    assert hashlib.sha256(current.read_bytes()).hexdigest()==item['after']
    result=dict(root=str(root),before_sha256=item['before'],after_sha256=item['after'],backup=str(backup),
                at=datetime.datetime.now().astimezone().isoformat(),candidate_files_changed=False,worker_signals=0)
    with (root/'audit_startup_fix.promoted.json').open('x') as stream:json.dump(result,stream,indent=2)
    results.append(result)
print(json.dumps(results))
'''
result=json.loads(execute('audit_startup_fix_promoted',script,timeout=60))
(C/'AUDIT_STARTUP_FIX_PROMOTED.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result))
