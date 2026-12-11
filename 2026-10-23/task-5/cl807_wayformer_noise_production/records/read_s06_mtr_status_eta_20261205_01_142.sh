#!/usr/bin/env bash
set -eu
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
exec /usr/bin/python3 -I -S -B - <<'PY'
from pathlib import Path
from datetime import datetime,timedelta
from hashlib import sha256
from collections import deque
import json,time,statistics,traceback

def read(p):return json.loads(p.read_bytes())
def stamp(t):return datetime.fromtimestamp(t).astimezone().isoformat(timespec='seconds')
def process(pid,ticks,command):
    p=Path('/proc')/str(pid)
    try:
        actual=[v.decode() for v in (p/'cmdline').read_bytes().split(b'\0') if v]
        return dict(alive=(p/'stat').read_text().split(') ',1)[1].split()[19]==str(ticks) and actual==command,command=actual)
    except FileNotFoundError:return dict(alive=False,command=None)
def events(p,prefix):
    if not p.is_file():return []
    out=[]
    for s in p.read_text(errors='replace').splitlines():
        if s.startswith(prefix+' '):out.append(json.loads(s.split(' ',1)[1]))
    return out
def jsonlines(p):
    if not p.is_file():return []
    rows=[]
    for s in p.read_text(errors='replace').splitlines():
        try:rows.append(json.loads(s))
        except json.JSONDecodeError:pass
    return rows

