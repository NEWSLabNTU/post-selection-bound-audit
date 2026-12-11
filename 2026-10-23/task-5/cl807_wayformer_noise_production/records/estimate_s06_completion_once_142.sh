#!/usr/bin/env bash
set -eu
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
exec /usr/bin/python3 -I -S -B - <<'PY'
from datetime import datetime
from hashlib import sha256
import json,os
from pathlib import Path

root=Path('/tmp3/thsxw_wf/cl807/s06_production_r4')
trace=root/'production_exec_01';target=root.parent/'production_s20261006_r1'
release=root/'PRODUCTION_RELEASE_APPROVED_CL807_S06_NAS_r4.json'
expected='cb90f81867dcd0ed25e097a869b3cbc3d556e99702d1e512aad3893ce4227f23'
if sha256(release.read_bytes()).hexdigest()!=expected:raise ValueError('formal release differs')
launch=json.loads((trace/'launch.json').read_bytes())
if launch['release_sha256']!=expected:raise ValueError('launch receipt differs')
proc=Path('/proc')/str(launch['pid'])
alive=proc.exists()
if alive:
    ticks=(proc/'stat').read_text().split(') ',1)[1].split()[19]
    command=[v.decode() for v in (proc/'cmdline').read_bytes().split(b'\0') if v]
    if ticks!=launch['pid_start_ticks'] or command!=launch['launcher_command']:raise ValueError('launcher identity differs')
if target.exists() and (target/'PRODUCTION_RELEASE.json').read_bytes()!=release.read_bytes():raise ValueError('actual parent release differs')
shares=[];first=None
data=target/'data_production'
if data.is_dir():
    for directory in sorted(data.iterdir()):
        if not directory.is_dir():raise ValueError('unexpected production member')
        header=json.loads((directory/'HEADER.json').read_bytes())
        if (header['production_release_sha256'],header['production_entry_sha256'],header['protected_training_binding_sha256'],header['history_cache_path'])!=(
            expected,'a0df1c7ce9d6ea7b7053e6f79dee9f40e4bb9a28d43d8d9bb3d12385ae91a25c',
            '830217cda859eca08658a62ab200aaa15c2701d384f15600ccb39e86e62b3c78',
            '/home/thsxw/labdrive_home/wayformer_cl807/history_7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d'):
            raise ValueError('actual production share identity differs')
        indices=sorted(p for p in directory.glob('*.json') if p.name not in ('HEADER.json','INDEX.json'))
        shares.append(dict(name=directory.name,committed_windows=len(indices),share_finished=(directory/'INDEX.json').is_file()))
        if first is None and indices:
            p=indices[0];record=json.loads(p.read_bytes());shard=directory/record['file']
            if sha256(shard.read_bytes()).hexdigest()!=record['sha256'] or sha256((directory/'HEADER.json').read_bytes()).hexdigest()!=record['header_sha256']:
                raise ValueError('first actual committed pair differs')
            first=dict(share=directory.name,index_path=str(p),shard_path=str(shard),window_id=record['window_id'],
                rows=len(record['meta']['keys']),bytes=record['bytes'],shard_sha256=record['sha256'],
                committed_at=datetime.fromtimestamp(p.stat().st_mtime).astimezone().isoformat(timespec='milliseconds'),
                production_release_sha256=header['production_release_sha256'],history_cache_path=header['history_cache_path'])
entries=[]
stdout=trace/'stdout.txt'
if stdout.is_file():
    with stdout.open('rb') as f:
        f.seek(max(0,stdout.stat().st_size-30000));text=f.read().decode('utf-8','replace')
    print('CL807_S06_STDOUT_TAIL',text)
    entries=[json.loads(s.split(' ',1)[1]) for s in text.splitlines() if s.startswith('CL807_PRODUCTION_ENTRY ')]
stderr=trace/'stderr.txt'
if stderr.is_file() and stderr.stat().st_size:
    with stderr.open('rb') as f:f.seek(max(0,stderr.stat().st_size-6000));print('CL807_S06_STDERR_TAIL',f.read().decode('utf-8','replace'))
