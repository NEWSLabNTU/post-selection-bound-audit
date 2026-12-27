"""Original prediction interpreter and separate source-only import closure. No dataset access."""
import hashlib,os,sys,re,stat
from pathlib import Path

BASE=Path('/home/thsxw/cl870_mtr_5090_short')
SRC=BASE/'src'
VENV=BASE/'venv'
PRED=VENV/'bin/python'
VCONF=VENV/'pyvenv.cfg'
PTH=VENV/'lib/python3.10/site-packages/runtime_read_only.pth'
RUNTIME=Path('/mnt/evo/thsxw/unitraj_av2_v1')
ENV=RUNTIME/'env/miniforge3/envs/unitraj_cu128'
REAL=ENV/'bin/python3.10'
EXTRA=[str(ENV/'lib/python3.10/site-packages'),str(RUNTIME/'repos/MetaDrive'),str(RUNTIME/'repos/ScenarioNet')]
BINARY='181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'
PTH_SHA='ff723a49038b765d0788202752e0e8824a7fc567b9c93e2f241b86a51d73d829'
INDEX='ef9d27aabcbd682ccb7a6f4a5defe36f88fbf61b406501a091ef029422d494b7'
CLUSTER=SRC/'unitraj/models/mtr/cluster_64_center_dict_6s.pkl'
CLUSTER_SHA='c4239e2f6261e1811de43fcf5a65e19245cf0cc1bbb281c52119bf250d7bab88'
ANCHOR=Path('/home/thsxw/mtr_formal_241/cluster_v1/intention_A.pkl')
ANCHOR_SHA='8ad8dad1cbbd97b54e0ba0590b82ef0f0931f31e73e0ece43f24b453653d2e88'
FIXED={'unitraj/datasets/MTR_dataset.py':'4be79963d616b6074dceeb2bc2adddf0b26d7ec540d76e1bfb1349af629d0c6c',
       'unitraj/datasets/base_dataset.py':'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3'}
REQUIRED=('metadrive','metadrive.scenario.scenario_description','scenarionet','scenarionet.common_utils')

def need(v):
    if not v:raise ValueError('prediction dependency')
def sha(b):return hashlib.sha256(b).hexdigest()
def regular(p,h,inside):
    need(p.is_absolute() and p.resolve(strict=True)==p and stat.S_ISREG(p.lstat().st_mode))
    if inside:need(os.statvfs(p).f_flag & os.ST_RDONLY)
    raw=p.read_bytes()
    need(sha(raw)==h)
    return raw

def sources():
    raw=Path(__file__).with_name('EDITABLE241.tsv').read_bytes()
    need(sha(raw)==INDEX)
    pins={}
    for line in raw.decode('ascii').splitlines():
        h,f=line.split('\t')
        p=Path(f)
        need(p not in pins and re.fullmatch('[0-9a-f]{64}',h))
        need(re.fullmatch(r'/mnt/evo/thsxw/unitraj_av2_v1/repos/(?:MetaDrive/metadrive|ScenarioNet/scenarionet)/[A-Za-z0-9_/]+[.]py',f))
        pins[p]=h
    need(len(pins)==165)
    return pins

def environment(cfg_sha,inside):
    need(re.fullmatch('[0-9a-f]{64}',cfg_sha) and PRED.resolve(strict=True)==REAL)
    regular(REAL,BINARY,inside)
    config=regular(VCONF,cfg_sha,inside).decode()
    need([s.lower().strip() for s in config.splitlines() if s.lower().startswith('include-system-site-packages')]==
          ['include-system-site-packages = false'])
    need(regular(PTH,PTH_SHA,inside)==(''.join(s+'\n' for s in EXTRA)).encode())
    pins=sources()
    for p,h in pins.items():regular(p,h,inside)
    if inside:
        need(Path(sys.executable)==PRED and Path(sys.prefix)==VENV and Path(sys.base_prefix).resolve()==ENV)
        need([p for p in sys.path if p in EXTRA]==EXTRA and sys.flags.no_user_site and sys.dont_write_bytecode)
        need({p.name for p in PTH.parent.glob('*.pth')}=={PTH.name})
    return pins

def arguments(cfg_sha):
    pins=environment(cfg_sha,False)
    args=['--dir',str(PRED.parent),'--symlink',str(REAL),str(PRED)]
    for p in (VCONF,PTH,*pins):args+=['--ro-bind',str(p),str(p)]
    return args

def verified_imports():
    import importlib.metadata
    pins=sources()
    for name,version in [('metadrive-simulator','0.4.3'),('scenarionet','0.0.1')]:
        need(importlib.metadata.version(name)==version)
    seen={}
    for name,m in list(sys.modules.items()):
        if name.split('.')[0] not in ('metadrive','scenarionet'):continue
        need(m is not None)
        f=getattr(m,'__file__',None)
        if not f:
            dirs=list(m.__path__)
            need(len(dirs)==1 and any(Path(dirs[0]) in p.parents for p in pins))
            continue
        p=Path(f)
        need(p in pins)
        regular(p,pins[p],True)
        seen[name]=pins[p]
    need(all(n in seen for n in REQUIRED))
    return seen

def imports_only(entry,cfg_sha):
    # Executed in a future data-free sandbox, without the host grant, checkpoints or GPU nodes.
    environment(cfg_sha,True)
    need(os.environ['CUDA_VISIBLE_DEVICES']=='' and not any(Path(n).exists() for n in
         ('/out','/live','/ticket','/start','/input','/index','/dev/nvidia0',str(ANCHOR),str(CLUSTER))))
    sys.path.insert(0,entry)
    import native_build,mtr_adapter,trial_eval
    import train_entry,mtr_runtime,lineage_check,entry_determinism
    for m in (train_entry,mtr_runtime,lineage_check,entry_determinism):
        need(Path(m.__file__)==Path(entry)/(m.__name__+'.py'))
    train_entry.install_route_packages(str(SRC))
    from unitraj.datasets.MTR_dataset import MTRDataset
    from unitraj.models.mtr.MTR import MotionTransformer
    from unitraj.models.mtr.ops.attention import attention_cuda
    from unitraj.models.mtr.ops.knn import knn_cuda
    verified_imports()

if __name__=='__main__':
    try:imports_only(*sys.argv[1:])
    except BaseException:sys.exit(1)