try:
    base=Path('/tmp3/thsxw_wf/cl807');stage=base/'s06_resume_memory_v5';trace=stage/'attempt01'
    target=base/'production_s20261006_r1';old=base/'s06_production_r4'
    release=old/'PRODUCTION_RELEASE_APPROVED_CL807_S06_NAS_r4.json';raw=release.read_bytes()
    want='cb90f81867dcd0ed25e097a869b3cbc3d556e99702d1e512aad3893ce4227f23'
    assert sha256(raw).hexdigest()==want and (target/'PRODUCTION_RELEASE.json').read_bytes()==raw,'prediction release differs'
    doc=json.loads(raw);cfgraw=(stage/'CONTINUATION_S06_MIG_MEMORY_v5.json').read_bytes()
    assert sha256(cfgraw).hexdigest()=='232c09b5b4be26bda3c55224098b473e39154f1a0d74331dba3060c5613265be','continuation differs'
    cfg=json.loads(cfgraw);launch=read(trace/'launch.json')
    assert launch['prediction_release_sha256']==want and launch['continuation_sha256']==sha256(cfgraw).hexdigest(),'launch differs'
    assert sha256((stage/'run_cl807_resume_memory_v5.py').read_bytes()).hexdigest()==cfg['wrapper_sha256'],'wrapper differs'
    assert sha256((target/'records/MTR_BASELINE.json').read_bytes()).hexdigest()==cfg['fixed_baseline_sha256'],'fixed baseline differs'
    proc=process(launch['pid'],launch['pid_start_ticks'],launch['command'])
    exitpath=trace/'exit.txt';exitcode=int(exitpath.read_text()) if exitpath.is_file() else None
    cache=Path('/home/thsxw/labdrive_home/wayformer_cl807/history_7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d')
    idxraw=(cache/'INDEX.json').read_bytes()
    assert sha256(idxraw).hexdigest()=='7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d','NAS index differs'
    weights={}
    for r in json.loads(idxraw)['windows']:
        k=sum(s is not None for s in r['slot_ids'])-1;L=len(r['candidate_ids'])
        weights[r['window_id']]=dict(N1=k*L,N1b=k*L,N2=1+k+k*L)
    shares=[];indices={};data=target/'data_production'
    for method,a,v in doc['shares']:
        name=method+'_a'+str(a)+'_'+v;d=data/name;expected={w for w,x in weights.items() if x[method]>0}
        r=dict(name=name,method=method,version=v,required_windows=len(expected),required_actions=sum(weights[w][method] for w in expected),finished=False,committed_windows=0,committed_actions=0)
        if d.is_dir():
            header=read(d/'HEADER.json')
            assert (header['production_release_sha256'],header['production_entry_sha256'],header['seed'])==(want,doc['entry_sha256'],20261006),'share identity differs'
            pairs={p.stem:p for p in d.glob('*.json') if p.name not in ('HEADER.json','INDEX.json') and (d/(p.stem+'.npz')).is_file()}
            assert not set(pairs)-expected,'unexpected committed window'
            r.update(committed_windows=len(pairs),committed_actions=sum(weights[w][method] for w in pairs))
            if pairs:r['latest_commit_at']=stamp(max(p.stat().st_mtime for p in pairs.values()))
            if (d/'INDEX.json').is_file():
                ix=read(d/'INDEX.json')
                assert ix['identity']==header and len(ix['windows'])==len(expected) and {x['window_id'] for x in ix['windows']}==expected,'index identity/membership differs'
                assert set(pairs)==expected,'index/pairs differ'
                assert all((d/x['file']).stat().st_size==x['bytes'] for x in ix['windows']),'indexed file size differs'
                r['finished']=True;r['index_sha256']=sha256((d/'INDEX.json').read_bytes()).hexdigest();indices[name]=ix
        shares.append(r)
    current=next((r for r in shares if not r['finished'] and (data/r['name']).is_dir()),None)
    now=time.time();start=datetime.fromisoformat(launch['at']).timestamp()
    if current:
        files=list((data/current['name']).glob('*.json'))
        pairs=[p for p in files if p.name not in ('HEADER.json','INDEX.json') and (p.parent/(p.stem+'.npz')).is_file()]
        oldpairs=[p for p in pairs if p.stat().st_mtime<start]
        current.update(reused_windows_at_resume=len(oldpairs),new_windows_since_resume=len(pairs)-len(oldpairs))
        beforefiles=[p for p in (target/'records').glob(current['name']+'*.gpu.before.json')]
        if beforefiles:
            bp=max(beforefiles,key=lambda p:p.stat().st_mtime);br=read(bp)
            current['gpu_before_record']=str(bp);current['phase_start']=br.get('time')
    stdoutpath=trace/'stdout.txt';stderrpath=trace/'stderr.txt'
    history=events(old/'production_exec_01/stdout.txt','CL807_SHARE')+events(stdoutpath,'CL807_SHARE')
    rates={};timings=[]
    for e in history:
        if e.get('seconds',0)<=0:continue
        timings.append(e)
        if e.get('resumed_windows',0):continue
        name=e['share'];key=(name.split('_a')[0],name.rsplit('_',1)[1]);q=rates.setdefault(key,[0,0.]);q[0]+=e['rows'];q[1]+=e['seconds']
    remaining=[]
    total=sum(r['required_actions'] for r in shares);done=sum(r['committed_actions'] for r in shares)
    for r in shares:
        if r['finished']:continue
        key=(r['method'],r['version']);q=rates.get(key);basis='same_method_version_nonresumed_share_wall'
        if not q:
            group=[q for (m,v),q in rates.items() if m==r['method']]
            if group:q=[sum(x[0] for x in group),sum(x[1] for x in group)];basis='same_method_other_version_nonresumed_share_wall'
            else:
                group=list(rates.values());q=[sum(x[0] for x in group),sum(x[1] for x in group)];basis='unmeasured_method_other_share_wall'
        speed=q[0]/q[1] if q and q[1] else None
        todo=r['required_actions']-r['committed_actions'];remaining.append(dict(share=r['name'],actions=todo,rate=speed,basis=basis,seconds=todo/speed if speed else None))
    eta=None
    if proc['alive'] and exitcode is None and remaining and all(x['seconds'] is not None for x in remaining):eta=stamp(now+sum(x['seconds'] for x in remaining))
    receipts={p.name:p.read_text().strip() for p in trace.glob('*_exit.txt')}
    manifest=target/'records/PRODUCTION_PREDICTION_MANIFEST.json';manifestinfo=dict(exists=manifest.is_file())
    if manifest.is_file():
        mr=manifest.read_bytes();md=json.loads(mr);manifestinfo.update(path=str(manifest),sha256=sha256(mr).hexdigest(),keys=list(md),record=md if len(mr)<6000 else None)
    me=events(stdoutpath,'CL807_PRODUCTION_MANIFEST');manifestinfo['producer_events']=me
    latest_guard=None
    if current:
        guards=list((target/'records').glob(current['name']+'*.gpu.json'))
        if guards:
            gp=max(guards,key=lambda p:p.stat().st_mtime);gr=gp.read_bytes();latest_guard=dict(path=str(gp),sha256=sha256(gr).hexdigest(),record=json.loads(gr))
    result=dict(observed_at=stamp(now),attempt=str(trace),launch_at=launch['at'],launcher_pid=launch['pid'],launcher=proc,exit_code=exitcode,exit_path=str(exitpath),share_exit_records=receipts,finished_shares=sum(r['finished'] for r in shares),total_shares=len(shares),current_share=current,shares=shares,committed_actions=done,total_actions=total,completed_share_timings=timings,remaining_estimate=remaining,eta=eta,eta_limit='Nonresumed share wall time includes loading/NAS/forward/writes; unseen methods extrapolate. Final manifest duration unmeasured. No ETA if current attempt stopped.',manifest=manifestinfo,latest_guard=latest_guard,original_historical_exit=(old/'production_exec_01/exit.txt').read_text().strip())
    print('CL807_S06_SNAPSHOT',json.dumps(result,sort_keys=True),flush=True)
    if stderrpath.is_file() and stderrpath.stat().st_size:print('CL807_S06_CURRENT_STDERR_RAW',stderrpath.read_text(errors='replace')[-16000:],flush=True)
    print('CL807_S06_CURRENT_STDOUT_TAIL',stdoutpath.read_text(errors='replace')[-5000:],flush=True)
