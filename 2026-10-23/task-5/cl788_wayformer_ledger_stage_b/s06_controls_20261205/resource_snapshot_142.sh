#!/usr/bin/env bash
set -eu
nvidia-smi -L
/usr/bin/python3 -I -S -B - <<'PY'
from pathlib import Path
from hashlib import sha256
from datetime import datetime
import json,re,ctypes
root=Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6');index=root.parent/'full01_20261130_s05/full/receive/INDEX.json'
raw=index.read_bytes()
if sha256(raw).hexdigest()!='7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d':raise ValueError('cache differs')
weights={r['window_id']:1+(sum(s is not None for s in r['slot_ids'])-1)*(1+len(r['candidate_ids'])) for r in json.loads(raw)['windows']}
def progress(d):
    files=[p for p in d.glob('*.json') if re.fullmatch('[a-f0-9]{64}\.json',p.name) and p.with_suffix('.npz').is_file()]
    return dict(windows=len(files),actions=sum(weights[p.stem] for p in files),complete=json.loads((d/'COMPLETE.json').read_bytes()) if (d/'COMPLETE.json').is_file() else None,
        latest_commit=datetime.fromtimestamp(max(p.stat().st_mtime for p in files)).astimezone().isoformat() if files else None)
lib=ctypes.CDLL('libnvidia-ml.so.1')
def call(n,a,t):
    f=getattr(lib,n);f.argtypes=t;f.restype=ctypes.c_int;rc=f(*a)
    if rc:raise RuntimeError((n,rc))
call('nvmlInit_v2',[],[])
try:
    h=ctypes.c_void_p();call('nvmlDeviceGetHandleByUUID',[b'MIG-1f985427-c4d5-5325-8248-9d6294931ce8',ctypes.byref(h)],[ctypes.c_char_p,ctypes.POINTER(ctypes.c_void_p)])
    class M(ctypes.Structure):_fields_=[('total',ctypes.c_ulonglong),('free',ctypes.c_ulonglong),('used',ctypes.c_ulonglong)]
    m=M();call('nvmlDeviceGetMemoryInfo',[h,ctypes.byref(m)],[ctypes.c_void_p,ctypes.POINTER(M)]);memory=dict(free=m.free,used=m.used,total=m.total)
finally:call('nvmlShutdown',[],[])
print('S06_RESOURCE_SNAPSHOT',json.dumps(dict(at=datetime.now().astimezone().isoformat(),memory=memory,seed08_formal=progress(root/'seed_20261008/formal'),
    seed07_certificate=progress(root/'seed_20261007/certificate_r7_a01/ledger')),sort_keys=True))
PY
