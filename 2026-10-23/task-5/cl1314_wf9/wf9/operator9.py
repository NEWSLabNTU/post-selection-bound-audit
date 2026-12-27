"""Only inside the original reviewed CPU supervisor, after separate approval.
No locator discovery, scan of converted shards, model loading, or automatic retry.
"""
import datetime as dt
import hashlib
import importlib
import json
import os
from pathlib import Path
import pwd
import resource
import socket
import stat
import sys

RUN='WF9-CL1314-a01'
REQUEST='2155f9d6c02a52fe668fd76f3f9d06e4837644cb07d98a7c40b3500e0229de10'
CLAIMS='e9f881d3eb228fe735188da04f17a59efb9012f0e10651a788e9b12e68c2402c'
PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
EXE='181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'
ROOT=Path('/mnt/evo/thsxw/womd_eval')
P5=ROOT/'wf_eval_inputs_cl1014/code'
CONVERTED=ROOT/'formal_v1/converted'
REPOS=Path('/mnt/evo/thsxw/unitraj_av2_v1/repos')
STAGE='968ef87069c6d46ab80eb243a2455bc9d039feb2e36bc44fff555be407f15bac'
EXCLUDED='ae4127bfed3b81f47ea854a3d04efeae5c83fdc7f4dcc147f2329000dd9b7d7d'
WLIST='cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f'
MANIFEST='ad1f8ebe9d756245c3c0994f5dcf721dc937a1a3fdadf0ed2684660784bb1388'
SCENARIO={
 'scenarionet.common_utils':('ScenarioNet/scenarionet/common_utils.py','e5743911f4ca025e6b8c08bb900a3e5233ee0ac5fa5073c44bc457a38411d3e5'),
 'metadrive.scenario.utils':('MetaDrive/metadrive/scenario/utils.py','e959fe703397ae9889a4d37605d1cec1bdcb381acdaee2229748cdcf1caeab81'),
 'metadrive.scenario.scenario_description':('MetaDrive/metadrive/scenario/scenario_description.py','f4b440f479bd022e22f69f4dba19ba66d01d0559f1892147e18ec391ceacacdf')}
COPY=P5/'unitraj_copy'
COMMON=COPY/'unitraj/datasets/common_utils.py'

def need(ok):
    if not ok:raise ValueError('WF9 hold')
def sha(b):return hashlib.sha256(b).hexdigest()
def wire(z):return (json.dumps(z,sort_keys=True,allow_nan=False,separators=(',',':'))+'\n').encode()
def now():return dt.datetime.now(dt.timezone.utc).isoformat()
def fixed(p,h):
    b=p.read_bytes()
    need(sha(b)==h)
    return b
def sync(p):
    fd=os.open(p,os.O_DIRECTORY|os.O_RDONLY|os.O_NOFOLLOW)
    try:os.fsync(fd)
    finally:os.close(fd)
def put(p,obj):
    data=wire(obj)
    with os.fdopen(os.open(p,os.O_CREAT|os.O_EXCL|os.O_WRONLY|os.O_NOFOLLOW,0o600),'wb') as f:
        need(f.write(data)==len(data))
        f.flush()
        os.fsync(f.fileno())
    sync(p.parent)
    return sha(data)
def private(p):
    st=p.lstat()
    need(p.resolve(strict=True)==p and stat.S_ISDIR(st.st_mode))
    need(st.st_uid==os.geteuid() and stat.S_IMODE(st.st_mode)==0o700)
