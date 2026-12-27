set -eu
date -Is
hostname
nvidia-smi -i 1 --query-gpu=index,uuid,memory.free --format=csv,noheader,nounits
nvidia-smi -i 1 --query-compute-apps=gpu_uuid,pid --format=csv,noheader,nounits
ps -p 778564 -o pid,etime,comm
sha256sum /tmp3/thsxw_wf/womd_v1/configs/womd-s20261008-v1-application-corrected.json
/usr/bin/python3 -I -S -B - <<'PY'
import json, os, time, datetime
p='/tmp3/thsxw_wf/womd_v1/train/womd-s20261008-v1/runs/f41ce3af9768476eb73998c11e868ab3/'
def recent(name,n):
    with open(p+name,'rb') as f:
        f.seek(0,2)
        f.seek(max(0,f.tell()-n))
        return [json.loads(x) for x in f.read().split(b'\n')[1:-1]]
t=recent('timing_rank0.jsonl',6500000)
s=recent('step_log_rank0.jsonl',9000)[-1]
def step(r):return (r['epoch']-1)*3801+r['batch_idx']+1
print('CURRENT',s['epoch'],s['batch_idx'],s['global_step'],'of',3801*150,'remaining',3801*150-s['global_step'])
assert step(s)==s['global_step']
e=t[-1]
print('TIMING_LAST', step(e),'age', round(time.perf_counter()-e['end_s'],1))
for span in [14400,7200,3600,1800,600]:
    b=next(z for z in t if z['end_s'] >= e['end_s']-span)
    dt=e['end_s']-b['end_s']
    sec=dt/(step(e)-step(b))
    print('ETA window_s',round(dt,1),'steps',step(b),step(e),'s/step',round(sec,5),'end',datetime.datetime.fromtimestamp(time.time()+(3801*150-s['global_step'])*sec).isoformat(timespec='seconds'))
PY
date -Is
