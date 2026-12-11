"""Read-only preflight. A future signed entry calls the same predicates before creating its attempt."""
import argparse
import ctypes
import hashlib
import importlib
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import stat
import sys

ROOT = Path('/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01')
PYTHON = Path('/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python')
COUNTS = dict(F4a=2,F4b=2,F4c=3,F4d=2,F4e=3,F4old=1)

def require(ok, detail):
    if not ok:raise ValueError(detail)

def hash_file(path):
    require(path.resolve(strict=True)==path and stat.S_ISREG(path.lstat().st_mode),'alias or unexpected file '+str(path))
    h=hashlib.sha256()
    with path.open('rb') as f:
        for part in iter(lambda:f.read(1<<20),b''):h.update(part)
    return h.hexdigest()

def check_generation(row, snapshot):
    require(row['exit']=={'pid':False,'group':False,'starter':False},'historical exit incomplete')
    ticks=row['start_ticks']
    if type(ticks) is str:
        require(ticks.isascii() and ticks.isdecimal(),'invalid historical start ticks')
        ticks=int(ticks)
    require(type(ticks) is int and ticks>0 and row['uid']==os.getuid() and type(row['pid']) is int and row['pid']>1 and row['boot_id'],'historical identity incomplete')
    live=snapshot(row['pid'])
    if live is None:return 'named same-user PID absent'
    if live['boot_id']!=row['boot_id'] or live['start_ticks']!=ticks:
        return 'original identity absent; numeric PID reused or host rebooted'
    raise ValueError('original identity still present or ownership uncertain')

def preflight(config,historical,prior_processes):
    result={'passed':False,'status':'UNKNOWN','files':{},'processes':{}}
    try:
        require(sys.platform=='linux' and sys.flags.isolated and sys.dont_write_bytecode,'requires Linux -I -B')
        import linux_lifetime as life
        require(config['target_root']==str(ROOT) and ROOT.resolve(strict=True)==ROOT,'bundle identity')
        require(Path(config['interpreter'])==PYTHON and Path(sys.executable).resolve(strict=True)==PYTHON.resolve(strict=True),'interpreter')
        result['interpreter']={'path':sys.executable,'version':sys.version}
        stage=ROOT/'s13_review_package_01'
        dest=ROOT/'F4main_S13_01'
        require(Path(config['staging_path'])==stage and stage.resolve(strict=True)==stage,'stage identity')
        require(Path(config['attempt_path'])==dest,'attempt path')
        try:dest.lstat()
        except FileNotFoundError:pass
        else:raise ValueError('occupied attempt')
        result['destination_absent']=True
        result['nice']=os.getpriority(os.PRIO_PROCESS,0)
        result['threads']={name:os.environ.get(name) for name in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS')}
        result['bundle_free_bytes']=shutil.disk_usage(ROOT).free
        require(result['nice']==19 and set(result['threads'].values())=={'1'} and result['bundle_free_bytes']>=10**12,'local resource precondition')
        result['dependencies']={}
        for name in ('numpy','h5py'):
            module=importlib.import_module(name)
            result['dependencies'][name]={'version':module.__version__,'file':module.__file__}
        lib=life._libc()
        death=ctypes.c_int()
        prctl=lib.prctl
        prctl.argtypes=(ctypes.c_int,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_ulong)
        prctl.restype=ctypes.c_int
        require(prctl(2,ctypes.addressof(death),0,0,0)==0,'PR_GET_PDEATHSIG unavailable')
        import signal
        require(hasattr(signal,'pidfd_send_signal') or getattr(lib,'pidfd_send_signal',None) is not None,'pidfd signaling API unavailable')
        fd=life.open_pidfd(os.getpid())
        try:require(life.fd_pid(fd)==os.getpid(),'self pidfd identity')
        finally:os.close(fd)
        result['mechanisms']={'self_pidfd_readback':True,'current_pdeathsig':death.value,'pidfd_send_symbol':True}
        old=ROOT/'cases/F4main'
        require(historical['case_root']==str(old),'historical case')
        members=historical['members']
        require('amendment04/cl286_truth.py' in members and 'amendment04/config.json' in members,'incomplete historical members')
        desired={ROOT/'APPROVAL.json':historical['approval_sha256'],old/'fixture_bindings.json':historical['bindings_sha256']}
        for name,sha in members.items():
            rel=PurePosixPath(name)
            require(name==rel.as_posix() and '..' not in rel.parts and not rel.is_absolute() and name!='.','unsafe historical member')
            desired[old/name]=sha
        for path,expected in desired.items():
            got=hash_file(path)
            require(got==expected,'historical member changed '+str(path))
            result['files'][str(path)]=got
        gens=prior_processes['generations']
        require(set(gens)=={f'{c}.g{i}' for c,n in COUNTS.items() for i in range(1,n+1)},'historical generation coverage')
        for name,row in gens.items():result['processes'][name]=check_generation(row,life.snapshot)
        main=prior_processes['F4main']
        require(main['role_child_created'] is False and main['direct_launcher_exit']==1 and main['stage']=='main_identity_before_child_creation','original main disposition')
        result['F4main']='original attended invocation returned 1 before creating role child; no role-child PID existed'
        result['passed']=True
        result['status']='PASS'
    except Exception as exc:
        result['error']=type(exc).__name__+': '+str(exc)
    return result

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--config',type=Path,required=True)
    parser.add_argument('--inputs',type=Path,required=True)
    args=parser.parse_args()
    stage=ROOT/'s13_review_package_01'
    require(Path(__file__).resolve(strict=True)==stage/'target_preflight.py','preflight origin')
    sys.path.insert(0,str(stage))
    for supplied,name in ((args.config,'TARGET_CONFIG.json'),(args.inputs,'PRECHECK_INPUTS.json')):
        require(supplied.resolve(strict=True)==stage/name and supplied==stage/name,'preflight input path')
    cfg=json.loads(args.config.read_bytes())
    proof=json.loads(args.inputs.read_bytes())
    result=preflight(cfg,proof['historical'],proof['prior_processes'])
    print(json.dumps(result,sort_keys=True),flush=True)
    return 0 if result['passed'] else 1
if __name__=='__main__':raise SystemExit(main())