except Exception:print('CL807_S06_SNAPSHOT_ERROR',traceback.format_exc(),flush=True)

try:
    out=Path('/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002');rid='bb2dada56e5546769cbf5c08950e2de9';run=out/'runs'/rid
    cfgpath=Path('/tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261006/MTR_NUPLAN_S20261006_NAS_A0002.json')
    assert sha256(cfgpath.read_bytes()).hexdigest()=='844b1be6f1bf9fd5e67e4789a68037d113769179f955fbcc90f5c8fa5b112b24','MTR config differs'
    command=['/home/thsxw/cl464/venv310/bin/python','-B','/tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/entry/train_entry.py','--mode','train','--config',str(cfgpath),'--config-sha256','844b1be6f1bf9fd5e67e4789a68037d113769179f955fbcc90f5c8fa5b112b24']
    proc=process(632320,'278703683',command)
    record=read(run/'run_record.json');values=record['values'];targetepochs=values['max_epochs']
    assert record['config_file_sha256']=='844b1be6f1bf9fd5e67e4789a68037d113769179f955fbcc90f5c8fa5b112b24','run identity differs'
    lineage=jsonlines(out/'RUN_LINEAGE.jsonl');cp=[r for r in lineage if r.get('kind')=='checkpoint_complete' and r.get('run_id')==rid]
    completed=max((r['epoch'] for r in cp),default=0)
    timing=run/'timing_rank0.jsonl';st=timing.stat();assert st.st_dev==2080 and st.st_ino==83100216,'bound timing inode differs'
    ep={};tail=deque(maxlen=600);last=None;bad=0
    with timing.open() as f:
        for s in f:
            try:r=json.loads(s)
            except json.JSONDecodeError:bad+=1;continue
            e=r['epoch'];q=ep.setdefault(e,dict(count=0,min_batch=r['batch_idx'],max_batch=r['batch_idx'],first_end_s=r['end_s'],last_end_s=r['end_s'],batch_s=0.,before_batch_s=0.))
            q['count']+=1;q['min_batch']=min(q['min_batch'],r['batch_idx']);q['max_batch']=max(q['max_batch'],r['batch_idx']);q['last_end_s']=r['end_s'];q['batch_s']+=r['batch_s'];q['before_batch_s']+=r.get('before_batch_s',0.);tail.append(r);last=r
    cycles=[dict(epoch=e,seconds=ep[e+1]['first_end_s']-ep[e]['first_end_s']) for e in sorted(ep) if e+1 in ep]
    recent=cycles[-3:];cycle=statistics.mean(x['seconds'] for x in recent) if recent else None
    n=ep[max(e for e in ep if e<last['epoch'])]['count'] if any(e<last['epoch'] for e in ep) else None
    fraction=last['epoch']-1+(last['batch_idx']+1)/n if n else None
    endpath=run/'run_end_record.json';terminal=read(endpath) if endpath.is_file() else None
    now=time.time();age=now-st.st_mtime;eta=None
    if proc['alive'] and not terminal and cycle and fraction is not None and age<300:eta=stamp(now+max(0,targetepochs-fraction)*cycle-age)
    ev=jsonlines(run/'run_events.jsonl')
    ends=[r for r in lineage if 'end' in r.get('kind','') or 'fail' in r.get('kind','')]
    result=dict(observed_at=stamp(now),run_id=rid,output=str(out),pid=632320,process=proc,target_epochs=targetepochs,completed_checkpoint_epochs=completed,complete_checkpoint_count=len(cp),last_complete_checkpoint=cp[-1] if cp else None,current_timing=last,timing_age_s=age,timing_mtime=stamp(st.st_mtime),timing_read_partial_rows=bad,current_epoch_batches=ep.get(last['epoch']) if last else None,batches_per_completed_epoch=n,latest_600_batch_median_s=statistics.median(r['batch_s'] for r in tail),latest_600_batch_mean_s=statistics.mean(r['batch_s'] for r in tail),latest_600_supply_mean_s=statistics.mean(r.get('before_batch_s',0.) for r in tail),recent_epoch_cycles=recent,mean_recent_epoch_wall_s=cycle,epoch_training_fraction=fraction,eta=eta,eta_limit='Last three first-batch-to-next-epoch-first-batch wall periods include supply/checkpoint/archival overhead. Final publication/termination duration may vary; current timing epoch is not completed checkpoint epoch.',terminal_record=terminal,lineage_end_records=ends[-3:],last_events=ev[-3:],recent_epoch_timing=[dict(epoch=e,**ep[e]) for e in sorted(ep)[-4:]])
    print('MTR_TRAINING_SNAPSHOT',json.dumps(result,sort_keys=True),flush=True)
except Exception:print('MTR_TRAINING_SNAPSHOT_ERROR',traceback.format_exc(),flush=True)
PY
