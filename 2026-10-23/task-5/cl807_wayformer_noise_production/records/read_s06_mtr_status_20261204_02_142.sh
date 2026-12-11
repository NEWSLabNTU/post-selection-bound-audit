#!/usr/bin/env bash
set -eu
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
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

stage=Path('/tmp3/thsxw_wf/cl807/s06_resume_memory_v5');attempt=stage/'attempt01'
cfg=json.loads(checked(stage/'CONTINUATION_S06_MIG_MEMORY_v5.json','232c09b5b4be26bda3c55224098b473e39154f1a0d74331dba3060c5613265be'))
launch=readjson(attempt/'launch.json')
checked(Path(launch['entry']),launch['wrapper_sha256'])
root=stage.parent/'s06_production_r4';target=stage.parent/'production_s20261006_r1'
want='cb90f81867dcd0ed25e097a869b3cbc3d556e99702d1e512aad3893ce4227f23'
release_raw=checked(root/'PRODUCTION_RELEASE_APPROVED_CL807_S06_NAS_r4.json',want);doc=json.loads(release_raw)
if launch['prediction_release_sha256']!=want or (target/'PRODUCTION_RELEASE.json').read_bytes()!=release_raw:raise ValueError('prediction identity differs')
checked(root/'run_cl807_production_nas_r4.py',doc['entry_sha256'])
rawindex=checked(Path('/home/thsxw/labdrive_home/wayformer_cl807/history_7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d/INDEX.json'),'7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d')
weights={}
for r in json.loads(rawindex)['windows']:
    k=sum(s is not None for s in r['slot_ids'])-1;L=len(r['candidate_ids'])
    weights[r['window_id']]=dict(N1=k*L,N1b=k*L,N2=1+k+k*L)
shares=[];data=target/'data_production';finished=set()
for method,a,version in doc['shares']:
    name=method+'_a'+str(a)+'_'+version;p=data/name
    required={wid for wid,v in weights.items() if v[method]>0}
    pairs={};complete=False
    if p.is_dir():
        header=readjson(p/'HEADER.json')
        if (header['production_release_sha256'],header['production_entry_sha256'],header['seed'])!=(want,doc['entry_sha256'],20261006):raise ValueError('share binding differs')
        pairs={x.stem:x for x in p.glob('*.json') if x.name not in ('HEADER.json','INDEX.json') and (p/(x.stem+'.npz')).is_file()}
        if set(pairs)-required:raise ValueError('unexpected window')
        if (p/'INDEX.json').is_file():
            idx=readjson(p/'INDEX.json')
            if idx['identity']!=header or {r['window_id'] for r in idx['windows']}!=required or len(idx['windows'])!=len(required):raise ValueError('index differs')
            complete=True;finished.add(name)
    shares.append(dict(name=name,method=method,version=version,finished=complete,committed_windows=len(pairs),required_windows=len(required),committed_actions=sum(weights[w][method] for w in pairs),required_actions=sum(weights[w][method] for w in required),last_commit_at=datetime.fromtimestamp(max(x.stat().st_mtime for x in pairs.values())).astimezone().isoformat(timespec='milliseconds') if pairs else None))
stdout=(attempt/'stdout.txt').read_text(errors='replace');stderr=(attempt/'stderr.txt').read_text(errors='replace')
allout=(root/'production_exec_01/stdout.txt').read_text(errors='replace')+'\n'+stdout
events=[json.loads(s.split(' ',1)[1]) for s in allout.splitlines() if s.startswith('CL807_SHARE ')]
for s in stdout.splitlines():
    if s.startswith('CL807_PRODUCTION_ENTRY '):
        e=json.loads(s.split(' ',1)[1])
        if e['release_sha256']!=want or e['entry_sha256']!=doc['entry_sha256']:raise ValueError('loaded entry differs')
now=datetime.now().astimezone();exitpath=attempt/'exit.txt';exitcode=int(exitpath.read_text()) if exitpath.is_file() else None
is_alive=alive(launch['pid'],launch['pid_start_ticks'],launch['command'])
current=next((r for r in shares if not r['finished'] and r['committed_windows']),None)
rates={};timings=[]
for e in events:
    if e['share'] not in finished:continue
    name=e['share'];method=name.split('_a')[0];version=name.rsplit('_',1)[1]
    reused=671026 if name=='N1b_a0_S' else 0
    count=e['rows']-reused;q=rates.setdefault((method,version),[0,0.]);q[0]+=count;q[1]+=e['seconds']
    timings.append(dict(share=name,rows=e['rows'],reused_actions=reused,new_actions=count,seconds=e['seconds'],effective_new_actions_per_second=count/e['seconds']))
