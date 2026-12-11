set -euo pipefail
date -Iseconds
nvidia-smi --query-gpu=index,uuid,pci.bus_id,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
vmstat 1 2
/usr/bin/python3 -I -S -B - <<'CL829_NAS_CURRENT'
import base64,hashlib,json,os,time
from datetime import datetime,timezone
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241')
package=root/'evo_nas_20261205'
work=root/'formal_training_nas_20261205'
def read(path):return json.loads(path.read_bytes()) if path.is_file() else None
def tail(path):
    if not path.is_file():return None
    with path.open('rb') as stream:
        stream.seek(max(0,path.stat().st_size-8192));lines=stream.read().splitlines()
    return lines[-1].decode('utf-8','replace') if lines else None
files=[]
def bundle(name,path):
    if path.is_file():
        raw=path.read_bytes();files.append({'name':name,'path':str(path),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),'base64':base64.b64encode(raw).decode()})
result={'observed_utc':datetime.now(timezone.utc).isoformat(),'perf_counter_at_read':time.perf_counter(),
        'serial_launch':read(work/'serial_launch.json'),'serial_exit':read(work/'serial_exit.json'),'seeds':[]}
for job in read(package/'TARGET_NAS_PARSE_RECEIPT.json'):
    seed=job['seed'];job_work=work/('s'+str(seed));document=read(Path(job['config']['path']))
    fields=document['fields'];output=Path(fields['output_dir']['value'])
    info={'seed':seed,'mode':job['mode'],'attempt_id':fields['run_identity']['value'],
          'config_sha256':job['config']['sha256'],'launch':read(job_work/'launch.json'),
          'exit':read(job_work/'exit.json'),'stdout_tail':tail(job_work/'stdout.txt'),'stderr_tail':tail(job_work/'stderr.txt')}
    parents=fields['parent_roots']['value'];parents=parents if isinstance(parents,list) else []
    points=[]
    for base in [Path(p['path']) for p in parents]+[output]:
        lineage=base/'RUN_LINEAGE.jsonl'
        if lineage.is_file():
            points += [json.loads(line) for line in lineage.read_bytes().splitlines() if json.loads(line)['kind']=='checkpoint_complete']
    info['completed_epochs_in_chain']=max([row['epoch'] for row in points] or [0])
    archive=Path(document['mtr']['replica']['path'])
    info['nas_replicas_with_readback_receipts']=sum(Path(str(p)+'.tensor_digests.json').is_file() for p in archive.glob('*.ckpt.replica'))
    runs=list((output/'runs').glob('*')) if (output/'runs').is_dir() else []
    if len(runs)==1:
        run=runs[0];info.update(run_dir=str(run),last_step=tail(run/'step_log_rank0.jsonl'),last_event=tail(run/'run_events.jsonl'),end_record=read(run/'run_end_record.json'))
        record=read(run/'run_record.json')
        if record:
            info['effective_replica']=record['values']['mtr']['replica']
            info['loaded_config_sha256']=record['config_file_sha256']
            info['entry_code_sha256']=record['values']['entry_code_sha256']
            bundle('run_record_s'+str(seed)+'.json',run/'run_record.json')
    if info['launch']:
        pid=info['launch']['pid'];proc=Path('/proc')/str(pid)
        try:
            info['process']={'pid':pid,'cmdline':[arg.decode('utf8','replace') for arg in (proc/'cmdline').read_bytes().split(b'\0') if arg],
                             'io':(proc/'io').read_text(),'memory_status':(proc/'status').read_text()}
        except (FileNotFoundError,PermissionError,ProcessLookupError):info['process']=None
    result['seeds'].append(info)
timing=[]
for attempt,run_id,epoch in [('a0003','afbf17cf9b164e919071f93b55a9d370',1),('a0004','582c7f998b35424aac127279f6582e75',2)]:
    run=root/'runs'/('cl829-mtr-womd-s20261006-'+attempt)/'runs'/run_id
    rows=[json.loads(line) for line in (run/'timing_rank0.jsonl').read_bytes().splitlines()]
    assert len(rows)==7602 and [(r['epoch'],r['batch_idx']) for r in rows]==[(epoch,i) for i in range(7602)]
    timing.append({'attempt':attempt,'epoch':epoch,'microbatches':len(rows),'samples':sum(r['samples'] for r in rows),
                   'training_span_seconds':sum(r['before_batch_s']+r['batch_s'] for r in rows),
                   'batch_span_seconds':sum(r['batch_s'] for r in rows),
                   'between_batch_seconds':sum(r['before_batch_s'] for r in rows),
                   'epoch_start_perf_counter':rows[0]['end_s']-rows[0]['batch_s']-rows[0]['before_batch_s']})
result['completed_timing_windows']=timing
result['host_meminfo']={line.split(':',1)[0]:line.split(':',1)[1].strip() for line in Path('/proc/meminfo').read_text().splitlines() if line.split(':',1)[0] in ('MemAvailable','MemTotal')}
bundle('serial_launch.json',work/'serial_launch.json')
print('CL829_NAS_CURRENT',json.dumps(result,sort_keys=True))
print('CL829_NAS_RUNTIME_FILES',json.dumps(files,sort_keys=True))
CL829_NAS_CURRENT
