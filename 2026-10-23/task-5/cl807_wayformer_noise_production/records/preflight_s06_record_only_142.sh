#!/usr/bin/env bash
set -eu
nvidia-smi -L
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
findmnt -T /home/thsxw/labdrive_home -o TARGET,SOURCE,FSTYPE -n
exec /usr/bin/python3 -I -S -B - <<'PY'
from datetime import datetime
from hashlib import sha256
import json,os,shutil,sys
from pathlib import Path

root=Path('/tmp3/thsxw_wf/cl807')
source=root/'r4_scopefix_a03'
if sha256((source/'WAVE.json').read_bytes()).hexdigest()!='46b3ad57e28ae9006cc328195465a5c5ebeda946e75d6938bf5c65d23afa3f7c':raise ValueError('source WAVE differs')
sys.path.insert(0,str(root/'s06_admission_prep'))
import cl807_mtr_control_r1 as prior
doc=prior.load_control(dict(binding_path=str(root/'s06_admission_prep/MTR_WATCH_BINDING_S06_r2.json'),
    binding_sha256='619ee3b0c2f68121bc756e53e2241444b52cfa55a28a3c69369579e795719614'))
prior.identity(doc)
timing=Path(doc['timing_path']);st=timing.stat()
target=root/'production_s20261006_r1'
receipts=[]
for p in (root/'s06_production_r4/LAUNCH_RECEIPT.json',target/'PRODUCTION_RELEASE.json',target/'records/PRODUCTION_PREDICTION_MANIFEST.json'):
    if p.is_file():receipts.append(dict(path=str(p),sha256=sha256(p.read_bytes()).hexdigest(),data=json.loads(p.read_bytes())))
parents=[]
for proc in Path('/proc').iterdir():
    if not proc.name.isdigit():continue
    try:
        if proc.stat().st_uid!=os.getuid():continue
        raw=(proc/'cmdline').read_bytes()
        if b'/tmp3/thsxw_wf/cl807/' in raw and (b'run_cl807_production' in raw):
            parents.append(dict(pid=int(proc.name),command=[v.decode() for v in raw.split(b'\0') if v]))
    except (FileNotFoundError,PermissionError,ProcessLookupError):continue
daemon=json.loads(Path('/tmp3/thsxw_wf/formal_v3_2/daemon_state.json').read_bytes())
third=daemon['runs']['formal-s20261008-v1']
cert=[]
for seed in (20261006,20261007,20261008):
    base=Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6')/('seed_'+str(seed))
    for p in (base/'certificate_r7_a01/launch.json',base/'serial.launch.json'):
        if not p.is_file():continue
        r=json.loads(p.read_bytes())
        try:actual=(Path('/proc')/str(r['pid'])/'cmdline').read_bytes().split(b'\0')
        except FileNotFoundError:continue
        if actual[:len(r['command'])]==[s.encode() for s in r['command']]:cert.append(str(p))
print('CL807_S06_FINAL_PREFLIGHT',json.dumps(dict(at=datetime.now().astimezone().isoformat(timespec='seconds'),
    target_exists=target.exists(),receipts=receipts,production_processes=parents,tmp3_free_bytes=shutil.disk_usage(root).free,
    third_seed_state=third['state'],third_seed_completed_epochs=(third.get('result') or {}).get('completed_epochs'),
    active_certificates=cert,MTR_pid=doc['pid'],MTR_run_id=doc['run_id'],MTR_timing_identity=[st.st_dev,st.st_ino],
    MTR_timing_age_seconds=__import__('time').time()-st.st_mtime),sort_keys=True))
PY
