#!/usr/bin/env bash
set -eu
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
/usr/bin/python3 -I -S -B - <<'PY'
from pathlib import Path
from hashlib import sha256
from datetime import datetime
import json,re
R=Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6');C=R/'continuation_20261206_01'
def read(p):return json.loads(p.read_bytes())
def maybe(p):return read(p) if p.is_file() else None
def digest(p):
    h=sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(2**20),b''):h.update(b)
    return h.hexdigest()
def ref(p):return dict(path=str(p),sha256=digest(p))
def active(rec):
    if rec is None:return None
    d=Path('/proc')/str(rec['pid'])
    try:
        cmd=[v.decode() for v in (d/'cmdline').read_bytes().split(b'\0') if v]
        ticks=(d/'stat').read_text().split(') ',1)[1].split()[19]
        return cmd==rec['command'] and ('pid_start_ticks' not in rec or str(rec['pid_start_ticks'])==ticks)
    except FileNotFoundError:return False
cfg=read(C/'continuation.json')
for row in cfg['preserved_stops'].values():
    if digest(Path(row['path']))!=row['sha256']:raise ValueError('original stop changed')
eight=R/'seed_20261008';a=eight/'certificate_r7_a01';ledger=a/'ledger'
scope=maybe(C/'S08_CERTIFICATE_CONTINUATION.launch.json');job=maybe(a/'launch.json')
files=[p for p in ledger.glob('*.json') if re.fullmatch('[0-9a-f]{64}\.json',p.name) and p.with_suffix('.npz').is_file()]
commits=[read(p) for p in files]
count=sum(len(p['actions']) for p in commits)
workers=[]
if job:
    for d in Path('/proc').glob('[0-9]*'):
        try:
            args=[v.decode() for v in (d/'cmdline').read_bytes().split(b'\0') if v]
            if ('20261008' in args and 'worker' in args and str(R/'bundle_r7/run_full_ledger02_r7.py') in args):
                workers.append(dict(pid=int(d.name),command=args))
        except (FileNotFoundError,ProcessLookupError,PermissionError):pass
tails={}
for p in (C/'S08_CERTIFICATE_CONTINUATION.stderr.txt',a/'runner.stderr.txt',a/'runner.stdout.txt'):
    if p.is_file():
        with p.open('rb') as f:
            f.seek(max(0,p.stat().st_size-5000));tails[str(p)]=f.read().decode(errors='replace')
result=dict(at=datetime.now().astimezone().isoformat(timespec='milliseconds'),
    configuration=ref(C/'continuation.json'),
    s07_access_check=maybe(R/'seed_20261007/certificate_r7_a01/access_check.json'),
    s07_access_ref=ref(R/'seed_20261007/certificate_r7_a01/access_check.json'),
    s07_adjudication=maybe(C/'S07_ADJUDICATION.json'),s07_delivery=maybe(R/'seed_20261007/DELIVERY.json'),
    preserved_stop_hashes_verified=True,s08_scope_launch=scope,s08_scope_alive=active(scope),
    s08_scope_terminal=maybe(C/'S08_CERTIFICATE_CONTINUATION.terminal.json'),
    s08_certificate_launch=job,s08_certificate_alive=active(job),s08_certificate_terminal=maybe(a/'terminal.json'),
    s08_formal=ref(eight/'formal/INDEX.json'),s08_plan=maybe(a/'PLAN.json'),
    certificate_progress=dict(windows=len(files),actions=count,expected_windows=2915,expected_actions=2563170,
        latest_commit=datetime.fromtimestamp(max(p.stat().st_mtime for p in files)).astimezone().isoformat(timespec='milliseconds') if files else None),
    worker_processes=workers,tails=tails)
print('CL788_DISPOSITION_AND_FIRST_PROGRESS',json.dumps(result,sort_keys=True),flush=True)
PY
