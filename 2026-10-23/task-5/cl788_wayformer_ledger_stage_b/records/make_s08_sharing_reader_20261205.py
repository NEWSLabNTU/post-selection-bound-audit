"""Add read-only MIG capacity and seed08 inventory to the existing status snapshot."""
from pathlib import Path
from hashlib import sha256
here=Path(__file__).resolve().parent;source=here/'read_s07_status_eta_20261205_01_142.sh';raw=source.read_bytes()
if sha256(raw).hexdigest()!='2e14a7b20fa6a7d25d4a8efb256e51cb2d0e9c762b41a2ecbba822dba6274a32':raise ValueError('status reader differs')
extra=r'''
import ctypes,shutil,subprocess
MIG='MIG-1f985427-c4d5-5325-8248-9d6294931ce8';PARENT='GPU-d675772b-2b14-5155-8855-14786b425f58'
def mig_memory():
    lib=ctypes.CDLL('libnvidia-ml.so.1')
    def call(name,args,types):
        fn=getattr(lib,name);fn.argtypes=types;fn.restype=ctypes.c_int;rc=fn(*args)
        if rc:raise RuntimeError('NVML '+name+' rc='+str(rc))
    call('nvmlInit_v2',[],[])
    try:
        h=ctypes.c_void_p();parent=ctypes.c_void_p();ismig=ctypes.c_uint()
        call('nvmlDeviceGetHandleByUUID',[MIG.encode(),ctypes.byref(h)],[ctypes.c_char_p,ctypes.POINTER(ctypes.c_void_p)])
        call('nvmlDeviceIsMigDeviceHandle',[h,ctypes.byref(ismig)],[ctypes.c_void_p,ctypes.POINTER(ctypes.c_uint)])
        assert ismig.value==1,'not MIG memory'
        call('nvmlDeviceGetDeviceHandleFromMigDeviceHandle',[h,ctypes.byref(parent)],[ctypes.c_void_p,ctypes.POINTER(ctypes.c_void_p)])
        name=ctypes.create_string_buffer(96)
        call('nvmlDeviceGetUUID',[parent,name,96],[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_uint]);assert name.value.decode()==PARENT,'MIG parent differs'
        class Memory(ctypes.Structure):_fields_=[('total',ctypes.c_ulonglong),('free',ctypes.c_ulonglong),('used',ctypes.c_ulonglong)]
        m=Memory();call('nvmlDeviceGetMemoryInfo',[h,ctypes.byref(m)],[ctypes.c_void_p,ctypes.POINTER(Memory)])
        return dict(MIG_UUID=MIG,parent_uuid=PARENT,total_bytes=m.total,free_bytes=m.free,used_bytes=m.used)
    finally:call('nvmlShutdown',[],[])
memory=mig_memory()
gpu=read(work/'formal.gpu.json');batch=gpu['forward_batches']
peak=dict(max_allocated_bytes=max(r['peak_allocated_bytes'] for r in batch),max_reserved_bytes=max(r['peak_reserved_bytes'] for r in batch),
    source=str(work/'formal.gpu.json'),source_sha256=sha(work/'formal.gpu.json'),full_actions=gpu['actions'],wall_seconds=gpu['wall_seconds'],device=gpu['cuda_visible'],status=gpu['status'],
    caveat='PyTorch reserved/allocated peaks, not a measurement of all CUDA-context or driver memory.')
util=subprocess.run(['nvidia-smi','--query-gpu=uuid,utilization.gpu,utilization.memory,memory.total,memory.used,memory.free','--format=csv,noheader,nounits'],capture_output=True,text=True)
eight=root/'seed_20261008';inventory=[]
if eight.is_dir():
    for d in [eight,*sorted(p for p in eight.iterdir() if p.is_dir())]:
        for name in ('launch.json','terminal.json','initial.launch.json','initial.terminal.json','formal.step.json','HEADER.json','COMPLETE.json','INDEX.json','DELIVERY.json','S07_SCOPE.terminal.json'):
            p=d/name
            if p.is_file():
                item=dict(path=str(p),bytes=p.stat().st_size,sha256=sha(p))
                if p.stat().st_size<20000:item['record']=read(p)
                inventory.append(item)
end=Path('/tmp3/thsxw_wf/train/formal-s20261008-v1/runs/38af0583069d4375a18e7f356c61f25f/run_end_record.json')
training=read(end)
print('CL788_S08_SHARING_FACTS',json.dumps(dict(at=datetime.now().astimezone().isoformat(timespec='milliseconds'),memory=memory,
    prior_complete_formal_peak=peak,free_minus_observed_formal_reserved_bytes=memory['free_bytes']-peak['max_reserved_bytes'],
    gpu_util_query=dict(rc=util.returncode,stdout=util.stdout.strip(),stderr=util.stderr.strip()),
    seed08_directory_exists=eight.is_dir(),seed08_metadata=inventory,
    seed08_terminal=dict(path=str(end),sha256=sha(end),state=training['terminal_state'],completed_epochs=training['completed_epochs'],checkpoint=training['last_complete_checkpoint']),
    tmp3_free_bytes=shutil.disk_usage('/tmp3').free,
    scope='Read-only capacity/metadata assessment; no seed08 launch or resource-policy change.'),sort_keys=True),flush=True)
'''
if not raw.endswith(b'PY\n'):raise ValueError('unexpected heredoc')
out=here/'read_s08_sharing_facts_20261205_01_142.sh'
with out.open('xb') as f:f.write(raw[:-3]+extra.encode()+b'\nPY\n')
print(str(out));print(sha256(out.read_bytes()).hexdigest())