admissions=[]
records=target/'records'
if records.is_dir():
    for p in sorted(records.glob('*.mtr_admission.json')):admissions.append(dict(path=str(p),data=json.loads(p.read_bytes())))
baseline=records/'MTR_BASELINE.json'
result=dict(at=datetime.now().astimezone().isoformat(timespec='milliseconds'),launcher_pid=launch['pid'],launcher_alive=alive,
    exit_code=int((trace/'exit.txt').read_text()) if (trace/'exit.txt').is_file() else None,
    shares=shares,finished_shares=sum(s['share_finished'] for s in shares),total_shares=20,first_committed=first,
    actual_entry_records=entries,MTR_admissions=admissions,production_manifest_exists=(records/'PRODUCTION_PREDICTION_MANIFEST.json').is_file())
if baseline.is_file():result['fixed_MTR_baseline']=json.loads(baseline.read_bytes())
print('CL807_S06_ACTUAL_PRODUCTION_PROGRESS',json.dumps(result,sort_keys=True),flush=True)

# Forecast from already committed production, not a new throughput experiment.
import time
from datetime import timedelta
cache=Path('/home/thsxw/labdrive_home/wayformer_cl807/history_7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d')
raw=(cache/'INDEX.json').read_bytes()
if sha256(raw).hexdigest()!='7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d':raise ValueError('accepted NAS index differs')
index=json.loads(raw);weights={}
for row in index['windows']:
    k=sum(x is not None for x in row['slot_ids'])-1;L=len(row['candidate_ids'])
    weights[row['window_id']]=dict(N1=k*L,N1b=k*L,N2=1+k+k*L)
started=datetime.fromisoformat(launch['at']);now=datetime.now().astimezone()
phase=data/'N1_a0_R';points=[]
if phase.is_dir():
    for p in phase.glob('*.json'):
        if p.name in ('HEADER.json','INDEX.json') or p.stem not in weights:continue
        st=p.stat()
        if st.st_mtime>time.time()-1 or not (phase/(p.stem+'.npz')).is_file():continue
        points.append((st.st_mtime,weights[p.stem]['N1']))
points.sort();rows=sum(n for _,n in points)
total=sum(r['N1'] for r in weights.values());needed=sum(r['N1']>0 for r in weights.values())
rate=rows/(now-started).total_seconds() if rows else None
steady=(rows-points[0][1])/(points[-1][0]-points[0][0]) if len(points)>1 else None
old_hours=46.35350566358582;old_N1_R_rate=233.22703718505767
forecast=dict(observed_at=now.isoformat(timespec='milliseconds'),run_started_at=launch['at'],elapsed_seconds=(now-started).total_seconds(),
    first_share='N1_a0_R',committed_windows=len(points),required_positive_windows=needed,all_history_windows=2915,
    committed_actions=rows,required_share_actions=total,action_fraction=rows/total,
    effective_actions_per_second=rate,post_first_commit_actions_per_second=steady,
    prior_rehearsal_total_hours=old_hours,prior_rehearsal_N1_R_actions_per_second=old_N1_R_rate,
    prior_rehearsal_ETA=(started+timedelta(hours=old_hours)).isoformat(timespec='seconds'),exit_code=result['exit_code'])
if rate and result['exit_code'] is None:
    predicted_hours=old_hours*old_N1_R_rate/rate
    forecast.update(scaled_total_hours=predicted_hours,scaled_remaining_hours=max(0,predicted_hours-(now-started).total_seconds()/3600),
        scaled_ETA=(started+timedelta(hours=predicted_hours)).isoformat(timespec='seconds'),
        assumption='Current first N1 R effective action speed relative to its original rehearsal scales all remaining method/version wall costs alike. Other method/version speeds have not been observed in this formal run; this is an early scheduling projection, not a confidence bound.')
print('CL807_S06_ONCE_COMPLETION_FORECAST',json.dumps(forecast,sort_keys=True),flush=True)

PY
