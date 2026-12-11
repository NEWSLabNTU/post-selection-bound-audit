#!/usr/bin/env bash
set -eu
nvidia-smi -L
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
exec /usr/bin/python3 -I -S -B - <<'PY'
"""Seed-06 continuation: retain device identity admission, admit by MIG free memory."""
import ast
import ctypes
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path

GUARD_SHA='dcb15f83fa1cf35bbef9a5e664104765625b990e588fde975dbfe38d62b42f9a'
MIG='MIG-1f985427-c4d5-5325-8248-9d6294931ce8'
PARENT='GPU-d675772b-2b14-5155-8855-14786b425f58'

def memory_info():
    lib=ctypes.CDLL('libnvidia-ml.so.1')
    def call(name,args,types):
        fn=getattr(lib,name);fn.argtypes=types;fn.restype=ctypes.c_int
        rc=fn(*args)
        if rc:raise RuntimeError('NVML '+name+' returned '+str(rc))
    call('nvmlInit_v2',[],[])
    try:
        handle=ctypes.c_void_p();parent=ctypes.c_void_p();is_mig=ctypes.c_uint()
        call('nvmlDeviceGetHandleByUUID',[MIG.encode(),ctypes.byref(handle)],[ctypes.c_char_p,ctypes.POINTER(ctypes.c_void_p)])
        call('nvmlDeviceIsMigDeviceHandle',[handle,ctypes.byref(is_mig)],[ctypes.c_void_p,ctypes.POINTER(ctypes.c_uint)])
        if is_mig.value!=1:raise ValueError('memory handle is not the registered MIG')
        call('nvmlDeviceGetDeviceHandleFromMigDeviceHandle',[handle,ctypes.byref(parent)],[ctypes.c_void_p,ctypes.POINTER(ctypes.c_void_p)])
        uuid=ctypes.create_string_buffer(96)
        call('nvmlDeviceGetUUID',[parent,uuid,96],[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_uint])
        if uuid.value.decode()!=PARENT:raise ValueError('MIG parent identity differs')
        class Memory(ctypes.Structure):
            _fields_=[('total',ctypes.c_ulonglong),('free',ctypes.c_ulonglong),('used',ctypes.c_ulonglong)]
        value=Memory()
        call('nvmlDeviceGetMemoryInfo',[handle,ctypes.byref(value)],[ctypes.c_void_p,ctypes.POINTER(Memory)])
        return dict(at=datetime.now().astimezone().isoformat(timespec='milliseconds'),MIG_UUID=MIG,parent_uuid=PARENT,
            total_bytes=value.total,free_bytes=value.free,used_bytes=value.used)
    finally:call('nvmlShutdown',[],[])

def identity_admission(raw,environment):
    if sha256(raw).hexdigest()!=GUARD_SHA:raise ValueError('registered admission source differs')
    fn=next(n for n in ast.parse(raw).body if isinstance(n,ast.FunctionDef) and n.name=='gpu0_admission')
    occupancy=ast.parse("if any(row['uuid'] in (MIG_PARENT, MIG_UUID) for row in apps):\n    raise ValueError('GPU 0 MIG is occupied')").body[0]
    if ast.dump(fn.body[-2])!=ast.dump(occupancy):raise ValueError('expected occupancy branch differs')
    del fn.body[-2] # owner replaces this branch; keep identity and actual process parsing
    namespace=dict(environment)
    exec(compile(ast.Module(body=[fn],type_ignores=[]),'cl807_mig_identity_v5','exec'),namespace)
    return namespace['gpu0_admission']

def install(gpu_module,minimum_free_bytes,receipt_path,continuation_sha):
    original=identity_admission(Path(gpu_module.__file__).read_bytes(),gpu_module.__dict__)
    def admitted(listing,compute_rows,visible):
        apps=original(listing,compute_rows,visible)
        memory=memory_info()
        if memory['free_bytes']<minimum_free_bytes:
            raise ValueError('MIG free memory below measured 06 budget: '+json.dumps(memory,sort_keys=True))
        record=dict(policy='MIG_free_memory_v5',minimum_free_bytes=minimum_free_bytes,memory=memory,
                    observed_apps=apps,continuation_sha256=continuation_sha)
        with Path(receipt_path).open('xb') as f:f.write((json.dumps(record,sort_keys=True,indent=2)+'\n').encode())
        return apps
    gpu_module.gpu0_admission=admitted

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
budget=27098*1024**2
peaks=[]
for directory in (target/'records',stage.parent/'r4_scopefix_a03/records'):
    for p in directory.glob('*.gpu.json'):
        record=json.loads(p.read_bytes())
        peak=max((r.get('peak_reserved_bytes',0) for r in record.get('forward_batches',[])),default=0)
        if peak:peaks.append(dict(path=str(p),peak_reserved_bytes=peak));budget=max(budget,peak)
facts['measured_memory_budget']=dict(minimum_free_bytes=budget,reference_process_MiB=27098,existing_receipt_peaks=peaks)
try:
    k=control.kernels()
    apps=identity_admission(control.GUARD.read_bytes(),k)(subprocess.check_output(['nvidia-smi','-L'],text=True),
        subprocess.check_output(['nvidia-smi','--query-compute-apps=gpu_uuid,pid','--format=csv,noheader'],text=True),k['MIG_UUID'])
    memory=memory_info()
    admitted=memory['free_bytes']>=budget
    facts['GPU0']=dict(admissible=admitted,apps=apps,memory=memory,policy='available_MIG_memory_v5')
    if not admitted:errors.append('registered MIG free memory below existing measured 06 budget')
except Exception as exc:
    facts['GPU0']=dict(admissible=False,error=type(exc).__name__+': '+str(exc));errors.append('MIG memory admission unavailable: '+str(exc))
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
print('CL807_S06_RESUME_MEMORY_PREFLIGHT_01',json.dumps(facts,sort_keys=True),flush=True)
PY
