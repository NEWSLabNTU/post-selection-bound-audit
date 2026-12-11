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
