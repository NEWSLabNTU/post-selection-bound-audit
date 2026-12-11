set -euo pipefail
date -Iseconds
/usr/bin/python3 -I -S -B - <<'CL829_NAS_BOUNDARY'
import hashlib,json,os,sys
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241')
config=root/'evo_receipt_resume_20261205/MTR_WOMD_S20261006_RESUME.json'
assert hashlib.sha256(config.read_bytes()).hexdigest()=='06dac04294b8150a48e2f1c6280fe6f1cee8ce1dfd2db1d62e4155368effa5f8'
fields=json.loads(config.read_bytes())['fields']
assert not (root/'formal_training_resume_20261205/s20261006/exit.json').exists()
base=root/'runs/cl829-mtr-womd-s20261006-a0004'
rows=[json.loads(line) for line in (base/'RUN_LINEAGE.jsonl').read_bytes().splitlines()]
start=rows[0]
identity={'run_identity':fields['run_identity']['value'],'run_id':start['run_id'],'branch_id':start['branch_id']}
assert identity=={'run_identity':'cl829-mtr-womd-s20261006-a0004','run_id':'582c7f998b35424aac127279f6582e75','branch_id':'b582c7f998b35424a'}
with (base/'runs'/start['run_id']/'step_log_rank0.jsonl').open('rb') as handle:
    handle.seek(max(0,os.fstat(handle.fileno()).st_size-8192));last=json.loads(handle.read().splitlines()[-1])
assert last['epoch']==2
sys.path.insert(0,str(root/'evo_receipt_resume_20261205/entry_evo'))
import entry_stop
request={'schema':entry_stop.SCHEMA,**identity,'request_id':'cl829-nas-archive-switch-20261205'}
assert not entry_stop.judge(request,identity)
path=Path(fields['controlled_stop']['value']['control_path'])
assert path==root/'control/cl829-mtr-womd-s20261006/controlled_stop_a0004.json'
raw=(json.dumps(request,sort_keys=True)+'\n').encode()
with path.open('xb') as handle:
    handle.write(raw);handle.flush();os.fsync(handle.fileno())
state,facts=entry_stop.read_request(str(path));assert state=='read' and not entry_stop.judge(facts['document'],identity)
print('CL829_NAS_BOUNDARY_REQUEST',json.dumps({'path':str(path),'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'request':request,'observed_epoch':last['epoch'],'observed_batch_idx':last['batch_idx'],'basis':'Owner-directed Lab Drive replica switch after the next complete epoch; resume without recomputing it.'},sort_keys=True))
CL829_NAS_BOUNDARY
