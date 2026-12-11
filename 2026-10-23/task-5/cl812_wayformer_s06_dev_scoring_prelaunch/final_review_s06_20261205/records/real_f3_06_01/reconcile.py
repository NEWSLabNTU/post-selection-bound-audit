from pathlib import Path
from datetime import datetime
import json,hashlib,base64,sys,re,os
p=Path(__file__).resolve().parent
top=Path.cwd()
src=Path(sys.argv[1])
data=json.loads(src.read_bytes())
sha=lambda b:hashlib.sha256(b).hexdigest()
base=(p/'log.base.md').read_bytes()
suffix=base64.b64decode(data['suffix'],validate=True)
assert sha(base)==data['prefix_sha256'] and sha(base+suffix)==data['log_sha256']
for n,r in data['files'].items():
    if r is None: continue
    raw=base64.b64decode(r['bytes'],validate=True)
    assert sha(raw)==r['sha256']
    dst=p/n
    dst.parent.mkdir(exist_ok=True)
    with dst.open('xb') as f: f.write(raw)
(p/'log.suffix').write_bytes(suffix)
events=[json.loads(i) for i in suffix.decode().splitlines() if i.startswith('{')]
form=json.loads((p/'release_fields.json').read_bytes())
assert events and all(e['purpose']==form['purpose'] and e['formal_sha256']==form['formal']['sha256'] and e['split']=='dev' for e in events)
assert len({e['number'] for e in events})==1 and events[0]['event']=='reserved_before_open'
log=top/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md'
with log.open('r+b') as f:
    assert f.read()==base,'PC log conflict, both copies retained'
    f.write(suffix)
    f.flush()
    os.fsync(f.fileno())
assert sha(log.read_bytes())==data['log_sha256']
out=dict(form,reservation=events[0],events=events,source_record=str(src),results={n:r['sha256'] if r else None for n,r in data['files'].items()},pc_log=str(log),reconciled_sha256=data['log_sha256'],reconciled_at=datetime.now().astimezone().isoformat())
(p/'RECONCILED.json').write_text(json.dumps(out,indent=2),encoding='utf8')
print(events,out['reconciled_sha256'])
if all(data['files'].values()):
    assert (p/'primary/F3.json').read_bytes()==(p/'backup/F3.json').read_bytes()
    f3=json.loads((p/'primary/F3.json').read_bytes())
    access=json.loads((p/'primary/ACCESS.json').read_bytes())
    count=json.loads((p/'primary/READ_COUNTS.json').read_bytes())
    assert events[-1]['event']=='closed' and access['number']==events[0]['number'] and access['opened'] and access['usable']
    assert access['h5_sha256']==json.loads((p/'request.json').read_bytes())['h5_sha256']
    assert f3['read_windows']==count['count']==len(set(count['windows']))==795
    print(json.dumps(f3),out['results'])
