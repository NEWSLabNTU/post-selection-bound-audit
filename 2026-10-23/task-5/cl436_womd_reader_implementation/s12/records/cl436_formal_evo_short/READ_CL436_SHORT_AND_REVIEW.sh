set -eu
T=/home/thsxw/cl436_womd_reader/formal_dev35_evo20_short01
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
end=$((SECONDS + 90))
while ! test -f "$T/audit/reader.exit" && test "$SECONDS" -lt "$end"; do sleep 10; done
if ! test -f "$T/audit/reader.exit"; then
  if test -f "$T/control/ADMISSION.jsonl"; then tail -n 2 -- "$T/control/ADMISSION.jsonl"; fi
  ps -o pid,ppid,stat,etime,comm --pid 1670904 --ppid 1670904 || test -f "$T/audit/reader.exit"
  exit 0
fi
"$PY" -I -S -B - <<'PYEOF'
from base64 import b64encode
from hashlib import sha256
from pathlib import Path
import json
T=Path('/home/thsxw/cl436_womd_reader/formal_dev35_evo20_short01')

def body(p):
    assert p.resolve(strict=True)==p and p.is_file() and p.stat().st_size<500000
    return p.read_bytes()

def obj(p):
    return json.loads(body(p))

def digest(p):
    return sha256(body(p)).hexdigest()

def table(p):
    return [json.loads(line) for line in body(p).splitlines()]

def artifact(name, p, pin=None):
    raw=body(p)
    h=sha256(raw).hexdigest()
    if pin is not None:
        assert h==pin
    print(json.dumps({'artifact':name,'sha256':h,'artifact_delivery_b64':b64encode(raw).decode('ascii')}))

R=T/'review'
prep=R/'PREP_RECEIPT.json'
assert digest(prep)=='3049cae98206c43be8516bf7a60a04694dba990b502aae564f994126d34c7060'
d=obj(prep)
for key in ('standin_config','standin_release','standin_manifest','formal_config','formal_release','formal_manifest',
            'plan','import_receipt'):
    item=d[key]
    p=Path(item['path'])
    assert p.parent==R
    artifact(p.name,p,item['sha256'])
artifact('PREP_RECEIPT.json',prep)
release=obj(Path(d['standin_release']['path']))
cred=next(r for r in release['items']['final_code_freeze'] if Path(r['path']).name=='CREDENTIAL_final_code_freeze.json')
artifact('STANDIN_FINAL_CODE_CREDENTIAL.json',Path(cred['path']),cred['sha256'])
s=obj(Path(d['standin_manifest']['path']))
f=obj(Path(d['formal_manifest']['path']))
assert s['files']==f['files'] and s['versions']==f['versions']
registry=T/'control/ADMISSION.jsonl'
exit_code=int(body(T/'audit/reader.exit'))
status={'controller_exit':exit_code,'prep':d,'files_count':len(s['files']),'versions_count':len(s['versions']),
        'standin_inputs_count':len(s['inputs']),'formal_inputs_count':len(f['inputs'])}
if registry.is_file():
    all_events=table(registry)
    artifact('ADMISSION.jsonl',registry)
else:
    all_events=[]
history=T/'history/20261006.jsonl'
if history.is_file():
    hist=table(history)
    status['history_terminal']=hist[-1]
    artifact('20261006_HISTORY.jsonl',history)
match=[r for r in all_events if r['event']=='match_manifest_evidence']
if exit_code==0:
    assert len(match)==1 and match[0]['phase']=='20261006' and match[0]['manifest']==d['standin_manifest']
    assert match[0]['release']==d['standin_release']
    record=T/'run-root/run/RELEASE.json'
    data=obj(record)
    assert data['release_sha256']==d['standin_release']['sha256'] and data['mode']=='standin'
    assert data['code_manifest_sha256']==d['standin_manifest']['sha256']
    local_access=table(T/'run-root/run/ACCESS_20261006.jsonl')
    assert len(local_access)==1 and local_access[0]['source_identity']['provider']=='synthetic'
    assert all_events[-1]['event']=='complete' and all_events[-1]['phases']==['20261006']
    status.update(match_manifest=match[0], synthetic_access_count=len(local_access),
                  override=json.loads(body(T/'capture/20261006.out').splitlines()[0]))
    artifact('20261006_RUN_RELEASE_RECORD.json',record,match[0]['candidate_record_sha256'])
else:
    status['terminal_registry']=all_events[-2:]
    for name in ('controller.err','20261006.err'):
        p=T/'capture'/name
        if p.is_file() and p.stat().st_size:
            status[name+'_sha256']=digest(p)
            status[name+'_final_error']=body(p).decode(errors='replace').strip().splitlines()[-1]
print(json.dumps({'short_and_review_receipt':status},sort_keys=True))
PYEOF