if current:
    name=current['name'];before=list((target/'records').glob(name+'*.gpu.before.json'))
    before=[p for p in before if p.stat().st_mtime>=datetime.fromisoformat(launch['at']).timestamp()]
    if before:
        p=max(before,key=lambda p:p.stat().st_mtime);start=datetime.fromisoformat(readjson(p)['time']);secs=(now-start).total_seconds()
        count=current['committed_actions']-(671026 if name=='N1b_a0_S' else 0)
        current.update(phase_started_at=start.isoformat(),effective_new_actions_per_second=count/secs,new_actions_since_resume=count,elapsed_seconds=secs)
        if is_alive and exitcode is None and count>0:
            q=rates.setdefault((current['method'],current['version']),[0,0.]);q[0]+=count;q[1]+=secs
    receipts={}
    for p in sorted((target/'records').glob(name+'*.gpu.json')):receipts[p.name]=readjson(p)
    current['gpu_receipts']=receipts
remaining=[]
for r in shares:
    if r['finished']:continue
    key=(r['method'],r['version']);group=[v for k,v in rates.items() if k[0]==r['method']]
    if key in rates:count,secs=rates[key];basis='same_method_version'
    elif group:count,secs=sum(v[0] for v in group),sum(v[1] for v in group);basis='same_method_other_version'
    else:count,secs=sum(v[0] for v in rates.values()),sum(v[1] for v in rates.values());basis='unmeasured_method_overall_active_phase_rate'
    rate=count/secs if count and secs else None
    remaining.append(dict(share=r['name'],remaining_actions=r['required_actions']-r['committed_actions'],rate=rate,basis=basis,seconds=(r['required_actions']-r['committed_actions'])/rate if rate else None))
eta=None;hours=None
if is_alive and exitcode is None and remaining and all(v['seconds'] is not None for v in remaining):
    hours=sum(v['seconds'] for v in remaining)/3600;eta=(now+timedelta(hours=hours)).isoformat(timespec='seconds')
exit_records={p.name:p.read_text().strip() for p in attempt.glob('*exit.txt')}
manifest=target/'records/PRODUCTION_PREDICTION_MANIFEST.json';mf=None
if manifest.is_file():
    b=manifest.read_bytes();d=json.loads(b);mf=dict(path=str(manifest),sha256=sha256(b).hexdigest(),top_level_keys=list(d) if isinstance(d,dict) else None)
emit('CL807_S06_CURRENT_STATUS',dict(observed_at=now.isoformat(timespec='milliseconds'),attempt=str(attempt),launcher_pid=launch['pid'],launcher_alive=is_alive,continuation_sha256=launch['continuation_sha256'],finished_shares=len(finished),total_shares=20,current_share=current,shares=shares,total_actions=sum(r['required_actions'] for r in shares),committed_actions=sum(r['committed_actions'] for r in shares),exit_records=exit_records,exit_code=exitcode,completed_timings=timings,projection_detail=remaining,projected_remaining_hours=hours,projected_share_completion_at=eta,manifest=mf,original_exit_historical=(root/'production_exec_01/exit.txt').read_text().strip(),forecast_limit='Projection uses measured active phase wall times; reused actions are subtracted for the resumed share. Future unmeasured methods borrow pooled rates. Final manifest overhead is unmeasured. No ongoing ETA is issued after exit.'))
print('CL807_S06_ATTEMPT_STDOUT_TAIL',stdout[-18000:],flush=True)
if stderr:print('CL807_S06_ATTEMPT_STDERR_TAIL',stderr[-18000:],flush=True)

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
values=config.get('values',config);target_epochs=values.get('max_epochs')
if target_epochs is None:
    found=[]
    def find(v):
        if isinstance(v,dict):
            for k,q in v.items():
                if k=='max_epochs':found.append(q)
                else:find(q)
        elif isinstance(v,list):
            for q in v:find(q)
    find(config)
    if len(set(found))==1:target_epochs=found[0]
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
