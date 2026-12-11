set -euo pipefail
date -Iseconds
/usr/bin/python3 -I -S -B - <<'CL829_PAIR_STATE'
import hashlib,json,os
from datetime import datetime,timezone
from pathlib import Path
pairs=[('M_X',4065366,'/home/thsxw/cl417_exposure/mx_s20261008/code/configs/cl417-mx-s20261008-v3.json'),('M_Y',68645,'/home/thsxw/cl417_exposure/my_s20261008/code/configs/cl417-my-s20261008-v3.json')]
results=[]
for arm,pid,config in pairs:
    path=Path(config); raw=path.read_bytes(); doc=json.loads(raw); fields=doc['fields']
    values={k:(v['value'] if isinstance(v,dict) and 'value' in v else v) for k,v in fields.items()}
    result={'arm':arm,'pid':pid,'config':config,'config_sha256':hashlib.sha256(raw).hexdigest(),'selected_values':{key:values.get(key) for key in ('run_identity','output_dir','write_domain','max_epochs','seed','gpu_bus_id')},'matching_runs':[]}
    for run in sorted((Path(values['output_dir'])/'runs').glob('*')):
        record=run/'run_record.json'
        if not record.is_file():continue
        loaded=json.loads(record.read_bytes())
        if loaded.get('config_file_sha256')!=result['config_sha256']:continue
        end=run/'run_end_record.json'; steps=run/'step_log_rank0.jsonl'
        last=None
        if steps.is_file():
            with steps.open('rb') as stream:
                stream.seek(max(0,steps.stat().st_size-8192)); rows=stream.read().splitlines()
            if rows:
                row=json.loads(rows[-1]); last={key:row.get(key) for key in ('epoch','batch_idx','global_step','indices_count')}
        result['matching_runs'].append({'run_dir':str(run),'run_identity':loaded.get('run_identity'),'run_id':run.name,'end_record_path':str(end),'end_record':json.loads(end.read_bytes()) if end.is_file() else None,'last_step':last})
    proc=Path('/proc')/str(pid)
    try:
        status=(proc/'stat').read_text(); result['start_ticks']=int(status.rsplit(')',1)[1].split()[19]); result['current_arguments']=[v.decode('utf-8','replace') for v in (proc/'cmdline').read_bytes().split(b'\0') if v]
    except (FileNotFoundError,PermissionError,ProcessLookupError):result['process_present']=False
    results.append(result)
print('CL829_PAIR_STATE',json.dumps({'observed_utc':datetime.now(timezone.utc).isoformat(),'pairs':results},sort_keys=True))
CL829_PAIR_STATE
