#!/usr/bin/env bash
set -eu
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
exec /usr/bin/python3 -I -S -B - <<'PY'
from datetime import datetime,timedelta
from hashlib import sha256
import json,time
from pathlib import Path

root=Path('/tmp3/thsxw_wf/cl807/s06_production_r4')
trace=root/'production_exec_01';target=root.parent/'production_s20261006_r1'
release=root/'PRODUCTION_RELEASE_APPROVED_CL807_S06_NAS_r4.json'
want='cb90f81867dcd0ed25e097a869b3cbc3d556e99702d1e512aad3893ce4227f23'
raw=release.read_bytes()
if sha256(raw).hexdigest()!=want:raise ValueError('formal release differs')
doc=json.loads(raw);launch=json.loads((trace/'launch.json').read_bytes())
if launch['release_sha256']!=want or (target/'PRODUCTION_RELEASE.json').read_bytes()!=raw:raise ValueError('actual run differs')
if sha256(Path(launch['entry']).read_bytes()).hexdigest()!=doc['entry_sha256']:raise ValueError('entry bytes differ from loaded identity')
proc=Path('/proc')/str(launch['pid']);alive=False
if proc.exists():
    try:
        ticks=(proc/'stat').read_text().split(') ',1)[1].split()[19]
        cmd=[v.decode() for v in (proc/'cmdline').read_bytes().split(b'\0') if v]
        alive=ticks==launch['pid_start_ticks'] and cmd==launch['launcher_command']
    except FileNotFoundError:pass
exitpath=trace/'exit.txt';exitcode=int(exitpath.read_text()) if exitpath.is_file() else None
cache=Path('/home/thsxw/labdrive_home/wayformer_cl807/history_7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d')
rawindex=(cache/'INDEX.json').read_bytes()
if sha256(rawindex).hexdigest()!='7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d':raise ValueError('accepted NAS index differs')
weights={}
for r in json.loads(rawindex)['windows']:
    k=sum(s is not None for s in r['slot_ids'])-1;L=len(r['candidate_ids'])
    weights[r['window_id']]=dict(N1=k*L,N1b=k*L,N2=1+k+k*L)
headers={};shares=[];finished=set();data=target/'data_production'
for method,a,version in doc['shares']:
    name=method+'_a'+str(a)+'_'+version;directory=data/name
    if not directory.is_dir():continue
    header=json.loads((directory/'HEADER.json').read_bytes())
    if (header['production_release_sha256'],header['production_entry_sha256'],header['protected_training_binding_sha256'],header['nas_input_binding_sha256'],header['seed'])!=(
        want,doc['entry_sha256'],doc['training_control']['binding_sha256'],doc['nas_input']['binding_sha256'],20261006):
        raise ValueError('actual share identity differs')
    headers[name]=header
    expected={wid for wid,value in weights.items() if value[method]>0}
    pairs={p.stem:p for p in directory.glob('*.json') if p.name not in ('HEADER.json','INDEX.json') and (directory/(p.stem+'.npz')).is_file()}
    if set(pairs)-expected:raise ValueError('unexpected committed window')
    index=directory/'INDEX.json'
    complete=index.is_file()
    if complete:
        idx=json.loads(index.read_bytes())
        if idx['identity']!=header or {r['window_id'] for r in idx['windows']}!=expected or len(idx['windows'])!=len(expected):raise ValueError('committed share index differs')
        finished.add(name)
    shares.append(dict(name=name,method=method,version=version,committed_windows=len(pairs),required_windows=len(expected),
        committed_actions=sum(weights[wid][method] for wid in pairs),required_actions=sum(weights[wid][method] for wid in expected),finished=complete))
stdout=(trace/'stdout.txt').read_text(errors='replace')
events=[json.loads(s.split(' ',1)[1]) for s in stdout.splitlines() if s.startswith('CL807_SHARE ')]
manifest_events=[json.loads(s.split(' ',1)[1]) for s in stdout.splitlines() if s.startswith('CL807_PRODUCTION_MANIFEST ')]
entry_events=[json.loads(s.split(' ',1)[1]) for s in stdout.splitlines() if s.startswith('CL807_PRODUCTION_ENTRY ')]
for r in entry_events:
    if r['entry_sha256']!=doc['entry_sha256'] or r['release_sha256']!=want:raise ValueError('loaded entry event differs')
