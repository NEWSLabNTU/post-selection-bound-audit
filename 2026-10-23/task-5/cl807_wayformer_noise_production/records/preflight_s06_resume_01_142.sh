#!/usr/bin/env bash
set -eu
nvidia-smi -L
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
exec /usr/bin/python3 -I -S -B - <<'PY'
from datetime import datetime
from hashlib import sha256
import json,os,shutil,subprocess,sys
from pathlib import Path

stage=Path('/tmp3/thsxw_wf/cl807/s06_production_r4')
target=stage.parent/'production_s20261006_r1'
release=stage/'PRODUCTION_RELEASE_APPROVED_CL807_S06_NAS_r4.json'
want='cb90f81867dcd0ed25e097a869b3cbc3d556e99702d1e512aad3893ce4227f23'
errors=[];facts={}
raw=release.read_bytes()
if sha256(raw).hexdigest()!=want or (target/'PRODUCTION_RELEASE.json').read_bytes()!=raw:raise ValueError('same formal release differs')
doc=json.loads(raw)
for name,key in (('run_cl807_production_nas_r4.py',doc['entry_sha256']),('cl807_mtr_record_r4.py',doc['training_control']['module_sha256']),('cl807_nas_input_r1.py',doc['nas_input']['module_sha256'])):
    if sha256((stage/name).read_bytes()).hexdigest()!=key:raise ValueError('bound version differs: '+name)
sys.path.insert(0,str(stage));import cl807_mtr_record_r4 as control
protected=control.load_control(doc['training_control'])
baseline=target/'records/MTR_BASELINE.json';base=json.loads(baseline.read_bytes())
if base!=json.loads((target/'records/N1_a0_R.gpu.mtr_admission.json').read_bytes())['baseline']:
    raise ValueError('fixed baseline differs from original first-share evidence')
facts.update(release_sha256=want,fixed_baseline_sha256=sha256(baseline.read_bytes()).hexdigest(),fixed_baseline=base)
try:
    control.identity(protected)
    interval,ratio,exceeded=control.validate_sample(protected,base)
    facts['MTR_timing']=dict(fresh=True,interval=interval,ratio=ratio,guard_exceeded=exceeded,excess_action='record_only')
except Exception as exc:
    facts['MTR_timing']=dict(fresh=False,error=type(exc).__name__+': '+str(exc))
    errors.append('bound MTR identity or timing is not ready: '+str(exc))
try:
    k=control.kernels()
    apps=k['gpu0_admission'](subprocess.check_output(['nvidia-smi','-L'],text=True),
        subprocess.check_output(['nvidia-smi','--query-compute-apps=gpu_uuid,pid','--format=csv,noheader'],text=True),k['MIG_UUID'])
    facts['GPU0']=dict(admissible=True,apps=apps)
except Exception as exc:
    facts['GPU0']=dict(admissible=False,error=type(exc).__name__+': '+str(exc));errors.append('original GPU0 resource not admissible: '+str(exc))
active=[]
for p in Path('/proc').iterdir():
    if not p.name.isdigit():continue
    try:
        if p.stat().st_uid!=os.getuid():continue
        command=[s.decode() for s in (p/'cmdline').read_bytes().split(b'\0') if s]
        if str(stage/'run_cl807_production_nas_r4.py') in command:active.append(dict(pid=int(p.name),command=command))
    except (FileNotFoundError,PermissionError,ProcessLookupError):continue
facts['original_entry_processes']=active
if active:errors.append('same production entry is already active')
facts['original_exit']=(stage/'production_exec_01/exit.txt').read_text().strip()
import cl807_nas_input_r1 as nas
try:
    bound,receipt=nas.load_binding(doc['nas_input']);facts['NAS_cache']=str(nas.available(bound))
except Exception as exc:errors.append('bound NAS input not ready: '+str(exc))
data=target/'data_production';finished=[]
for m,a,v in doc['shares']:
    name=m+'_a'+str(a)+'_'+v;p=data/name/'INDEX.json'
    if p.is_file():finished.append(name)
facts['finished_shares']=finished
part=data/'N1b_a0_S'
js={p.stem for p in part.glob('*.json') if p.name not in ('HEADER.json','INDEX.json')}
npz={p.stem for p in part.glob('*.npz')}
facts.update(partial_committed_pairs=len(js&npz),unpaired_NPZ=sorted(npz-js),unpaired_JSON=sorted(js-npz))
if npz!=js:errors.append('original Share cannot resume an incomplete NPZ/JSON pair')
resume='N1b_a0_S_resume'
collisions=[str(p) for p in (target/'records'/(resume+'_admission.json'),target/'records'/(resume+'.gpu.before.json'),
    target/'records'/(resume+'.gpu.mtr_admission.json'),target/'records'/(resume+'.gpu.json')) if p.exists()]
facts['resume_receipt_collisions']=collisions
if collisions:errors.append('existing exclusive resume receipt paths are occupied')
certificates=[]
for seed in (20261006,20261007,20261008):
    p=Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6')/('seed_'+str(seed))
    for launch in (p/'certificate_r7_a01/launch.json',p/'serial.launch.json'):
        if not launch.is_file():continue
        r=json.loads(launch.read_bytes())
        try:actual=(Path('/proc')/str(r['pid'])/'cmdline').read_bytes().split(b'\0')
        except FileNotFoundError:continue
        if actual[:len(r['command'])]==[s.encode() for s in r['command']]:certificates.append(str(launch))
facts['active_certificates']=certificates
if certificates:errors.append('original certificate exclusion is active')
facts['local_free_bytes']=shutil.disk_usage(target).free
if facts['local_free_bytes']<10**12:errors.append('original disk floor is not satisfied')
facts.update(observed_at=datetime.now().astimezone().isoformat(timespec='milliseconds'),eligible=not errors,blockers=errors,
    action='read_only_preflight; no processes started or changed')
print('CL807_S06_RESUME_PREFLIGHT_01',json.dumps(facts,sort_keys=True),flush=True)
PY
