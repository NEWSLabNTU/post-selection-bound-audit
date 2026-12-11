"""Build only the authorized probe uploader; no N files included."""
from pathlib import Path
import base64,hashlib,json
C=Path(__file__).resolve().parent
members={}
for name in ('p14_prepare_control.py','p14_detached_worker.py','cl568_probe_job.py'):
    p=C/name if name.startswith('cl568') else C/'n_sources'/name
    raw=p.read_bytes()
    if not name.startswith('cl568'):assert raw==(C/'n_payload'/name).read_bytes()==(C/'n_extra'/name).read_bytes()
    members[name]=dict(sha256=hashlib.sha256(raw).hexdigest(),base64=base64.b64encode(raw).decode())
source='''"""CL568 exclusive probe root creation; never upload N."""
from pathlib import Path
import base64,hashlib,json
ROOT=Path('/home/thsxw/cl131/cl286_noise_controls_execution/cl568_detached_probe_01')
MEMBERS=MEMBERS_LITERAL
assert not ROOT.exists(), 'probe root already exists; stop'
ROOT.mkdir()
for name,item in MEMBERS.items():
    raw=base64.b64decode(item['base64']);assert hashlib.sha256(raw).hexdigest()==item['sha256']
    with (ROOT/name).open('xb') as f:f.write(raw)
    observed=hashlib.sha256((ROOT/name).read_bytes()).hexdigest()
    print(json.dumps(dict(name=name,expected=item['sha256'],observed=observed)),flush=True)
    assert observed==item['sha256']
'''.replace('MEMBERS_LITERAL',repr(members))
with (C/'upload_probe.py').open('x',encoding='utf-8',newline='\n') as f:f.write(source)
with (C/'records'/'PROBE_BUNDLE.json').open('x',encoding='utf-8') as f:json.dump(members,f,indent=2)
print(json.dumps(dict(members=list(members),uploader_sha256=hashlib.sha256((C/'upload_probe.py').read_bytes()).hexdigest())))
