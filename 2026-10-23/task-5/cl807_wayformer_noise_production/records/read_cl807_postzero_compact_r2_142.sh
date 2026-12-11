#!/usr/bin/env bash
set -eu
exec /usr/bin/python3 -I -S -B - <<'CL807_PY'
from datetime import datetime
from hashlib import sha256
import json
import csv
from pathlib import Path
import subprocess

root=Path('/tmp3/thsxw_wf/cl807/r4_scopefix_a03')
trace=root/'records/gpu_chain_01'
show=lambda name,data:print(name,json.dumps(data,sort_keys=True),flush=True)
read=lambda path:json.loads(path.read_bytes())
out=(trace/'stdout.txt').read_bytes()
events=[]
for line in out.splitlines():
    tag,sep,raw=line.partition(b' ')
    if tag in (b'CL807_SHARE',b'CL807_MANIFEST',b'CL807_EXPECTED_REFUSAL'):
        events.append(dict(event=tag.decode(),data=json.loads(raw)))
    elif tag in (b'CL807_CHAIN_PHASE_START',b'CL807_CHAIN_PHASE_DONE'):
        events.append(dict(event=tag.decode(),data=raw.decode()))
status=dict(at=datetime.now().astimezone().isoformat(timespec='seconds'),events=events,
    phase_exits={phase:int((trace/(phase+'_exit.txt')).read_text()) if (trace/(phase+'_exit.txt')).is_file() else None for phase in ('zero','rehearsal','access')},
    exit=int((trace/'exit.txt').read_text()) if (trace/'exit.txt').is_file() else None,
    stderr=(trace/'stderr.txt').read_text(),stdout_tail=out.decode().splitlines()[-4:])
show('CL807_POSTZERO_STATUS',status)
for scope in ('rehearsal','production'):
    for gate in ('R','V','B10','RANK'):
        path=root/f'records/{scope}_{gate}.json'
        if path.is_file():show('CL807_POSTZERO_GATE',dict(path=str(path),sha256=sha256(path.read_bytes()).hexdigest(),data=read(path)))
for gate in ('R','V'):
    path=root/f'records/production_{gate}_windows.jsonl'
    receipt=root/f'records/production_{gate}.json'
    if not receipt.is_file():continue
    raw=path.read_bytes()
    doc=read(receipt)
    if sha256(raw).hexdigest()!=doc['evidence']['raw_sha256']:raise ValueError('raw evidence digest differs')
    rows=[json.loads(line) for line in raw.splitlines()]
    with (root/'bundle/cl788_wayformer_ledger_stage_b/records/s06_rank_rates_01/RANK_RATES_BY_WINDOW.csv').open() as f:
        expected={r['window_id'] for r in csv.DictReader(f) if r['experiment']==('N1' if gate=='R' else 'N2') and int(r['amplitude_index'])==0 and int(r['inputs'])>0}
    if len(rows)!=len(expected) or {r['window_id'] for r in rows}!=expected:raise ValueError('raw coverage differs from registered nonempty rows')
    if gate=='R':
        investigations=[r for r in rows if r['max_abs_xy_m']>1e-4]
        if any(not r['investigation']['found_reproducible_batch_effect'] for r in investigations):raise ValueError('R investigation unresolved')
        show('CL807_R_RAW_VERIFIED',dict(windows=len(rows),investigations=investigations))
    else:
        if not all(r['identical'] and r['same_version_inputs_by_batch'] for r in rows):raise ValueError('V raw identity failed')
        show('CL807_V_RAW_VERIFIED',dict(windows=len(rows),actions=sum(r['actions'] for r in rows),all_identical=True))
path=root/'records/REHEARSAL_PREDICTION_MANIFEST.json'
if path.is_file():show('CL807_POSTZERO_MANIFEST',dict(sha256=sha256(path.read_bytes()).hexdigest(),files=len(read(path))))
print(subprocess.check_output(['nvidia-smi','--query-compute-apps=gpu_uuid,pid,used_memory','--format=csv,noheader,nounits'],text=True),flush=True)
CL807_PY
