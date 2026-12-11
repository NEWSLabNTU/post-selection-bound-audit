#!/usr/bin/env bash
set -eu
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
exec /usr/bin/python3 -I -S -B - <<'PY'
from datetime import datetime
from hashlib import sha256
import json,os
from pathlib import Path

root=Path('/tmp3/thsxw_wf/cl807/s08_production_prep_r1')
trace=root/'production_exec_01';target=root.parent/'production_s20261008_r1'
release=root/'PRODUCTION_RELEASE_APPROVED_CL807_S08_r1.json'
expected='adcfc9940f15f18a561f1e531750459dd0abc7fd1f797fcbd3ee3a1c835ffbc2'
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
shares=[]
data=target/'data_production'
if data.is_dir():
    for directory in sorted(data.iterdir()):
        if not directory.is_dir():raise ValueError('unexpected production member')
        header=json.loads((directory/'HEADER.json').read_bytes())
        if (header['production_release_sha256'],header['production_entry_sha256'],header['protected_training_binding_sha256'],header['history_cache_path'])!=(
            expected,'5bfba2c2e961f794bff8d90d86496081f15468511c5feefac5d325a8012244ab',
            '9f2892e59f8a17b930d5cb3c9459fa0b604ad6f2e97581657da33e2eb5510788',
            '/home/thsxw/labdrive_home/wayformer_cl807/history_7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d'):
            raise ValueError('actual production share identity differs')
        indices=sorted(p for p in directory.glob('*.json') if p.name not in ('HEADER.json','INDEX.json'))
        shares.append(dict(name=directory.name,committed_windows=len(indices),share_finished=(directory/'INDEX.json').is_file()))
entries=[]
stdout=trace/'stdout.txt'
if stdout.is_file():
    with stdout.open('rb') as f:
        f.seek(max(0,stdout.stat().st_size-30000));text=f.read().decode('utf-8','replace')
    print('CL807_S08_STDOUT_TAIL',text)
    entries=[json.loads(s.split(' ',1)[1]) for s in text.splitlines() if s.startswith('CL807_PRODUCTION_ENTRY ')]
stderr=trace/'stderr.txt'
if stderr.is_file() and stderr.stat().st_size:
    with stderr.open('rb') as f:f.seek(max(0,stderr.stat().st_size-6000));print('CL807_S08_STDERR_TAIL',f.read().decode('utf-8','replace'))
admissions=[]
records=target/'records'
if records.is_dir():
    for p in sorted(list(records.glob('*.mtr_admission.json'))+list(records.glob('*.mtr_end.json'))):admissions.append(dict(path=str(p),data=json.loads(p.read_bytes())))
baseline=records/'MTR_BASELINE.json'
result=dict(at=datetime.now().astimezone().isoformat(timespec='milliseconds'),launcher_pid=launch['pid'],launcher_alive=alive,
    exit_code=int((trace/'exit.txt').read_text()) if (trace/'exit.txt').is_file() else None,
    shares=shares,finished_shares=sum(s['share_finished'] for s in shares),total_shares=20,
    actual_entry_records=entries,MTR_admissions=admissions,production_manifest_exists=(records/'PRODUCTION_PREDICTION_MANIFEST.json').is_file())
if baseline.is_file():result['fixed_MTR_baseline']=json.loads(baseline.read_bytes())
print('CL807_S08_ACTUAL_PRODUCTION_PROGRESS',json.dumps(result,sort_keys=True),flush=True)
PY
