"""Scope-limited seed08 initial admission alongside the pinned seed07 certificate."""
import ast,ctypes,json,os,subprocess
from datetime import datetime
from hashlib import sha256
from pathlib import Path

MIG='MIG-1f985427-c4d5-5325-8248-9d6294931ce8'
PARENT='GPU-d675772b-2b14-5155-8855-14786b425f58'
ROOT=Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6')
WORK=ROOT/'seed_20261008'
GUARD_SHA='dcb15f83fa1cf35bbef9a5e664104765625b990e588fde975dbfe38d62b42f9a'
BASE_SHA='af9c4aa2d19e32ee067dc50833e553f60f18f8bcfed8510a089c15e898da9b6a'

def read(p):return json.loads(Path(p).read_bytes())
def digest(p):return sha256(Path(p).read_bytes()).hexdigest()
def write(p,value):
    with Path(p).open('x',encoding='utf-8') as f:json.dump(value,f,sort_keys=True);f.write('\n');f.flush();os.fsync(f.fileno())
def now():return datetime.now().astimezone().isoformat(timespec='milliseconds')
def process(pid):
    p=Path('/proc')/str(pid)
    try:
        s=(p/'stat').read_text().split(') ',1)[1].split()
        return dict(command=[x.decode() for x in (p/'cmdline').read_bytes().split(b'\0') if x],parent_pid=int(s[1]),start_ticks=s[19])
    except FileNotFoundError:return None
def load(path,want):
    if Path(path)!=WORK/'S08_SEGMENTED_RELEASE.json' or digest(path)!=want:raise ValueError('08 execution release differs')
    cfg=read(path)
    if (cfg['seed'],cfg['status'],cfg['minimum_free_bytes'])!=(20261008,'owner_approved',28*1024**3):raise ValueError('08 release scope/budget differs')
    for name,h in cfg['files'].items():
        if digest(WORK/name)!=h:raise ValueError('08 caller/authority differs: '+name)
    return cfg
def memory_info():
    lib=ctypes.CDLL('libnvidia-ml.so.1')
    def call(name,args,types):
        f=getattr(lib,name);f.argtypes=types;f.restype=ctypes.c_int;rc=f(*args)
        if rc:raise RuntimeError('NVML '+name+' returned '+str(rc))
    call('nvmlInit_v2',[],[])
    try:
        h=ctypes.c_void_p();parent=ctypes.c_void_p();is_mig=ctypes.c_uint()
        call('nvmlDeviceGetHandleByUUID',[MIG.encode(),ctypes.byref(h)],[ctypes.c_char_p,ctypes.POINTER(ctypes.c_void_p)])
        call('nvmlDeviceIsMigDeviceHandle',[h,ctypes.byref(is_mig)],[ctypes.c_void_p,ctypes.POINTER(ctypes.c_uint)])
        if is_mig.value!=1:raise ValueError('not the registered MIG memory handle')
        call('nvmlDeviceGetDeviceHandleFromMigDeviceHandle',[h,ctypes.byref(parent)],[ctypes.c_void_p,ctypes.POINTER(ctypes.c_void_p)])
        name=ctypes.create_string_buffer(96);call('nvmlDeviceGetUUID',[parent,name,96],[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_uint])
        if name.value.decode()!=PARENT:raise ValueError('MIG parent differs')
        class Memory(ctypes.Structure):_fields_=[('total',ctypes.c_ulonglong),('free',ctypes.c_ulonglong),('used',ctypes.c_ulonglong)]
        m=Memory();call('nvmlDeviceGetMemoryInfo',[h,ctypes.byref(m)],[ctypes.c_void_p,ctypes.POINTER(Memory)])
        return dict(at=now(),MIG_UUID=MIG,parent_uuid=PARENT,total_bytes=m.total,free_bytes=m.free,used_bytes=m.used)
    finally:call('nvmlShutdown',[],[])
def handoff_needed(cfg):
    d=ROOT/'seed_20261007/certificate_r7_a01'
    for rank in range(8):
        p=d/f'parallel_{rank}.json'
        if p.is_file():return str(p)
    for p in (d/'parallel.gpu.json',d/'SERIAL_AUDIT.json',d/'terminal.json',ROOT/'seed_20261007/S07_SCOPE.terminal.json'):
        if p.is_file():return str(p)
    return None
