from pathlib import Path
import base64,hashlib,json
from remote import execute
C=Path(__file__).resolve().parent
items=[]
for folder,remote in ((C,'/home/thsxw/cl131/cl286_rehearsal241_02'),(C.parent/'amendment04_revision06_clean_checks','/home/thsxw/cl131/cl286_rehearsal241_03')):
    data=(folder/'audit_exec.py').read_bytes()
    items.append(dict(root=remote,data=base64.b64encode(data).decode(),sha256=hashlib.sha256(data).hexdigest(),
                      old_sha256=hashlib.sha256((folder/'audit_exec.before_startup_fix.py').read_bytes()).hexdigest()))
script='ITEMS='+repr(items)+'''\n
from pathlib import Path
import base64,hashlib,json,os
result=[]
for item in ITEMS:
    root=Path(item['root']);assert root.resolve()==root and (root/'REHEARSAL_OWNER.json').is_file()
    old=root/'audit_exec.py'
    assert hashlib.sha256(old.read_bytes()).hexdigest()==item['old_sha256']
    target=root/'audit_exec.startup_fix.py';assert not target.exists()
    data=base64.b64decode(item['data']);assert hashlib.sha256(data).hexdigest()==item['sha256']
    compile(data,str(target),'exec')
    with target.open('xb') as stream:stream.write(data)
    result.append(dict(path=str(target),sha256=hashlib.sha256(target.read_bytes()).hexdigest(),active_launcher_unchanged=True))
print(json.dumps(result))
'''
print(execute('audit_startup_fix_staged',script,timeout=60))
