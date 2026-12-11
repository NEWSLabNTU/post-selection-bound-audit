set -euo pipefail
/usr/bin/python3 -I -S -B - <<'CL829_FIRST_RESUMED_STEP'
import json,time
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241')
out=root/'runs/cl829-mtr-womd-s20261006-a0006'
work=root/'formal_training_nas_retry_20261205/s20261006'
deadline=time.monotonic()+700
while True:
    if (work/'exit.json').is_file():raise RuntimeError('Inspect child exit before claiming resumed training: '+(work/'exit.json').read_text())
    paths=list((out/'runs').glob('*/step_log_rank0.jsonl'))
    if len(paths)==1 and paths[0].stat().st_size:
        with paths[0].open('rb') as handle:
            first=json.loads(handle.readline())
        assert first['epoch']==4 and first['global_step']>=5703,first
        print('CL829_FIRST_RESUMED_STEP',json.dumps(first,sort_keys=True),flush=True)
        break
    if time.monotonic()>deadline:raise TimeoutError('No resumed step yet; preserve native job and inspect initialization')
    time.sleep(20)
CL829_FIRST_RESUMED_STEP
set -euo pipefail
date -Iseconds
nvidia-smi --query-gpu=index,uuid,pci.bus_id,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
vmstat 1 2
/usr/bin/python3 -I -S -B - <<'CL829_RETRY_CURRENT'
import base64,hashlib,json,time
from datetime import datetime,timezone
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241')
package=root/'evo_nas_retry_20261205'
work=root/'formal_training_nas_retry_20261205'
def read(p):return json.loads(p.read_bytes()) if p.is_file() else None
def tail(p):
    if not p.is_file():return None
    with p.open('rb') as f:f.seek(max(0,p.stat().st_size-16384));lines=f.read().splitlines()
    return lines[-1].decode('utf8','replace') if lines else None
files=[]
def bundle(name,p):
    if p.is_file():
        raw=p.read_bytes();files.append({'name':name,'path':str(p),'sha256':hashlib.sha256(raw).hexdigest(),'bytes':len(raw),'base64':base64.b64encode(raw).decode()})
result={'observed_utc':datetime.now(timezone.utc).isoformat(),'perf_counter':time.perf_counter(),
        'serial_launch':read(work/'serial_launch.json'),'serial_exit':read(work/'serial_exit.json'),'seeds':[]}
for job in read(package/'TARGET_NAS_PARSE_RECEIPT.json'):
    seed=job['seed'];w=work/('s'+str(seed));doc=read(Path(job['config']['path']));out=Path(doc['fields']['output_dir']['value'])
    item={'seed':seed,'attempt_id':doc['fields']['run_identity']['value'],'config_sha256':job['config']['sha256'],
          'launch':read(w/'launch.json'),'exit':read(w/'exit.json'),'admission':read(w/'admission.json'),
          'stdout_tail':tail(w/'stdout.txt'),'stderr_tail':tail(w/'stderr.txt')}
    runs=list((out/'runs').glob('*')) if (out/'runs').is_dir() else []
    if len(runs)==1:
        run=runs[0];record=read(run/'run_record.json')
        item.update(run_dir=str(run),last_step=tail(run/'step_log_rank0.jsonl'),last_event=tail(run/'run_events.jsonl'),end_record=read(run/'run_end_record.json'))
        if record:
            item.update(loaded_config_sha256=record['config_file_sha256'],entry_code_sha256=record['values']['entry_code_sha256'],effective_replica=record['values']['mtr']['replica'],binding_config_sha256=record['binding_config_sha256'])
            bundle('run_record_s'+str(seed)+'.json',run/'run_record.json')
        events=[json.loads(line) for line in (run/'run_events.jsonl').read_bytes().splitlines()] if (run/'run_events.jsonl').is_file() else []
        item['restored_and_archive_events']=[r for r in events if r.get('kind') in ('rng_restored','parent_chain_verified','checkpoint_replica','nas_archive_attempt','nas_archive_wait','nas_archive_complete')]
    result['seeds'].append(item)
parent=root/'runs/cl829-mtr-womd-s20261006-a0005'
prun=parent/'runs/5ffab417b9c74a80a24f63df5fa0e44d'
result['parent_end']=read(prun/'run_end_record.json')
result['parent_exit']=read(root/'formal_training_nas_20261205/s20261006/exit.json')
timing=[json.loads(line) for line in (prun/'timing_rank0.jsonl').read_bytes().splitlines()]
assert len(timing)==7602 and [(r['epoch'],r['batch_idx']) for r in timing]==[(3,i) for i in range(7602)]
result['epoch3_timing']={'epoch':3,'microbatches':len(timing),'samples':sum(r['samples'] for r in timing),
    'training_span_seconds':sum(r['before_batch_s']+r['batch_s'] for r in timing),
    'batch_span_seconds':sum(r['batch_s'] for r in timing),'between_batch_seconds':sum(r['before_batch_s'] for r in timing),
    'epoch_start_perf_counter':timing[0]['end_s']-timing[0]['batch_s']-timing[0]['before_batch_s']}
point=result['parent_end']['last_complete_checkpoint'];local=Path(point['checkpoint_path']);receipt=Path(str(local)+'.tensor_digests.json')
arch=read(receipt);nas=Path(arch['replica']);nas_receipt=Path(str(nas)+'.tensor_digests.json')
result['parent_checkpoint']={**point,'source_bytes':local.stat().st_size,'local_receipt_sha256':hashlib.sha256(receipt.read_bytes()).hexdigest(),'nas_path':str(nas),'nas_bytes':nas.stat().st_size,'nas_receipt_equal':receipt.read_bytes()==nas_receipt.read_bytes()}
bundle('parent_end_record.json',prun/'run_end_record.json')
bundle('serial_launch.json',work/'serial_launch.json')
bundle('parent_lineage.jsonl',parent/'RUN_LINEAGE.jsonl')
print('CL829_RETRY_CURRENT',json.dumps(result,sort_keys=True))
print('CL829_RETRY_RUNTIME_FILES',json.dumps(files,sort_keys=True))
CL829_RETRY_CURRENT