def admission(cfg,phase):
    trigger=handoff_needed(cfg)
    if trigger:raise RuntimeError('07 handoff has begun: '+trigger)
    launch_path=ROOT/'seed_20261007/certificate_r7_a01/launch.json';plan_path=launch_path.with_name('PLAN.json')
    if digest(launch_path)!=cfg['predecessor_launch_sha256'] or digest(plan_path)!=cfg['predecessor_plan_sha256']:raise ValueError('07 launch/plan binding differs')
    launch=read(launch_path);plan=read(plan_path);parent=process(launch['pid'])
    if not parent or parent['command']!=launch['command'] or plan['parent_pid']!=launch['pid'] or plan['seed']!=20261007:raise ValueError('07 certificate parent differs')
    p=subprocess.run(['nvidia-smi','--query-compute-apps=gpu_uuid,pid','--format=csv,noheader'],capture_output=True,text=True,check=True)
    observed=[]
    for line in p.stdout.splitlines():
        if not line.strip():continue
        gpu,pid=[x.strip() for x in line.split(',')];pid=int(pid);observed.append(dict(uuid=gpu,pid=pid))
        if gpu not in (MIG,PARENT) or pid==os.getpid():continue
        actual=process(pid)
        choices=[[cfg['python'],'-B',str(ROOT/'bundle_r7/run_full_ledger02_r7.py'),'worker','20261007','a01',cfg['r7_manifest_sha256'],'--plan-sha',cfg['predecessor_plan_sha256'],'--role','parallel','--rank',str(r)] for r in range(8)]
        if not actual or actual['parent_pid']!=launch['pid'] or actual['command'] not in choices:raise ValueError('unregistered GPU0 co-tenant: '+str(pid))
    memory=memory_info()
    if memory['free_bytes']<cfg['minimum_free_bytes']:raise ValueError('08 free memory below registered budget: '+json.dumps(memory,sort_keys=True))
    return dict(at=now(),phase=phase,policy='seed08_initial_shared_v1',minimum_free_bytes=cfg['minimum_free_bytes'],memory=memory,apps=observed,predecessor_parent_pid=launch['pid'])
def install_parent(base,cfg):
    raw=Path(base.__file__).read_bytes()
    if sha256(raw).hexdigest()!=BASE_SHA:raise ValueError('r6 parent source differs')
    fn=next(n for n in ast.parse(raw).body if isinstance(n,ast.FunctionDef) and n.name=='gpu_preflight');changed=0
    expected=ast.dump(ast.parse("card['gpu0_idle']",mode='eval').body)
    for n in ast.walk(fn):
        if isinstance(n,ast.Compare) and isinstance(n.left,ast.Tuple) and len(n.left.elts)==5 and ast.dump(n.left.elts[1])==expected:
            if len(n.comparators)!=1 or not isinstance(n.comparators[0],ast.Tuple) or n.comparators[0].elts[1].value is not True:raise ValueError('idle comparison shape differs')
            del n.left.elts[1];del n.comparators[0].elts[1];changed+=1
    if changed!=1:raise ValueError('r6 idle comparison is not uniquely bound')
    ns=dict(base.__dict__);exec(compile(ast.Module(body=[fn],type_ignores=[]),'s08_parent_capacity_v1','exec'),ns);original=ns['gpu_preflight']
    def capacity(work,op):
        if Path(work)!=WORK or op not in ('model_check','formal'):raise ValueError('sharing outside 08 initial scope')
        record=admission(cfg,op);watch=original(work,op)
        write(WORK/(op+'.SHARED_PREFLIGHT.json'),record)
        return watch
    base.gpu_preflight=capacity
def install_gpu(gpu,cfg,phase):
    raw=Path(gpu.__file__).read_bytes()
    if sha256(raw).hexdigest()!=GUARD_SHA:raise ValueError('original GPU guard differs')
    fn=next(n for n in ast.parse(raw).body if isinstance(n,ast.FunctionDef) and n.name=='gpu0_admission')
    occupancy=ast.parse("if any(row['uuid'] in (MIG_PARENT, MIG_UUID) for row in apps):\n    raise ValueError('GPU 0 MIG is occupied')").body[0]
    if ast.dump(fn.body[-2])!=ast.dump(occupancy):raise ValueError('GPU occupancy branch differs')
    del fn.body[-2];ns=dict(gpu.__dict__);exec(compile(ast.Module(body=[fn],type_ignores=[]),'s08_gpu_capacity_v1','exec'),ns);identity=ns['gpu0_admission']
    def capacity(listing,rows,visible):
        apps=identity(listing,rows,visible);record=admission(cfg,phase)
        write(WORK/(phase+'.SHARED_GPU_ADMISSION.json'),record)
        return apps
    gpu.gpu0_admission=capacity
