"""CL562 tool-only one retry: preserve identical cfg/binding bytes in saved stdin source.
Reason: native CreateProcess rejected 41752 UTF-16 units before query SSH creation.
No input/expectation/CSV projection or query scope changes.
"""
from pathlib import Path
import base64,difflib,hashlib,json
C=Path(__file__).resolve().parent;B=C.parent;R=C/'records'
cfg=json.loads((B/'amendment04_revision09_candidate_r1/amendment04/config.json').read_bytes());raw=(B/'BINDINGS_CL286_TRUTH_v2.json').read_bytes()
old=C/'query_cl562_readonly.py';source=old.read_text(encoding='utf-8')
source=source.replace("cfg=json.loads(base64.b64decode(sys.argv[1]));binding=json.loads(base64.b64decode(sys.argv[2]))",'cfg=json.loads(base64.b64decode('+repr(base64.b64encode(json.dumps(cfg).encode()).decode())+'));binding=json.loads(base64.b64decode('+repr(base64.b64encode(raw).decode())+'))')
new=C/'query_cl562_readonly_r1.py'
with new.open('x',encoding='ascii',newline='\n') as f:f.write(source)
driver=C/'run_readonly_cl562.py';body=driver.read_text(encoding='utf-8').replace("'query_cl562_readonly.py'","'query_cl562_readonly_r1.py'").replace("'readonly.","'readonly_r1.").replace("'readonly_nvidia'","'readonly_r1_nvidia'").replace("'readonly_query'","'readonly_r1_query'")
body=body.replace(",base64.b64encode(json.dumps(cfg).encode()).decode(),base64.b64encode(binding).decode()",'')
newdriver=C/'run_readonly_cl562_r1.py'
with newdriver.open('x',encoding='ascii',newline='\n') as f:f.write(body)
entries=[]
for a,b in ((old,new),(driver,newdriver)):
    diff=''.join(difflib.unified_diff(a.read_text(encoding='utf-8').splitlines(True),b.read_text(encoding='utf-8').splitlines(True),fromfile=str(a),tofile=str(b)))
    with (R/(b.name+'.diff')).open('x',encoding='utf-8') as f:f.write(diff)
    entries.append(dict(old=str(a),new=str(b),old_sha256=hashlib.sha256(a.read_bytes()).hexdigest(),new_sha256=hashlib.sha256(b.read_bytes()).hexdigest()))
with (R/'READONLY_RETRY_REASON.json').open('x',encoding='utf-8') as f:json.dump(dict(reason='WinError 206 before query process creation; full identical parameters moved from argv to saved stdin source; one retry',diagnosis=str(R/'readonly_diagnosis.supervisor.stdout.txt'),input_changed=False,expectations_changed=False,entries=entries),f,indent=2)
print(json.dumps(entries))