now=datetime.now().astimezone();start=datetime.fromisoformat(launch['at'])
names=[m+'_a'+str(a)+'_'+v for m,a,v in doc['shares']]
current=next((r for r in shares if not r['finished']),None)
rates={};timings=[]
for event in events:
    name=event['share']
    if name not in finished:continue
    method=name.split('_a')[0];version=name.rsplit('_',1)[1]
    key=(method,version);q=rates.setdefault(key,[0,0.]);q[0]+=event['rows'];q[1]+=event['seconds']
    timings.append(dict(share=name,rows=event['rows'],seconds=event['seconds'],actions_per_second=event['rows']/event['seconds']))
if current:
    before=target/'records'/(current['name']+'.gpu.before.json')
    if before.is_file():
        phase_start=datetime.fromisoformat(json.loads(before.read_bytes())['time'])
        phase_seconds=(now-phase_start).total_seconds()
    else:
        phase_start=datetime.fromtimestamp((data/current['name']/'HEADER.json').stat().st_mtime).astimezone()
        phase_seconds=(now-phase_start).total_seconds()
    current.update(phase_started_at=phase_start.isoformat(timespec='milliseconds'),elapsed_seconds=phase_seconds,
        effective_actions_per_second=current['committed_actions']/phase_seconds if phase_seconds>0 else None)
    if phase_seconds>0 and current['committed_actions']:
        q=rates.setdefault((current['method'],current['version']),[0,0.]);q[0]+=current['committed_actions'];q[1]+=phase_seconds
total_actions=sum(sum(value[m] for value in weights.values()) for m,a,v in doc['shares'])
done_actions=sum(r['committed_actions'] for r in shares)
globalrate=done_actions/(now-start).total_seconds()
remaining=[]
for method,a,version in doc['shares']:
    name=method+'_a'+str(a)+'_'+version
    if name in finished:continue
    required=sum(v[method] for v in weights.values())
    already=current['committed_actions'] if current and current['name']==name else 0
    if (method,version) in rates:
        count,secs=rates[(method,version)];basis='same_method_version'
    else:
        group=[q for (m,v),q in rates.items() if m==method]
        count,secs=(sum(q[0] for q in group),sum(q[1] for q in group)) if group else (done_actions,(now-start).total_seconds())
        basis='same_method_other_version' if group else 'overall_observed_action_rate_unmeasured_method'
    rate=count/secs if count and secs else None
    remaining.append(dict(share=name,remaining_actions=required-already,rate=rate,basis=basis,seconds=(required-already)/rate if rate else None))
eta=None
if alive and exitcode is None and remaining and all(r['seconds'] is not None for r in remaining):
    eta=(now+timedelta(seconds=sum(r['seconds'] for r in remaining))).isoformat(timespec='seconds')
stderr=(trace/'stderr.txt').read_text(errors='replace')
if stderr:print('CL807_S06_STDERR_RAW',stderr[-100000:],flush=True)
result=dict(observed_at=now.isoformat(timespec='milliseconds'),run_started_at=launch['at'],release_sha256=want,
    launcher_pid=launch['pid'],launcher_alive=alive,exit_record=str(exitpath),exit_record_exists=exitpath.is_file(),exit_code=exitcode,
    finished_shares=len(finished),total_shares=20,finished_share_names=[n for n in names if n in finished],current_share=current,
    shares=shares,completed_share_timings=timings,total_actions=total_actions,committed_actions=done_actions,
    overall_action_fraction=done_actions/total_actions,overall_effective_actions_per_second=globalrate,
    projected_remaining_hours=sum(r['seconds'] for r in remaining)/3600 if eta else None,projected_share_completion_at=eta,
    projection_detail=remaining,unmeasured_future_methods=sorted({r['share'].split('_a')[0] for r in remaining if r['basis']=='overall_observed_action_rate_unmeasured_method'}),
    forecast_limit='Share-wall throughput includes loading, NAS supply, model work and per-window writes. Future unseen method speeds use the observed overall rate; final full-manifest generation/verification overhead is unmeasured and is not added. This is a projection, not a guarantee.',
    manifest_exists=(target/'records/PRODUCTION_PREDICTION_MANIFEST.json').is_file(),manifest_events=manifest_events,
    latest_loaded_entry=entry_events[-1] if entry_events else None,stderr_bytes=(trace/'stderr.txt').stat().st_size)
print('CL807_S06_UPDATED_STATUS_ETA',json.dumps(result,sort_keys=True),flush=True)
PY