def check_cpu():
    need(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()!=0)
    need(pwd.getpwuid(os.getuid()).pw_name=='thsxw' and sys.executable==PY)
    need(sys.flags.no_user_site and sys.dont_write_bytecode and not sys.flags.optimize)
    need(sys.version_info[:3]==(3,10,22) and os.nice(0)==19)
    fixed(Path(PY),EXE)
    need(resource.getrlimit(resource.RLIMIT_CORE)[0]==0)
    need(all(os.path.samefile('/proc/self/fd/'+str(i),os.devnull) for i in range(3)))
    need(not os.getenv('LD_PRELOAD') and not os.getenv('LD_LIBRARY_PATH'))
    need(os.environ['CUDA_VISIBLE_DEVICES']=='' and os.environ['PYTHONHASHSEED']=='0')
    need(os.environ['PYTHONPATH']==os.pathsep.join(str(REPOS/k) for k in ('MetaDrive','ScenarioNet')))
    need(all(os.getenv(k)=='1' for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS')))

def dataset():
    # Only the original P5 import, configuration, scalar sort and clearing functions.
    manifest=fixed(P5/'MANIFEST.sha256',MANIFEST)
    pins={name:h for h,name in (line.split() for line in manifest.decode().splitlines())}
    for name,h in pins.items():fixed(P5/name,h)
    for name,h in SCENARIO.values():fixed(REPOS/name,h)
    plan=json.loads(fixed(P5/'plan_B.json',pins['plan_B.json']))
    need(plan['window_count']==5858 and plan['window_list_sha256']==WLIST)
    need(plan['converted_root']==str(CONVERTED) and plan['config']==str(P5/'builder_config.json'))
    need(pins['builder_config.json']==plan['config_sha256'])
    cfg=json.loads(fixed(P5/'builder_config.json',plan['config_sha256']))
    need(cfg['only_train_on_ego'] is True)
    need(not any(x.split('.')[0] in ('unitraj','build_eval_wf_b','scalar_argsort','scenarionet','metadrive') for x in sys.modules))
    sys.path.insert(0,str(P5))
    w=importlib.import_module('build_eval_wf_b')
    need(Path(w.__file__)==P5/'build_eval_wf_b.py' and w.PYTHON==PY and w.np.__version__=='2.2.6')
    base,cls,reader=w.import_dataset(COPY)
    w.install_scalar_argsort(base)
    from omegaconf import OmegaConf
    ds=cls.__new__(cls)
    ds.config,ds.is_validation,ds.starting_frame=OmegaConf.create(cfg),True,0
    ds.data_loaded_memory,ds.file_cache=[],{}
    need(Path(sys.modules['scalar_argsort'].__file__)==P5/'scalar_argsort.py')
    for mod,(name,h) in SCENARIO.items():
        need(Path(sys.modules[mod].__file__)==REPOS/name)
        fixed(REPOS/name,h)
    for mod,obj in tuple(sys.modules.items()):
        if mod.startswith('unitraj.') and getattr(obj,'__file__',None):
            path=Path(obj.__file__)
            need(path.is_relative_to(COPY))
            fixed(path,pins[path.relative_to(P5).as_posix()])
    need(cls.__name__=='WayformerDataset' and cls.__module__=='unitraj.datasets.wayformer_dataset')
    need(base.find_true_segments is base.common_utils.find_true_segments)
    need(Path(base.common_utils.__file__)==COMMON and reader is sys.modules['scenarionet.common_utils'].read_scenario)
    need(cls.process is base.BaseDataset.process and cls.preprocess is base.BaseDataset.preprocess)
    need(not sys.modules['torch'].cuda.is_initialized())
    build=sha(wire(dict(manifest=MANIFEST,reader=SCENARIO,exe=EXE,python='3.10.22',numpy='2.2.6',
                        cfg=plan['config_sha256'],transform='P5B scalar_argsort, validation, frame 0')))
    return w,ds,reader,build

def identifiers(scope):
    # Authenticated projections from the original registry in the restricted parent.
    # Never load stage object arrays, cache shards or any of the 5858 retained scenes.
    original=tuple(scope.original)
    need(len(original)==5867 and len({r['sid'] for r in original})==5867)
    for i,r in enumerate(original):
        need(set(r)=={'superset_index','sid','source_sdc'} and r['superset_index']==i)
        need(all(type(x) is str and x for x in (r['sid'],r['source_sdc'])))
    excluded=tuple(scope.excluded)
    ids=tuple(r['superset_index'] for r in excluded)
    need(len(ids)==len(set(ids))==9 and ids==tuple(sorted(ids)))
    need(set(scope.locations)==set(ids))
    root=CONVERTED.resolve(strict=True)
    seen=set()
    for i,r in zip(ids,excluded):
        need(type(i) is int and 0<=i<5867 and r['scenario_id']==original[i]['sid'])
        loc=scope.locations[i]
        p=Path(loc['path'])
        need(loc['scenario_id']==r['scenario_id'] and str(loc['sdc_id'])==original[i]['source_sdc'])
        need(p.parent.parent==CONVERTED and p.suffix=='.pkl')
        need(p.resolve(strict=True)==root/p.parent.name/p.name)
        st=p.lstat()
        need(stat.S_ISREG(st.st_mode) and (st.st_dev,st.st_ino) not in seen)
        seen.add((st.st_dev,st.st_ino))
        need(loc['sha256']==scope.source_sha[i] and len(bytes.fromhex(loc['sha256']))==32)
    return original,ids

def identity(p):
    st=p.lstat()
    need(stat.S_ISREG(st.st_mode))
    return (st.st_dev,st.st_ino,st.st_size,st.st_mtime_ns,st.st_ctime_ns)
