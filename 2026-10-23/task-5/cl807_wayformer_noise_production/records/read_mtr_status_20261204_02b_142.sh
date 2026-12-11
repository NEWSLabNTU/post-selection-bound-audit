#!/usr/bin/env bash
set -eu
exec /usr/bin/python3 -I -S -B - <<'PY'
from datetime import datetime,timedelta
from hashlib import sha256
from pathlib import Path
from statistics import median
import json,time

def readjson(p):return json.loads(p.read_bytes())
def lines(p):
    out=[]
    if p.is_file():
        for s in p.read_text(errors='replace').splitlines():
            try:out.append(json.loads(s))
            except ValueError:pass
    return out
def alive(pid,ticks,command):
    p=Path('/proc')/str(pid)
    try:return (p/'stat').read_text().split(') ',1)[1].split()[19]==str(ticks) and [s.decode() for s in (p/'cmdline').read_bytes().split(b'\0') if s]==command
    except FileNotFoundError:return False
def checked(p,want):
    raw=p.read_bytes()
    if sha256(raw).hexdigest()!=want:raise ValueError('bound bytes differ: '+str(p))
    return raw
def emit(tag,v):print(tag,json.dumps(v,sort_keys=True),flush=True)

out=Path('/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002');rid='bb2dada56e5546769cbf5c08950e2de9';run=out/'runs'/rid
configpath=Path('/tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261006/MTR_NUPLAN_S20261006_NAS_A0002.json')
config=json.loads(checked(configpath,'844b1be6f1bf9fd5e67e4789a68037d113769179f955fbcc90f5c8fa5b112b24'))
producer=Path('/tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/entry/train_entry.py');checked(producer,'1bfdeee05e7ff1ac2f9b9ab89977a7dd54bf848157305bf6c1c6102a5d7c41c0')
command=['/home/thsxw/cl464/venv310/bin/python','-B',str(producer),'--mode','train','--config',str(configpath),'--config-sha256','844b1be6f1bf9fd5e67e4789a68037d113769179f955fbcc90f5c8fa5b112b24']
m_alive=alive(632320,'278703683',command);lineage=lines(out/'RUN_LINEAGE.jsonl');mine=[r for r in lineage if r.get('run_id')==rid]
checkpoints=[r for r in mine if r.get('kind')=='checkpoint_complete'];complete=max([r['epoch'] for r in checkpoints],default=0)
tp=run/'timing_rank0.jsonl';stat=tp.stat()
if (stat.st_dev,stat.st_ino)!=(2080,83100216):raise ValueError('bound MTR stream identity differs')
rows=lines(tp);groups={}
for r in rows:
    if 'batch_s' not in r or 'epoch' not in r:continue
    g=groups.setdefault(r['epoch'],dict(epoch=r['epoch'],rows=0,max_batch_idx=-1,first_end_s=r['end_s'],last_end_s=r['end_s'],batch_s_sum=0.,supply_s_sum=0.))
    g['rows']+=1;g['max_batch_idx']=max(g['max_batch_idx'],r['batch_idx']);g['last_end_s']=r['end_s'];g['batch_s_sum']+=r['batch_s'];g['supply_s_sum']+=r['before_batch_s']
for ep,g in groups.items():
    g['mean_batch_s']=g['batch_s_sum']/g['rows'];g['mean_supply_s']=g['supply_s_sum']/g['rows']
    prev=groups.get(ep-1);g['end_to_end_epoch_s']=g['last_end_s']-prev['last_end_s'] if prev else None
    g['published_complete']=ep<=complete
found=[]
def find(v):
    if isinstance(v,dict):
        for k,q in v.items():
            if k=='max_epochs':
                if isinstance(q,int):found.append(q)
                elif isinstance(q,dict):
                    for field in ('value','resolved','selected'):
                        if isinstance(q.get(field),int):found.append(q[field]);break
            else:find(q)
    elif isinstance(v,list):
        for q in v:find(q)
find(config)
target_epochs=found[0] if found and len(set(found))==1 else None
events_m=lines(run/'run_events.jsonl');end=readjson(run/'run_end_record.json') if (run/'run_end_record.json').is_file() else None
now_m=datetime.now().astimezone();age=time.time()-stat.st_mtime;latest=rows[-1] if rows else None
full=[groups[e] for e in sorted(groups) if e<=complete];bpe=median([g['max_batch_idx']+1 for g in full[-3:]]) if full else None
recentdur=[g['end_to_end_epoch_s'] for g in full[-3:] if g['end_to_end_epoch_s'] and g['end_to_end_epoch_s']>0]
wall=median(recentdur) if recentdur else None;fraction=0.
if latest and bpe and latest['epoch']>complete:fraction=min(1.,(latest['batch_idx']+1)/bpe)
progress=complete+fraction;eta_m=None;remaining_m=None
if m_alive and end is None and age<60 and wall and isinstance(target_epochs,int):
    remaining_m=max(0,target_epochs-progress)*wall/3600;eta_m=(now_m+timedelta(hours=remaining_m)).isoformat(timespec='seconds')
emit('MTR_NUPLAN_CURRENT_STATUS',dict(observed_at=now_m.isoformat(timespec='milliseconds'),pid=632320,process_identity_alive=m_alive,run_id=rid,config_sha256='844b1be6f1bf9fd5e67e4789a68037d113769179f955fbcc90f5c8fa5b112b24',config_target_epochs=target_epochs,completed_checkpoint_epochs=complete,last_checkpoint=checkpoints[-1] if checkpoints else None,current_timing=latest,timing_rows=len(rows),timing_age_seconds=age,batches_per_epoch=bpe,current_epoch_fraction=fraction,latest_120_mean_batch_s=sum(r['batch_s'] for r in rows[-120:])/len(rows[-120:]) if rows else None,latest_120_median_batch_s=median([r['batch_s'] for r in rows[-120:]]) if rows else None,recent_epochs=full[-5:]+[g for ep,g in groups.items() if ep>complete],recent_complete_epoch_wall_median_s=wall,projected_remaining_hours=remaining_m,projected_completion_at=eta_m,run_end_record=end,recent_events=events_m[-6:],root_metadata_names=sorted(p.name for p in out.iterdir() if p.is_file()),forecast_limit='Recent complete epoch endpoint intervals include between-epoch publication and supply time; startup is excluded. Estimate assumes recent wall pace continues; final checkpoint replication/end overhead may add time.'))
PY
