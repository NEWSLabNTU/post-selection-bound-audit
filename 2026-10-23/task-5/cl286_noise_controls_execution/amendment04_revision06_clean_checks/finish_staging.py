from pathlib import Path
import base64, hashlib, json
from remote import execute

C = Path(__file__).resolve().parent
source = (C / 'audit_exec.py').read_bytes()
expected = hashlib.sha256(source).hexdigest()
script = """
from pathlib import Path
import base64,hashlib,json,os,subprocess
root=Path('/home/thsxw/cl131/cl286_rehearsal241_03')
assert root.resolve()==root and (root/'REHEARSAL_OWNER.json').is_file()
target=root/'audit_exec.py'
assert not target.exists()
data=base64.b64decode(DATA)
with target.open('xb') as stream:stream.write(data)
actual=hashlib.sha256(target.read_bytes()).hexdigest()
assert actual==EXPECTED
print(json.dumps(dict(sha256=actual,nice=os.getpriority(os.PRIO_PROCESS,0),io_priority=subprocess.check_output(['ionice','-p',str(os.getpid())],text=True).strip())))
"""
result = json.loads(execute('upload_audit_launcher', 'DATA='+repr(base64.b64encode(source).decode())+'\nEXPECTED='+repr(expected)+'\n'+script))
assert result['nice'] == 19 and result['io_priority'] == 'idle'
print(json.dumps(dict(audit_launcher=result)), flush=True)
probe = json.loads(execute('persistence_probe', (C / 'persistence_probe.py').read_text(), audited=True))
assert probe['invalid_roots_rejected'] == 3 and probe['nice'] == 19
print(json.dumps(dict(persistence_probe=probe)), flush=True)
(C / 'STAGING_COMPLETE.json').write_text(json.dumps(dict(audit_launcher=result, persistence_probe=probe), indent=2)+'\n', encoding='utf-8')
