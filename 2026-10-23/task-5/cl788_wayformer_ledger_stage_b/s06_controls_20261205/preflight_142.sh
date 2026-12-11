#!/usr/bin/env bash
set -eu
nvidia-smi -L
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
df -B1 /tmp3
/usr/bin/python3 -I -S -B - <<'PY'
from pathlib import Path
from hashlib import sha256
from datetime import datetime
import ctypes,json
MIG='MIG-1f985427-c4d5-5325-8248-9d6294931ce8'
lib=ctypes.CDLL('libnvidia-ml.so.1')
def call(name,args,types):
    f=getattr(lib,name);f.argtypes=types;f.restype=ctypes.c_int
    rc=f(*args)
    if rc:raise RuntimeError((name,rc))
call('nvmlInit_v2',[],[])
try:
    h=ctypes.c_void_p()
    call('nvmlDeviceGetHandleByUUID',[MIG.encode(),ctypes.byref(h)],[ctypes.c_char_p,ctypes.POINTER(ctypes.c_void_p)])
    class M(ctypes.Structure):_fields_=[('total',ctypes.c_ulonglong),('free',ctypes.c_ulonglong),('used',ctypes.c_ulonglong)]
    m=M();call('nvmlDeviceGetMemoryInfo',[h,ctypes.byref(m)],[ctypes.c_void_p,ctypes.POINTER(M)])
    memory=dict(uuid=MIG,total=m.total,free=m.free,used=m.used)
finally:call('nvmlShutdown',[],[])
root=Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6')
full=root.parent/'full01_20261130_s05/full'
paths=[full/'receive/INDEX.json',full/'input_check/INPUT_PREFLIGHT.json',full/'input_check/SPEED_WINDOWS.json',root/'bundle/cl788_wayformer_ledger_stage_b/PRODUCTION_BINDINGS_CL788.json']
files=[dict(path=str(p),exists=p.is_file(),sha256=sha256(p.read_bytes()).hexdigest() if p.is_file() else None) for p in paths]
peers={}
for seed,name in [(20261007,'S07_SCOPE.terminal.json'),(20261008,'S08_SEGMENTED.terminal.json')]:
    p=root/f'seed_{seed}'/name
    peers[str(seed)]=dict(path=str(p),terminal=json.loads(p.read_bytes()) if p.is_file() else None)
print('S06_CONTROL_PREFLIGHT',json.dumps(dict(at=datetime.now().astimezone().isoformat(),memory=memory,files=files,work_exists=Path('/tmp3/thsxw_wf/cl788/controls_s06_20261205_01').exists(),peers=peers),sort_keys=True))
PY
