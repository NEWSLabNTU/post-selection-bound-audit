import ast
import base64
import hashlib
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
files={name:{'sha256':hashlib.sha256((HERE/name).read_bytes()).hexdigest(),
             'base64':base64.b64encode((HERE/name).read_bytes()).decode()}
       for name in ('mtr_runtime.py','prepare_retry.py','run_three_seeds_nas.py')}
for name in files:ast.parse((HERE/name).read_bytes())
body='''set -euo pipefail
umask 077
/usr/bin/python3 -I -S -B - <<'CL829_STAGE_RETRY'
import base64,hashlib,json,os,sys
from datetime import datetime,timezone
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241')
config=root/'evo_nas_20261205/MTR_WOMD_S20261006_NAS.json'
assert hashlib.sha256(config.read_bytes()).hexdigest()=='04565069b986517356979181e0cbb1fec5b5a937f408fa0e606aa727937df1d8'
document=json.loads(config.read_bytes())
base=root/'runs/cl829-mtr-womd-s20261006-a0005'
rows=[json.loads(line) for line in (base/'RUN_LINEAGE.jsonl').read_bytes().splitlines()]
start=rows[0]
assert start['run_id']=='5ffab417b9c74a80a24f63df5fa0e44d'
assert not (base/'runs'/start['run_id']/'run_end_record.json').exists()
assert not (root/'formal_training_nas_20261205/s20261006/exit.json').exists()
control=root/'nas_retry_20261205'
control.mkdir(mode=0o700)
files=@@FILES@@
for name,item in files.items():
    raw=base64.b64decode(item['base64'],validate=True)
    assert hashlib.sha256(raw).hexdigest()==item['sha256']
    compile(raw,name,'exec')
    with (control/name).open('xb') as handle:handle.write(raw)
sys.path.insert(0,str(root/'evo_nas_20261205/entry_evo'))
import entry_stop
identity={'run_identity':document['fields']['run_identity']['value'],'run_id':start['run_id'],'branch_id':start['branch_id']}
request={'schema':entry_stop.SCHEMA,**identity,'request_id':'cl829-nas-retry-boundary-20261205'}
assert not entry_stop.judge(request,identity)
path=Path(document['fields']['controlled_stop']['value']['control_path'])
assert path==root/'control/cl829-mtr-womd-s20261006/controlled_stop_a0005.json'
with path.open('xb') as handle:
    handle.write((json.dumps(request,sort_keys=True)+'\\n').encode());handle.flush();os.fsync(handle.fileno())
state,facts=entry_stop.read_request(str(path));assert state=='read' and not entry_stop.judge(facts['document'],identity)
receipt={'observed_utc':datetime.now(timezone.utc).isoformat(),'files':{n:i['sha256'] for n,i in files.items()},'stop_path':str(path),'stop_request':request,'scope':'Owner-authorized NAS archival-only retry repair; continue from next complete epoch, no recomputation.'}
with (control/'stage_and_boundary.json').open('x') as handle:json.dump(receipt,handle,sort_keys=True,indent=2)
print('CL829_NAS_RETRY_STAGED',json.dumps(receipt,sort_keys=True))
CL829_STAGE_RETRY
'''.replace('@@FILES@@',repr(files))
(HERE/'stage_and_request_boundary.sh').write_bytes(body.encode())
print('stage_sha256',hashlib.sha256(body.encode()).hexdigest())
