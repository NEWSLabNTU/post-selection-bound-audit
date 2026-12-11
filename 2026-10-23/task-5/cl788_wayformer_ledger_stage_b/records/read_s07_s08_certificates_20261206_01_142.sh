#!/usr/bin/env bash
set -eu
nvidia-smi -L
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
/usr/bin/python3 -I -S -B - <<'PY'
from pathlib import Path
from hashlib import sha256
from datetime import datetime
import json,re,time
ROOT=Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6')
def read(p):return json.loads(p.read_bytes())
def digest(p):return sha256(p.read_bytes()).hexdigest()
def maybe(p):return read(p) if p.is_file() else None
def active(record):
    if record is None:return None
    p=Path('/proc')/str(record['pid'])
    try:
        command=[x.decode() for x in (p/'cmdline').read_bytes().split(b'\0') if x]
        return command==record['command'] and ('pid_start_ticks' not in record or str(record['pid_start_ticks'])==(p/'stat').read_text().split(') ',1)[1].split()[19])
    except FileNotFoundError:return False
cache=ROOT.parent/'full01_20261130_s05/full/receive/INDEX.json'
if digest(cache)!='7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d':raise ValueError('frozen cache differs')
weights={r['window_id']:1+(sum(x is not None for x in r['slot_ids'])-1)*(1+len(r['candidate_ids'])) for r in read(cache)['windows']}
clock=time.time()
def ledger(d):
    files=[p for p in d.glob('*.json') if re.fullmatch('[a-f0-9]{64}\.json',p.name) and p.with_suffix('.npz').is_file()]
    rows=[(p.stat().st_mtime,weights[p.stem]) for p in files];rows.sort()
    rates={}
    for seconds in (1800,3600):
        selected=[(t,n) for t,n in rows if t>=clock-seconds]
        rates[str(seconds)]=dict(committed_windows=len(selected),committed_actions=sum(n for _,n in selected),interval_seconds=seconds,
            committed_actions_per_second=sum(n for _,n in selected)/seconds)
    result=dict(directory=str(d),windows=len(files),actions=sum(n for _,n in rows),expected_windows=2915,expected_actions=2563170,
        latest_commit=datetime.fromtimestamp(rows[-1][0]).astimezone().isoformat(timespec='milliseconds') if rows else None,
        complete=maybe(d/'COMPLETE.json'),commit_rates=rates)
    for name in ('HEADER.json','INDEX.json'):
        p=d/name
        if p.is_file():result[name]=dict(path=str(p),bytes=p.stat().st_size,sha256=digest(p))
    return result
results={}
for seed in (20261007,20261008):
    work=ROOT/f'seed_{seed}';scope=maybe(work/('S07_SCOPE.launch.json' if seed==20261007 else 'S08_SCOPE.launch.json'))
    terminal=maybe(work/('S07_SCOPE.terminal.json' if seed==20261007 else 'S08_SCOPE.terminal.json'))
    delivery=maybe(work/'DELIVERY.json');attempts=[]
    for attempt in sorted(work.glob('certificate_r7_a[0-9][0-9]')):
        launch=maybe(attempt/'launch.json');plan=maybe(attempt/'PLAN.json')
        if launch and launch['seed']!=seed:raise ValueError('certificate seed differs')
        if plan and (plan['seed']!=seed or launch is None or plan['parent_pid']!=launch['pid']):raise ValueError('certificate plan/launch differs')
        attempts.append(dict(directory=str(attempt),launch=launch,parent_alive=active(launch),
            plan_sha256=digest(attempt/'PLAN.json') if plan else None,terminal=maybe(attempt/'terminal.json'),ledger=ledger(attempt/'ledger'),
            audit=maybe(attempt/'SERIAL_AUDIT.json'),packing=maybe(attempt/'compare/RECEIPT.json'),access_check=maybe(attempt/'access_check.json'),
            parallel_worker_results=[dict(path=str(p),result=read(p)) for p in sorted(attempt.glob('parallel_[0-9].json'))]))
    result=dict(scope_launch=scope,scope_alive=active(scope),scope_terminal=terminal,delivery=delivery,certificates=attempts)
    if delivery:
        access=delivery['artefacts']['access_check'];p=Path(access['path'])
        if work not in p.parents or digest(p)!=access['sha256']:raise ValueError('delivered access-check identity differs')
        result['delivered_access_check']=read(p)
    if (work/'certificate').is_dir():result['serial_fallback']=ledger(work/'certificate')
    name='S07_SCOPE.stdout.txt' if seed==20261007 else 'S08_SCOPE.stdout.txt';p=work/name
    if p.is_file():result['scope_stdout_tail']=p.read_text(errors='replace')[-7000:]
    if terminal and terminal['status']!='completed':
        p=work/name.replace('stdout','stderr')
        if p.is_file():result['original_stderr_tail']=p.read_text(errors='replace')[-12000:]
    if seed==20261008:
        cfg=read(work/'S08_SEGMENTED_RELEASE.json')
        if digest(work/'S08_SEGMENTED_RELEASE.json')!='88b1d8cd65f3ebd72bd7f92d5aa7182e65ed3e5ba1c0f6352e20362d43a66aa5':raise ValueError('08 release differs')
        for name,h in cfg['files'].items():
            if digest(work/name)!=h:raise ValueError('08 loaded source differs: '+name)
        result['formal_ready']=maybe(work/'S08_FORMAL_READY.json')
    results[str(seed)]=result
print('CL788_CERTIFICATE_STATUS',json.dumps(dict(at=datetime.now().astimezone().isoformat(timespec='milliseconds'),snapshot_epoch=clock,seeds=results),sort_keys=True),flush=True)
PY
