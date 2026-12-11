set -euo pipefail
/usr/bin/python3 -I -S -B - <<'CL829_TIMING_READ'
import json,time
from datetime import datetime,timezone
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241')
run=root/'runs/cl829-mtr-womd-s20261006-a0008/runs/21069051737146fc9746355559f7e7d1'
p=run/'timing_rank0.jsonl';raw=p.read_bytes();lines=raw.splitlines()
if raw and not raw.endswith(b'\n'):lines=lines[:-1]
rows=[json.loads(line) for line in lines]
result={'observed_utc':datetime.now(timezone.utc).isoformat(),'timing_source':str(p),'epochs':[]}
for epoch in sorted({r['epoch'] for r in rows}):
    group=[r for r in rows if r['epoch']==epoch]
    assert [r['batch_idx'] for r in group]==list(range(len(group)))
    def summarize(block):
        before=sum(r['before_batch_s'] for r in block);batch=sum(r['batch_s'] for r in block)
        return {'microbatches':len(block),'samples':sum(r['samples'] for r in block),'training_span_seconds':before+batch,
                'batch_seconds':batch,'between_batch_seconds':before,'microbatches_per_second':len(block)/(before+batch)}
    result['epochs'].append({'epoch':epoch,'full':len(group)==7602,'all_rows':summarize(group),
        'latest_512':summarize(group[-512:]),'first_perf_counter':group[0]['end_s']-group[0]['batch_s']-group[0]['before_batch_s'],
        'last_perf_counter':group[-1]['end_s']})
current=[r for r in rows if r['epoch']==6]
n=len(current);start=max(0,n-512)
matched=[]
for epoch in (4,5,6):
    group=[r for r in rows if r['epoch']==epoch]
    if len(group)<n:raise ValueError('Matched production prefix is unavailable')
    matched.append({'epoch':epoch,'prefix':summarize(group[:n]),'matched_latest_512':summarize(group[start:n])})
print('CL829_MATCHED_PRODUCTION_TIMING',json.dumps({'observed_utc':result['observed_utc'],'matched_microbatches':n,'latest_indices':[start,n-1],'epochs':matched},sort_keys=True))
CL829_TIMING_READ
